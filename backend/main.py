from pathlib import Path
from typing import Annotated, Any

import httpx
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, StringConstraints

from graph.workflow import build_research_graph
from tools.web_search import WebSearchError

PROJECT_ROOT = Path(__file__).resolve().parents[1]
FRONTEND_DIR = PROJECT_ROOT / "frontend"

app = FastAPI(title="ResearchPilot", description="A multi-agent web research assistant")
research_graph = build_research_graph()


class ResearchRequest(BaseModel):
    query: Annotated[str, StringConstraints(strip_whitespace=True, min_length=8, max_length=1000)]


class ResearchResponse(BaseModel):
    query: str
    plan: list[str]
    summary: str
    report: str
    verification: str
    sources: list[dict[str, str]]


@app.get("/api/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/research", response_model=ResearchResponse)
async def research(request: ResearchRequest) -> dict[str, Any]:
    try:
        result = await research_graph.ainvoke({"query": request.query})
    except WebSearchError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=502,
            detail="The configured model service could not complete the request.",
        ) from exc

    return {
        "query": request.query,
        "plan": result["plan"],
        "summary": result["summary"],
        "report": result["report"],
        "verification": result["verification"],
        "sources": result["sources"],
    }


app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
