from urllib.parse import urlsplit

from ddgs import DDGS
from ddgs.exceptions import DDGSException


class WebSearchError(RuntimeError):
    """Raised when the external search provider cannot return results."""


def web_search(query: str, max_results: int = 5) -> list[dict[str, str]]:
    try:
        results = DDGS().text(query, max_results=max_results)
    except DDGSException as exc:
        raise WebSearchError("Web search failed. Please try again later.") from exc

    normalized: list[dict[str, str]] = []
    for result in results:
        url = str(result.get("href") or result.get("url") or "").strip()
        try:
            parsed_url = urlsplit(url)
        except ValueError:
            continue
        if parsed_url.scheme not in {"http", "https"} or not parsed_url.hostname:
            continue
        title = str(result.get("title") or url or "Untitled result").strip()
        snippet = str(result.get("body") or result.get("snippet") or "").strip()
        if url:
            normalized.append({"title": title, "url": url, "snippet": snippet})
    return normalized
