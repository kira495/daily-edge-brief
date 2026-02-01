"""Fetch items from curated RSS feeds."""

from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone
from typing import Any

import feedparser

logger = logging.getLogger(__name__)

# ── Curated high-signal RSS feeds ───────────────────────────────
FEEDS: dict[str, list[str]] = {
    "ai": [
        "https://arxiv.org/rss/cs.AI",
        "https://arxiv.org/rss/cs.LG",
        "https://arxiv.org/rss/cs.CL",
        "https://rsshub.app/twitter/user/akhaliq",          # ML papers
        "https://lilianweng.github.io/index.xml",          # Lilian Weng
        "https://www.interconnects.ai/feed",                # Nathan Lambert
        "https://thegradient.pub/rss/",
        "https://magazine.sebastianraschka.com/feed",       # Sebastian Raschka
        "https://simonwillison.net/atom/everything",        # Simon Willison
        "https://jack-clark.net/feed/",                     # Import AI
        "https://newsletter.ruder.io/feed",                 # Sebastian Ruder
    ],
    "crypto": [
        "https://vitalik.eth.limo/feed.xml",
        "https://www.paradigm.xyz/feed.xml",
        "https://a16zcrypto.com/feed/",
        "https://rekt.news/feed.xml",
        "https://www.theblock.co/rss.xml",
        "https://cryptoslate.com/feed/",
        "https://writings.flashbots.net/rss.xml",
    ],
    "markets": [
        "https://feeds.bloomberg.com/markets/news.rss",
        "https://www.ft.com/rss/home/uk",
        "https://stratechery.com/feed/",
        "https://mattstoller.substack.com/feed",
        "https://byrnehobart.com/feed/",                    # The Diff
        "https://www.construction-physics.com/feed",
        "https://www.noahpinion.blog/feed",
    ],
}


def _parse_date(entry: Any) -> datetime | None:
    for attr in ("published_parsed", "updated_parsed"):
        ts = getattr(entry, attr, None)
        if ts:
            try:
                from time import mktime
                return datetime.fromtimestamp(mktime(ts), tz=timezone.utc)
            except Exception:
                pass
    return None


def fetch_rss_items(
    section: str | None = None,
    max_age_days: int = 3,
) -> list[dict]:
    """Return list of dicts: {title, url, source, published, section, snippet}."""
    cutoff = datetime.now(timezone.utc) - timedelta(days=max_age_days)
    items: list[dict] = []

    feed_map = FEEDS if section is None else {section: FEEDS.get(section, [])}

    for sec, urls in feed_map.items():
        for feed_url in urls:
            try:
                d = feedparser.parse(feed_url)
                feed_title = d.feed.get("title", feed_url)
                for entry in d.entries[:30]:
                    pub = _parse_date(entry)
                    if pub and pub < cutoff:
                        continue
                    items.append(
                        {
                            "title": entry.get("title", "").strip(),
                            "url": entry.get("link", "").strip(),
                            "source": feed_title,
                            "published": pub.isoformat() if pub else "",
                            "section": sec,
                            "snippet": entry.get("summary", "")[:500],
                        }
                    )
            except Exception as exc:
                logger.warning("RSS fetch failed for %s: %s", feed_url, exc)
                continue

    return items
