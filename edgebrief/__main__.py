"""CLI entry point: python -m edgebrief run --daily"""

from __future__ import annotations

import argparse
import logging
import shutil
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .config import load_config
from .state import StateDB
from .discovery import (
    fetch_rss_items,
    fetch_search_items,
    fetch_arxiv_items,
    fetch_github_trending,
)
from .ranking import rank_and_filter
from .summarize import summarize_items
from .render import render_markdown, render_html
from .notify import deliver

logger = logging.getLogger("edgebrief")


def setup_logging(verbose: bool = False):
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%H:%M:%S",
    )


def run_daily(config_path: str | None = None, verbose: bool = False):
    setup_logging(verbose)
    cfg = load_config(config_path)
    db = StateDB()

    logger.info("Starting Daily Edge Brief run (intensity=%s)", cfg.intensity)

    # ── 1. Discovery ─────────────────────────────────────
    logger.info("Phase 1: Discovery")
    all_items: list[dict] = []

    logger.info("  Fetching RSS feeds...")
    all_items.extend(fetch_rss_items(max_age_days=3))

    logger.info("  Fetching arXiv papers...")
    all_items.extend(fetch_arxiv_items(max_age_days=14))

    logger.info("  Searching DuckDuckGo...")
    extra_kw = cfg.watchlist.get("themes", []) + [
        str(t) for t in cfg.watchlist.get("tickers", [])
    ]
    all_items.extend(fetch_search_items(extra_keywords=extra_kw))

    logger.info("  Fetching GitHub trending...")
    all_items.extend(fetch_github_trending())

    logger.info("  Discovered %d raw items", len(all_items))

    # ── 2. Dedup against state DB ────────────────────────
    fresh = []
    for item in all_items:
        url = item.get("url", "")
        if url and not db.is_seen(url):
            fresh.append(item)
    logger.info("  %d items after state dedup (%d previously seen)",
                len(fresh), len(all_items) - len(fresh))

    # ── 3. Rank & filter ─────────────────────────────────
    logger.info("Phase 2: Ranking & filtering")
    sections = rank_and_filter(fresh, cfg)
    total = sum(len(v) for v in sections.values())
    logger.info("  %d items selected across %d sections", total, len(sections))

    if total == 0:
        logger.warning("No items survived filtering. Nothing to report.")
        db.close()
        return

    # ── 4. Summarize ─────────────────────────────────────
    logger.info("Phase 3: Summarization")
    sections = summarize_items(sections, cfg)

    # ── 5. Render ────────────────────────────────────────
    logger.info("Phase 4: Rendering")
    dubai = timezone(timedelta(hours=4))
    date_str = datetime.now(dubai).strftime("%Y-%m-%d")

    md_text = render_markdown(sections, date_str)

    out_dir = Path(cfg.output_path)
    out_dir.mkdir(parents=True, exist_ok=True)

    md_path = out_dir / f"{date_str}.md"
    md_path.write_text(md_text, encoding="utf-8")
    logger.info("  Wrote %s", md_path)

    # Update LATEST.md
    latest_path = Path(cfg.latest_symlink)
    latest_path.write_text(md_text, encoding="utf-8")
    logger.info("  Updated %s", latest_path)

    # Optional HTML
    if cfg.output_format in ("html", "both"):
        html_text = render_html(md_text)
        html_path = out_dir / f"{date_str}.html"
        html_path.write_text(html_text, encoding="utf-8")
        logger.info("  Wrote %s", html_path)
    else:
        html_text = None

    # ── 6. Notify ────────────────────────────────────────
    logger.info("Phase 5: Delivery")
    deliver(cfg, f"Daily Edge Brief — {date_str}", md_text, html_text)

    # ── 7. Mark seen ─────────────────────────────────────
    for sec_items in sections.values():
        for item in sec_items:
            db.mark_seen(item.get("url", ""), item.get("title", ""))

    db.prune(days=30)
    db.close()

    logger.info("Done. Report: %s", md_path)


def main():
    parser = argparse.ArgumentParser(
        prog="edgebrief",
        description="Daily Edge Brief — high-signal research agent",
    )
    sub = parser.add_subparsers(dest="command")

    run_parser = sub.add_parser("run", help="Generate a daily brief")
    run_parser.add_argument("--daily", action="store_true", help="Run the full daily pipeline")
    run_parser.add_argument("--config", type=str, default=None, help="Path to config.yaml")
    run_parser.add_argument("--verbose", "-v", action="store_true")

    args = parser.parse_args()

    if args.command == "run" and args.daily:
        run_daily(config_path=args.config, verbose=args.verbose)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
