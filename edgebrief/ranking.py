"""Score, rank, deduplicate, and classify discovered items."""

from __future__ import annotations

import re
from difflib import SequenceMatcher
from urllib.parse import urlparse

from .config import Config

# ── High-signal domain boosts ────────────────────────────────
_DOMAIN_SCORES: dict[str, float] = {
    "arxiv.org": 3.0,
    "openreview.net": 3.0,
    "github.com": 2.0,
    "vitalik.eth.limo": 3.0,
    "paradigm.xyz": 2.5,
    "a16zcrypto.com": 2.0,
    "rekt.news": 2.5,
    "flashbots.net": 2.5,
    "stratechery.com": 2.5,
    "byrnehobart.com": 2.5,
    "lilianweng.github.io": 3.0,
    "simonwillison.net": 2.0,
    "interconnects.ai": 2.5,
    "thegradient.pub": 2.0,
    "construction-physics.com": 2.0,
}

# Section keyword classifiers
_SECTION_KEYWORDS = {
    "ai": [
        "llm", "transformer", "gpt", "diffusion", "neural", "bert",
        "training", "inference", "attention", "fine-tun", "benchmark",
        "model", "reasoning", "agent", "multimodal", "rlhf", "alignment",
        "mechanistic", "interpretab", "scaling law", "mixture of experts",
    ],
    "crypto": [
        "defi", "blockchain", "ethereum", "solana", "bitcoin", "zk",
        "rollup", "bridge", "mev", "restaking", "on-chain", "protocol",
        "token", "dao", "smart contract", "exploit", "hack", "stablecoin",
    ],
    "markets": [
        "fed", "rate", "earnings", "ipo", "semiconductor", "macro",
        "treasury", "yield", "m&a", "antitrust", "venture", "valuation",
        "revenue", "gdp", "inflation", "tariff", "regulation",
    ],
}

# Tags to auto-assign based on keywords in title/snippet
_TAG_KEYWORDS: dict[str, list[str]] = {
    "LLM": ["llm", "language model", "gpt", "claude", "gemini", "llama"],
    "Reasoning": ["reasoning", "chain-of-thought", "cot", "o1", "o3"],
    "Security": ["exploit", "vulnerability", "hack", "breach", "cve"],
    "DeFi": ["defi", "lending", "dex", "amm", "yield"],
    "ZK": ["zero knowledge", "zk-snark", "zk-stark", "zk proof", "zkp"],
    "Rates": ["interest rate", "fed", "fomc", "treasury", "yield curve"],
    "Scaling": ["scaling", "distributed", "infrastructure", "training run"],
    "Open Source": ["open source", "open-source", "apache 2", "mit license"],
    "Regulation": ["regulation", "sec", "compliance", "antitrust"],
    "Microstructure": ["market structure", "order book", "hft", "microstructure"],
    "Robotics": ["robot", "embodied", "manipulation", "locomotion"],
    "Multimodal": ["multimodal", "vision-language", "image generation"],
}


def _domain(url: str) -> str:
    try:
        return urlparse(url).netloc.replace("www.", "")
    except Exception:
        return ""


def _text(item: dict) -> str:
    return f"{item.get('title', '')} {item.get('snippet', '')}".lower()


def _similar(a: str, b: str) -> float:
    return SequenceMatcher(None, a[:120].lower(), b[:120].lower()).ratio()


def classify_section(item: dict) -> str:
    """Re-classify an item into the best section."""
    text = _text(item)
    scores = {}
    for sec, kws in _SECTION_KEYWORDS.items():
        scores[sec] = sum(1 for kw in kws if kw in text)
    best = max(scores, key=scores.get)  # type: ignore[arg-type]
    if scores[best] > 0:
        return best
    # Fall back to original section from the source, not a random guess
    return item.get("section", "ai")


def auto_tags(item: dict) -> list[str]:
    text = _text(item)
    tags = []
    for tag, kws in _TAG_KEYWORDS.items():
        if any(kw in text for kw in kws):
            tags.append(tag)
    return tags[:4]  # max 4 tags


def score_item(item: dict, cfg: Config) -> float:
    """Compute a relevance score for a single item."""
    s = 1.0

    # Domain reputation
    dom = _domain(item.get("url", ""))
    s += _DOMAIN_SCORES.get(dom, 0.0)

    # Keyword matches
    text = _text(item)
    for kw in cfg.all_keywords:
        if kw.lower() in text:
            s += 0.5

    # Negative keyword penalty
    for kw in cfg.negative_keywords:
        if kw.lower() in text:
            s -= 2.0

    # Deny-list penalty
    if dom in cfg.source_denylist:
        s -= 10.0

    # Allow-list: if set and domain not in it, penalize
    if cfg.source_allowlist and dom not in cfg.source_allowlist:
        s -= 3.0

    # Watchlist boost
    for t in cfg.watchlist.get("tickers", []):
        if t.lower() in text:
            s += 1.0
    for c in cfg.watchlist.get("coins", []):
        if c.lower() in text:
            s += 1.0
    for theme in cfg.watchlist.get("themes", []):
        if theme.lower() in text:
            s += 1.5

    return max(s, 0.0)


def deduplicate(items: list[dict], threshold: float = 0.7) -> list[dict]:
    """Remove near-duplicate items based on title similarity."""
    kept: list[dict] = []
    for item in items:
        title = item.get("title", "")
        if any(_similar(title, k.get("title", "")) > threshold for k in kept):
            continue
        kept.append(item)
    return kept


def rank_and_filter(
    items: list[dict],
    cfg: Config,
) -> dict[str, list[dict]]:
    """Score, classify, dedup, and bucket items into sections.

    Returns dict with keys: ai, crypto, markets, deep_cuts.
    """
    # Score
    for item in items:
        item["_score"] = score_item(item, cfg)
        item["section"] = classify_section(item)
        item["tags"] = auto_tags(item)

    # Filter out negatives
    items = [i for i in items if i["_score"] > 0.5]

    # Dedup
    items = deduplicate(items)

    # Sort by score descending
    items.sort(key=lambda x: x["_score"], reverse=True)

    max_n = cfg.max_items
    sections: dict[str, list[dict]] = {
        "ai": [],
        "crypto": [],
        "markets": [],
        "deep_cuts": [],
    }

    for item in items:
        sec = item["section"]
        if sec in sections and len(sections[sec]) < max_n:
            sections[sec].append(item)
        elif len(sections["deep_cuts"]) < max_n:
            sections["deep_cuts"].append(item)

    return sections
