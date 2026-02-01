"""Summarization — extractive (free) or LLM-powered (optional)."""

from __future__ import annotations

import logging
import os
import re
from typing import Any

from .config import Config

logger = logging.getLogger(__name__)


# ── Extractive fallback ──────────────────────────────────────

def _clean_text(text: str) -> str:
    """Strip LaTeX commands, HTML tags, and excess whitespace."""
    text = re.sub(r"\\(?:emph|textbf|textit|cite|ref)\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\[a-zA-Z]+", "", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _extractive_summary(item: dict) -> dict:
    """Produce a summary using only the snippet text (no LLM needed)."""
    snippet = _clean_text(item.get("snippet", ""))
    title = _clean_text(item.get("title", ""))

    # Grab first meaningful sentence
    sentences = re.split(r"(?<=[.!?])\s+", snippet)
    summary = sentences[0][:250] if sentences else snippet[:250]

    # Try to generate a "why it matters" from second sentence or title context
    if len(sentences) > 1:
        why = sentences[1][:200]
    elif title:
        why = f"New development in {title.split(':')[0].strip().lower()}."
    else:
        why = "See link for details."

    return {"summary": summary, "why": why, "confidence": "MED", "skeptic": ""}


# ── LLM summarization ────────────────────────────────────────

def _resolve_provider(cfg: Config) -> str | None:
    """Determine which LLM provider to use (or None)."""
    if cfg.llm_provider == "none":
        return None
    if cfg.llm_provider == "openai" and os.getenv("OPENAI_API_KEY"):
        return "openai"
    if cfg.llm_provider == "anthropic" and os.getenv("ANTHROPIC_API_KEY"):
        return "anthropic"
    if cfg.llm_provider == "auto":
        if os.getenv("OPENAI_API_KEY"):
            return "openai"
        if os.getenv("ANTHROPIC_API_KEY"):
            return "anthropic"
    return None


def _llm_summarize_batch(items: list[dict], cfg: Config, provider: str) -> list[dict]:
    """Use an LLM to summarize a batch of items."""
    results = []

    if provider == "openai":
        results = _openai_summarize(items, cfg)
    elif provider == "anthropic":
        results = _anthropic_summarize(items, cfg)

    return results


def _openai_summarize(items: list[dict], cfg: Config) -> list[dict]:
    try:
        from openai import OpenAI
    except ImportError:
        logger.warning("openai package not installed — falling back to extractive")
        return [_extractive_summary(i) for i in items]

    client = OpenAI()
    model = "gpt-4o-mini" if cfg.llm_model == "auto" else cfg.llm_model
    results = []

    for item in items:
        prompt = _build_prompt(item)
        try:
            resp = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=cfg.llm_max_tokens,
                temperature=0.3,
            )
            text = resp.choices[0].message.content or ""
            results.append(_parse_llm_response(text))
        except Exception as exc:
            logger.warning("OpenAI call failed: %s", exc)
            results.append(_extractive_summary(item))

    return results


def _anthropic_summarize(items: list[dict], cfg: Config) -> list[dict]:
    try:
        import anthropic
    except ImportError:
        logger.warning("anthropic package not installed — falling back to extractive")
        return [_extractive_summary(i) for i in items]

    client = anthropic.Anthropic()
    model = "claude-haiku-4-20250414" if cfg.llm_model == "auto" else cfg.llm_model
    results = []

    for item in items:
        prompt = _build_prompt(item)
        try:
            resp = client.messages.create(
                model=model,
                max_tokens=cfg.llm_max_tokens,
                messages=[{"role": "user", "content": prompt}],
            )
            text = resp.content[0].text if resp.content else ""
            results.append(_parse_llm_response(text))
        except Exception as exc:
            logger.warning("Anthropic call failed: %s", exc)
            results.append(_extractive_summary(item))

    return results


def _build_prompt(item: dict) -> str:
    return f"""Summarize this research item for a daily intelligence brief.

Title: {item.get('title', '')}
Source: {item.get('source', '')}
Snippet: {item.get('snippet', '')}

Respond in EXACTLY this format (no extra text):
SUMMARY: <1 sentence summary>
WHY: <1 sentence on practical edge: investing, product, or strategy implication>
CONFIDENCE: <HIGH or MED or LOW>
SKEPTIC: <1 sentence skeptic's note, or NONE if claim is solid>"""


def _parse_llm_response(text: str) -> dict:
    lines = text.strip().split("\n")
    d: dict[str, str] = {}
    for line in lines:
        for key in ("SUMMARY", "WHY", "CONFIDENCE", "SKEPTIC"):
            if line.upper().startswith(key + ":"):
                d[key.lower()] = line.split(":", 1)[1].strip()
    return {
        "summary": d.get("summary", text[:200]),
        "why": d.get("why", ""),
        "confidence": d.get("confidence", "MED").upper(),
        "skeptic": d.get("skeptic", ""),
    }


# ── Public API ────────────────────────────────────────────────

def summarize_items(
    sections: dict[str, list[dict]],
    cfg: Config,
) -> dict[str, list[dict]]:
    """Add summary fields to each item across all sections."""
    provider = _resolve_provider(cfg)
    if provider:
        logger.info("Using %s for summarization", provider)
    else:
        logger.info("No LLM key found — using extractive summaries")

    for sec_name, items in sections.items():
        if not items:
            continue

        if provider:
            summaries = _llm_summarize_batch(items, cfg, provider)
        else:
            summaries = [_extractive_summary(i) for i in items]

        for item, summ in zip(items, summaries):
            item["summary_text"] = summ.get("summary", "")
            item["why_text"] = summ.get("why", "")
            item["confidence"] = summ.get("confidence", "MED")
            item["skeptic_note"] = summ.get("skeptic", "")

    return sections
