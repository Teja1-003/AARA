"""
AARA web search module.

Safe, limited web search with no API key:
  1. DuckDuckGo Instant Answer API (summary + related topics)
  2. Wikipedia search API as a fallback when DuckDuckGo returns little

Always returns a list of plain-text strings (never raises), so the
research agent can use it without extra error handling.
"""
import logging

import requests

# Settings come from utils/config.py if present; otherwise use safe defaults.
try:
    from utils import config
except ImportError:  # config not created yet
    config = None

DDG_URL = getattr(config, "SEARCH_URL", "https://api.duckduckgo.com/")
WIKI_URL = getattr(config, "WIKI_URL", "https://en.wikipedia.org/w/api.php")
DEFAULT_MAX_RESULTS = getattr(config, "SEARCH_MAX_RESULTS", 3)
TIMEOUT = getattr(config, "SEARCH_TIMEOUT", 10)  # seconds
USER_AGENT = getattr(config, "USER_AGENT", "AARA-Research-Assistant/0.1")
MAX_QUERY_LENGTH = getattr(config, "MAX_TOPIC_LENGTH", 200)

HEADERS = {"User-Agent": USER_AGENT}

logger = logging.getLogger(__name__)


def _clean_query(query: str) -> str:
    """Trim whitespace and cap the length of the query."""
    return " ".join(query.split())[:MAX_QUERY_LENGTH]


def _flatten_topics(topics: list) -> list[str]:
    """DuckDuckGo nests some related topics in groups; flatten them to text."""
    texts = []
    for item in topics:
        if not isinstance(item, dict):
            continue
        if item.get("Text"):
            texts.append(item["Text"])
        elif isinstance(item.get("Topics"), list):  # grouped topics
            texts.extend(_flatten_topics(item["Topics"]))
    return texts


def search_duckduckgo(query: str, max_results: int) -> list[str]:
    """Query the DuckDuckGo Instant Answer API."""
    params = {
        "q": query,
        "format": "json",
        "no_redirect": 1,
        "no_html": 1,
        "skip_disambig": 1,
    }
    try:
        response = requests.get(DDG_URL, params=params, headers=HEADERS, timeout=TIMEOUT)
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError) as exc:
        logger.warning("DuckDuckGo search failed: %s", exc)
        return []

    results = []
    if data.get("AbstractText"):
        source = data.get("AbstractSource") or "DuckDuckGo"
        results.append(f"{data['AbstractText']} (Source: {source})")
    if data.get("Answer"):
        results.append(str(data["Answer"]))
    results.extend(_flatten_topics(data.get("RelatedTopics", [])))
    return results[:max_results]


def search_wikipedia(query: str, max_results: int) -> list[str]:
    """Fallback: search Wikipedia and return article intro extracts."""
    params = {
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrsearch": query,
        "gsrlimit": max_results,
        "prop": "extracts",
        "exintro": 1,
        "explaintext": 1,
        "exsentences": 3,
    }
    try:
        response = requests.get(WIKI_URL, params=params, headers=HEADERS, timeout=TIMEOUT)
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError) as exc:
        logger.warning("Wikipedia search failed: %s", exc)
        return []

    pages = data.get("query", {}).get("pages", {}).values()
    # Keep Wikipedia's relevance order
    pages = sorted(pages, key=lambda p: p.get("index", 0))
    results = []
    for page in pages:
        extract = (page.get("extract") or "").strip()
        if extract:
            results.append(f"{page.get('title', 'Wikipedia')}: {extract} (Source: Wikipedia)")
    return results[:max_results]


def safe_web_search(query: str, max_results: int = DEFAULT_MAX_RESULTS) -> list[str]:
    """
    Perform a safe, limited web search.

    - No API key needed
    - Timeout protected, never raises
    - Results de-duplicated and capped at max_results
    """
    query = _clean_query(query or "")
    if not query:
        return []
    max_results = max(1, int(max_results))

    results = search_duckduckgo(query, max_results)
    if len(results) < max_results:
        results += search_wikipedia(query, max_results)

    # De-duplicate while keeping order
    seen, unique = set(), []
    for text in results:
        key = text.strip().lower()
        if key and key not in seen:
            seen.add(key)
            unique.append(text.strip())

    return unique[:max_results]


if __name__ == "__main__":
    # Quick manual test:  python -m aara_core.web_search
    for i, r in enumerate(safe_web_search("machine learning"), 1):
        print(f"{i}. {r}\n")