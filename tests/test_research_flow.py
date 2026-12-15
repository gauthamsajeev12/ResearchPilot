import unittest
from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient

from agents.researcher import researcher
from backend.main import app
from graph.workflow import build_research_graph
from tools.web_search import web_search


class WebSearchTests(unittest.TestCase):
    @patch("tools.web_search.DDGS")
    def test_normalizes_search_results(self, ddgs_class):
        ddgs_class.return_value.text.return_value = [
            {"title": "Example", "href": "https://example.com", "body": "A useful snippet"},
            {"title": "Missing URL", "body": "Ignored without a link"},
            {"title": "Unsafe link", "href": "javascript:alert(1)", "body": "Ignored"},
            {"title": "Malformed URL", "href": "http://[invalid", "body": "Ignored"},
        ]

        self.assertEqual(
            web_search("example query", 2),
            [{"title": "Example", "url": "https://example.com", "snippet": "A useful snippet"}],
        )

    @patch("tools.web_search.DDGS")
    def test_search_provider_errors_are_explicit(self, ddgs_class):
        from ddgs.exceptions import DDGSException
        from tools.web_search import WebSearchError

        ddgs_class.return_value.text.side_effect = DDGSException("provider unavailable")
        with self.assertRaises(WebSearchError):
            web_search("example query")


class ResearchGraphTests(unittest.IsolatedAsyncioTestCase):
    def test_api_serves_ui_health_and_rejects_blank_queries(self):
        with TestClient(app) as client:
            self.assertEqual(client.get("/api/health").json(), {"status": "ok"})
            self.assertEqual(client.get("/").status_code, 200)
            self.assertEqual(client.post("/api/research", json={"query": "        "}).status_code, 422)

    @patch("agents.planner.chat_completion", new_callable=AsyncMock)
    async def test_api_surfaces_missing_model_configuration(self, completion):
        completion.side_effect = RuntimeError("Model key is missing.")
        with TestClient(app) as client:
            response = client.post("/api/research", json={"query": "A valid research question"})

        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json()["detail"], "Model key is missing.")
        completion.assert_awaited_once()

    @patch("agents.researcher.web_search")
    async def test_researcher_deduplicates_sources(self, search):
        source = {"title": "Example", "url": "https://example.com", "snippet": "Evidence"}
        search.side_effect = [[source], [source]]

        result = await researcher({"plan": ["first query", "second query"]})

        self.assertEqual(result["sources"], [source])
        self.assertIn("[1] Example", result["evidence"])

    async def test_graph_runs_all_agents_and_preserves_output(self):
        with (
            patch(
                "graph.workflow.planner",
                new=AsyncMock(return_value={"plan": ["query one"]}),
            ),
            patch(
                "graph.workflow.researcher",
                new=AsyncMock(
                    return_value={
                        "sources": [{"title": "Source", "url": "https://example.com", "snippet": "Evidence"}],
                        "evidence": "[1] Source",
                    }
                ),
            ),
            patch(
                "graph.workflow.summarizer",
                new=AsyncMock(return_value={"summary": "Evidence summary"}),
            ),
            patch(
                "graph.workflow.writer",
                new=AsyncMock(return_value={"report": "Cited report"}),
            ),
            patch(
                "graph.workflow.verifier",
                new=AsyncMock(return_value={"verification": "PASS"}),
            ),
        ):
            result = await build_research_graph().ainvoke({"query": "Research question"})

        self.assertEqual(result["plan"], ["query one"])
        self.assertEqual(result["summary"], "Evidence summary")
        self.assertEqual(result["report"], "Cited report")
        self.assertEqual(result["verification"], "PASS")
        self.assertEqual(result["sources"][0]["url"], "https://example.com")

