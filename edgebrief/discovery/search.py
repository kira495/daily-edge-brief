"""Free web search via DuckDuckGo."""

from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)


def _ddg_search(query: str, max_results: int = 10) -> list[dict]:
    """Run a DuckDuckGo text search. Returns list of {title, url, snippet}."""
    try:
        from duckduckgo_search import DDGS
    except ImportError:
        logger.warning("duckduckgo-search not installed — skipping web search")
        return []

    results = []
    try:
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=max_results):
                results.append(
                    {
                        "title": r.get("title", ""),
                        "url": r.get("href", ""),
                        "snippet": r.get("body", "")[:500],
                    }
                )
    except Exception as exc:
        logger.warning("DuckDuckGo search failed for %r: %s", query, exc)
    return results


# ── Section-specific query templates ──────────────────────────

_QUERIES: dict[str, list[str]] = {
    "ai": [
        "latest AI research breakthrough site:arxiv.org OR site:openreview.net",
        "new LLM benchmark results 2025 2026",
        "open source language model release",
        "AI safety alignment new paper",
    ],
    "crypto": [
        "DeFi protocol exploit OR vulnerability this week",
        "Ethereum L2 rollup update",
        "zero knowledge proof new paper OR launch",
        "on-chain analytics whale movements",
    ],
    "markets": [
        "Federal Reserve interest rate latest",
        "semiconductor supply chain update",
        "tech IPO 2025 2026",
        "venture capital funding AI OR crypto",
    ],
}


def fetch_search_items(
    section: str | None = None,
    extra_keywords: list[str] | None = None,
    max_per_query: int = 8,
) -> list[dict]:
    """Search DuckDuckGo for recent high-signal items."""
    queries = {}
    if section:
        queries[section] = _QUERIES.get(section, [])
    else:
        queries = dict(_QUERIES)

    items: list[dict] = []
    seen_urls: set[str] = set()

    for sec, qs in queries.items():
        for q in qs:
            for r in _ddg_search(q, max_results=max_per_query):
                url = r["url"]
                if url in seen_urls:
                    continue
                seen_urls.add(url)
                r["section"] = sec
                r["source"] = "DuckDuckGo"
                r["published"] = ""
                items.append(r)

    # Also search extra watchlist keywords
    if extra_keywords:
        for kw in extra_keywords[:6]:
            for r in _ddg_search(f"{kw} latest news", max_results=5):
                url = r["url"]
                if url in seen_urls:
                    continue
                seen_urls.add(url)
                r["section"] = "markets"
                r["source"] = "DuckDuckGo"
                r["published"] = ""
                items.append(r)

    return items
