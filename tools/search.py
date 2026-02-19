import httpx
from bs4 import BeautifulSoup

SEARCH_SCHEMA = {
    "name": "web_search",
    "description": "Search the web using DuckDuckGo and return top results.",
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "Search query"},
        },
        "required": ["query"],
    },
}

FETCH_SCHEMA = {
    "name": "fetch_url",
    "description": "Fetch and extract readable text content from a URL.",
    "input_schema": {
        "type": "object",
        "properties": {
            "url": {"type": "string", "description": "URL to fetch"},
        },
        "required": ["url"],
    },
}

_HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; agent-gateway/1.0)"}


def web_search(query: str) -> str:
    with httpx.Client(follow_redirects=True, timeout=15) as client:
        r = client.get(
            "https://html.duckduckgo.com/html/",
            params={"q": query},
            headers=_HEADERS,
        )
    soup = BeautifulSoup(r.text, "html.parser")
    results = []
    for item in soup.select(".result")[:6]:
        title_el = item.select_one(".result__title")
        snippet_el = item.select_one(".result__snippet")
        url_el = item.select_one(".result__url")
        if title_el:
            results.append(f"**{title_el.get_text(strip=True)}**")
        if url_el:
            results.append(url_el.get_text(strip=True))
        if snippet_el:
            results.append(snippet_el.get_text(strip=True))
        results.append("")
    return "\n".join(results).strip() or "No results found"


def fetch_url(url: str) -> str:
    with httpx.Client(follow_redirects=True, timeout=15) as client:
        r = client.get(url, headers=_HEADERS)
    soup = BeautifulSoup(r.text, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()
    text = soup.get_text(separator="\n", strip=True)
    # Collapse blank lines
    lines = [l for l in text.splitlines() if l.strip()]
    return "\n".join(lines)[:12000]
