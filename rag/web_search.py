"""
Multi-source legal web search module.

Aggregates results from:
  1. Tavily   — general web search (legal topic focus)
  2. Indian Kanoon — Indian case law (court judgments)
  3. Wikipedia — legal concept explanations
  4. Brave Search — supplementary web search (backup)

All sources are optional. If an API key is missing or a call fails,
that source is silently skipped.
"""

import re
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

from rag.config import (
    TAVILY_API_KEY,
    INDIAN_KANOON_TOKEN,
    BRAVE_SEARCH_API_KEY,
    WEB_SEARCH_MAX_RESULTS,
    INDIAN_KANOON_MAX_RESULTS,
    WIKIPEDIA_MAX_RESULTS,
)

logger = logging.getLogger(__name__)


# ═══════════════════════════════════════════════════════════
#  Individual Source Searchers
# ═══════════════════════════════════════════════════════════

def search_tavily(question: str) -> list[dict]:
    """Search Tavily for legal web results."""
    if not TAVILY_API_KEY:
        return []

    try:
        from tavily import TavilyClient
        client = TavilyClient(api_key=TAVILY_API_KEY)
        response = client.search(
            query=f"{question} Indian law legal",
            search_depth="basic",
            max_results=WEB_SEARCH_MAX_RESULTS,
            include_answer=False,
        )

        results = []
        for r in response.get("results", []):
            results.append({
                "title": r.get("title", "Untitled"),
                "url": r.get("url", ""),
                "snippet": r.get("content", "")[:300],
                "score": r.get("score", 0),
                "source_type": "tavily",
                "source_label": "Web",
            })
        return results

    except Exception as e:
        logger.warning(f"Tavily search failed: {e}")
        return []


def search_indian_kanoon(question: str) -> list[dict]:
    """Search Indian Kanoon API for case law."""
    if not INDIAN_KANOON_TOKEN:
        return []

    try:
        url = "https://api.indiankanoon.org/search/"
        headers = {
            "Authorization": f"Token {INDIAN_KANOON_TOKEN}",
            "Accept": "application/json",
        }
        params = {
            "formInput": question,
            "pagenum": 0,
        }

        resp = requests.post(url, headers=headers, data=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()

        results = []
        docs = data.get("docs", [])
        for doc in docs[:INDIAN_KANOON_MAX_RESULTS]:
            doc_id = doc.get("tid", "")
            title = doc.get("title", "Untitled Case")
            # Clean HTML from title and headline
            title = re.sub(r"<[^>]+>", "", title).strip()
            headline = doc.get("headline", "")
            headline = re.sub(r"<[^>]+>", "", headline).strip()

            # Try to extract court and date info
            court = doc.get("docsource", "")
            pub_date = doc.get("publishdate", "")

            doc_url = f"https://indiankanoon.org/doc/{doc_id}/" if doc_id else ""

            results.append({
                "title": title,
                "url": doc_url,
                "snippet": headline[:300] if headline else title,
                "court": court,
                "date": pub_date,
                "doc_id": str(doc_id),
                "score": 0.8,  # IK doesn't return scores
                "source_type": "indian_kanoon",
                "source_label": "Case Law",
            })
        return results

    except Exception as e:
        logger.warning(f"Indian Kanoon search failed: {e}")
        return []


def search_wikipedia(question: str) -> list[dict]:
    """Search Wikipedia for legal concept explanations."""
    try:
        # Step 1: Search for relevant articles
        search_url = "https://en.wikipedia.org/w/api.php"
        search_params = {
            "action": "query",
            "list": "search",
            "srsearch": f"{question} Indian law",
            "srlimit": WIKIPEDIA_MAX_RESULTS,
            "format": "json",
        }
        resp = requests.get(
            search_url,
            params=search_params,
            headers={"User-Agent": "LawyrJudicialCortex/1.0 (legal research assistant)"},
            timeout=8,
        )
        resp.raise_for_status()
        search_data = resp.json()

        results = []
        for item in search_data.get("query", {}).get("search", []):
            title = item.get("title", "")
            snippet = item.get("snippet", "")
            # Clean HTML from snippet
            snippet = re.sub(r"<[^>]+>", "", snippet).strip()
            page_url = f"https://en.wikipedia.org/wiki/{title.replace(' ', '_')}"

            results.append({
                "title": title,
                "url": page_url,
                "snippet": snippet[:300],
                "score": 0.7,
                "source_type": "wikipedia",
                "source_label": "Encyclopedia",
            })
        return results

    except Exception as e:
        logger.warning(f"Wikipedia search failed: {e}")
        return []


def search_brave(question: str) -> list[dict]:
    """Search Brave Search API for supplementary web results."""
    if not BRAVE_SEARCH_API_KEY:
        return []

    try:
        url = "https://api.search.brave.com/res/v1/web/search"
        headers = {
            "X-Subscription-Token": BRAVE_SEARCH_API_KEY,
            "Accept": "application/json",
        }
        params = {
            "q": f"{question} Indian law legal",
            "count": WEB_SEARCH_MAX_RESULTS,
        }

        resp = requests.get(url, headers=headers, params=params, timeout=8)
        resp.raise_for_status()
        data = resp.json()

        results = []
        for r in data.get("web", {}).get("results", []):
            results.append({
                "title": r.get("title", "Untitled"),
                "url": r.get("url", ""),
                "snippet": r.get("description", "")[:300],
                "score": 0.6,
                "source_type": "brave",
                "source_label": "Web",
            })
        return results

    except Exception as e:
        logger.warning(f"Brave search failed: {e}")
        return []


# ═══════════════════════════════════════════════════════════
#  Aggregation
# ═══════════════════════════════════════════════════════════

def _deduplicate(results: list[dict]) -> list[dict]:
    """Remove duplicate results by URL."""
    seen_urls = set()
    unique = []
    for r in results:
        url = r.get("url", "").rstrip("/").lower()
        if url and url in seen_urls:
            continue
        if url:
            seen_urls.add(url)
        unique.append(r)
    return unique


def aggregate_sources(question: str) -> dict:
    """
    Run all external searches in parallel and categorize results.

    Returns:
        {
            "web_references": [...],    # Tavily + Brave general web results
            "similar_cases": [...],     # Indian Kanoon case law
            "legal_concepts": [...],    # Wikipedia articles
            "all_external": [...],      # Combined flat list for LLM context
        }
    """
    searchers = {
        "tavily": (search_tavily, question),
        "indian_kanoon": (search_indian_kanoon, question),
        "wikipedia": (search_wikipedia, question),
        "brave": (search_brave, question),
    }

    all_results = {
        "tavily": [],
        "indian_kanoon": [],
        "wikipedia": [],
        "brave": [],
    }

    # Run all searches in parallel
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = {}
        for name, (fn, q) in searchers.items():
            futures[executor.submit(fn, q)] = name

        for future in as_completed(futures):
            name = futures[future]
            try:
                all_results[name] = future.result()
            except Exception as e:
                logger.warning(f"Search {name} failed in executor: {e}")
                all_results[name] = []

    # Categorize
    web_references = _deduplicate(all_results["tavily"] + all_results["brave"])
    similar_cases = all_results["indian_kanoon"]
    legal_concepts = all_results["wikipedia"]

    # Build flat combined list for LLM context
    all_external = web_references + similar_cases + legal_concepts

    return {
        "web_references": web_references,
        "similar_cases": similar_cases,
        "legal_concepts": legal_concepts,
        "all_external": all_external,
    }


def build_external_context(external_results: dict) -> str:
    """
    Format external search results into a context string for the LLM.
    Returns a formatted text block the LLM can use to cite sources.
    """
    parts = []

    # Web references
    web_refs = external_results.get("web_references", [])
    if web_refs:
        parts.append("=== WEB REFERENCES ===")
        for i, ref in enumerate(web_refs):
            parts.append(
                f"[Web-{i+1}] {ref['title']}\n"
                f"  URL: {ref['url']}\n"
                f"  Snippet: {ref['snippet']}"
            )

    # Case law
    cases = external_results.get("similar_cases", [])
    if cases:
        parts.append("\n=== SIMILAR CASES (Indian Kanoon) ===")
        for i, case in enumerate(cases):
            court_info = f" | Court: {case['court']}" if case.get("court") else ""
            date_info = f" | Date: {case['date']}" if case.get("date") else ""
            parts.append(
                f"[Case-{i+1}] {case['title']}{court_info}{date_info}\n"
                f"  URL: {case['url']}\n"
                f"  Summary: {case['snippet']}"
            )

    # Legal concepts
    concepts = external_results.get("legal_concepts", [])
    if concepts:
        parts.append("\n=== LEGAL CONCEPTS (Wikipedia) ===")
        for i, concept in enumerate(concepts):
            parts.append(
                f"[Concept-{i+1}] {concept['title']}\n"
                f"  URL: {concept['url']}\n"
                f"  Summary: {concept['snippet']}"
            )

    return "\n\n".join(parts) if parts else ""
