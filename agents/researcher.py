import asyncio
from typing import Any

from tools.web_search import web_search


async def researcher(state: dict[str, Any]) -> dict[str, Any]:
    collected: list[dict[str, str]] = []
    seen_urls: set[str] = set()

    for query in state["plan"]:
        results = await asyncio.to_thread(web_search, query, 5)
        for result in results:
            url = result["url"]
            if url and url not in seen_urls:
                seen_urls.add(url)
                collected.append(result)
            if len(collected) >= 12:
                break
        if len(collected) >= 12:
            break

    if not collected:
        raise RuntimeError("Web search returned no results. Try a more specific research question.")

    evidence = "\n\n".join(
        f"[{index}] {source['title']}\nURL: {source['url']}\n"
        f"Snippet: {source['snippet']}"
        for index, source in enumerate(collected, start=1)
    )
    return {"sources": collected, "evidence": evidence}
