"""Fetch recent papers from arXiv API (free, no key needed)."""

from __future__ import annotations

import logging
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

logger = logging.getLogger(__name__)

_ARXIV_API = "http://export.arxiv.org/api/query"
_NS = {"atom": "http://www.w3.org/2005/Atom"}


def fetch_arxiv_items(
    queries: list[str] | None = None,
    max_results: int = 20,
    max_age_days: int = 7,
) -> list[dict]:
    if queries is None:
        queries = [
            "cat:cs.AI",
            "cat:cs.LG",
            "cat:cs.CL",
            "cat:cs.CR",  # cryptography
        ]

    cutoff = datetime.now(timezone.utc) - timedelta(days=max_age_days)
    items: list[dict] = []
    seen: set[str] = set()

    for q in queries:
        params = urllib.parse.urlencode(
            {
                "search_query": q,
                "start": 0,
                "max_results": max_results,
                "sortBy": "submittedDate",
                "sortOrder": "descending",
            }
        )
        url = f"{_ARXIV_API}?{params}"
        try:
            with urllib.request.urlopen(url, timeout=15) as resp:
                data = resp.read()
            root = ET.fromstring(data)
            for entry in root.findall("atom:entry", _NS):
                link_el = entry.find("atom:id", _NS)
                title_el = entry.find("atom:title", _NS)
                summary_el = entry.find("atom:summary", _NS)
                published_el = entry.find("atom:published", _NS)

                if link_el is None or title_el is None:
                    continue

                entry_url = link_el.text.strip()
                if entry_url in seen:
                    continue
                seen.add(entry_url)

                pub_str = published_el.text.strip() if published_el is not None else ""
                try:
                    pub_dt = datetime.fromisoformat(pub_str.replace("Z", "+00:00"))
                    if pub_dt < cutoff:
                        continue
                except Exception:
                    pass

                items.append(
                    {
                        "title": " ".join(title_el.text.split()),
                        "url": entry_url,
                        "source": "arXiv",
                        "published": pub_str,
                        "section": "ai",
                        "snippet": " ".join(
                            (summary_el.text or "").split()
                        )[:500],
                    }
                )
        except Exception as exc:
            logger.warning("arXiv fetch failed for %r: %s", q, exc)

    return items
