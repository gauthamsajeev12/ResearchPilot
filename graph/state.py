from typing import TypedDict


class ResearchState(TypedDict, total=False):
    query: str
    plan: list[str]
    sources: list[dict[str, str]]
    evidence: str
    summary: str
    report: str
    verification: str
