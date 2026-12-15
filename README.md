# ResearchPilot

ResearchPilot is a small web research assistant built with FastAPI and LangGraph. It plans web searches, gathers source snippets, summarizes the evidence, drafts a report, and asks the configured language model to check the report against the sources.

## Requirements

- Python 3.10 or newer
- An API key for an OpenAI-compatible chat-completions service
- Internet access for model requests and DuckDuckGo search

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Add your model credentials to `.env`:

```dotenv
OPENAI_API_KEY=your_api_key
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini
```

`OPENAI_BASE_URL` and `OPENAI_MODEL` can be set for another provider that implements the OpenAI chat-completions API. Keep the key private; `.env` is ignored by Git.

The research question and retrieved source snippets are sent to the configured model provider. Search queries are sent to DuckDuckGo.

Start the app from the project root:

```bash
uvicorn backend.main:app --reload
```

Open <http://127.0.0.1:8000>. The API health check is at `/api/health`; submit research questions to `POST /api/research` with `{"query":"..."}`.

## Workflow

1. The planner generates up to four search queries.
2. The researcher gathers up to twelve distinct web sources.
3. The summarizer extracts evidence-linked findings.
4. The writer drafts a cited report.
5. The verifier checks the report against retrieved source snippets.

The verifier is an AI-assisted review, not a guarantee of factual correctness. Check original sources before relying on important claims.
