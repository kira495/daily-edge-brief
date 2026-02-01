"""Discovery layer — fetch items from multiple free sources."""

from __future__ import annotations

from .rss import fetch_rss_items
from .search import fetch_search_items
from .arxiv import fetch_arxiv_items
from .github_trending import fetch_github_trending

__all__ = [
    "fetch_rss_items",
    "fetch_search_items",
    "fetch_arxiv_items",
    "fetch_github_trending",
]
