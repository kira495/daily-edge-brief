"""Scrape GitHub trending repos (no API key needed)."""

from __future__ import annotations

import logging
import re
import urllib.request

logger = logging.getLogger(__name__)

_TRENDING_URL = "https://github.com/trending?since=daily&spoken_language_code=en"


def fetch_github_trending(max_items: int = 15) -> list[dict]:
    """Return trending repos as items."""
    items: list[dict] = []
    try:
        req = urllib.request.Request(
            _TRENDING_URL,
            headers={"User-Agent": "edgebrief/0.1"},
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            html = resp.read().decode("utf-8", errors="replace")
    except Exception as exc:
        logger.warning("GitHub trending fetch failed: %s", exc)
        return items

    # Parse repo cards with a simple regex (avoids heavy deps)
    pattern = re.compile(
        r'<h2 class="h3 lh-condensed">\s*<a href="(/[^"]+)"',
        re.DOTALL,
    )
    desc_pattern = re.compile(r'<p class="col-9[^"]*">\s*(.+?)\s*</p>', re.DOTALL)

    repo_paths = pattern.findall(html)
    descriptions = desc_pattern.findall(html)

    for i, path in enumerate(repo_paths[:max_items]):
        name = path.strip("/")
        url = f"https://github.com{path}"
        desc = descriptions[i].strip() if i < len(descriptions) else ""
        # Clean HTML tags from description
        desc = re.sub(r"<[^>]+>", "", desc).strip()
        items.append(
            {
                "title": f"[GitHub Trending] {name}",
                "url": url,
                "source": "GitHub Trending",
                "published": "",
                "section": "ai",  # will be re-classified in ranking
                "snippet": desc[:300],
            }
        )

    return items
