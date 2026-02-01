"""Load and validate config.yaml."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

_DEFAULT_CONFIG = Path(__file__).resolve().parent.parent / "config.yaml"

INTENSITY_MAP = {"light": 3, "standard": 5, "deep": 8}


@dataclass
class Config:
    topics: dict[str, dict[str, list[str]]] = field(default_factory=dict)
    watchlist: dict[str, Any] = field(default_factory=dict)
    intensity: str = "standard"
    max_items: int = 5
    output_path: str = "reports"
    output_format: str = "markdown"
    latest_symlink: str = "LATEST.md"
    llm_provider: str = "auto"
    llm_model: str = "auto"
    llm_max_tokens: int = 200
    email_enabled: bool = False
    telegram_enabled: bool = False
    source_allowlist: list[str] = field(default_factory=list)
    source_denylist: list[str] = field(default_factory=list)

    # Aggregated keyword helpers
    all_keywords: list[str] = field(default_factory=list)
    negative_keywords: list[str] = field(default_factory=list)


def load_config(path: str | Path | None = None) -> Config:
    p = Path(path) if path else _DEFAULT_CONFIG
    if not p.exists():
        return Config()

    with open(p) as f:
        raw: dict = yaml.safe_load(f) or {}

    intensity = raw.get("intensity", "standard")
    max_items = INTENSITY_MAP.get(intensity, 5)

    topics = raw.get("topics", {})
    all_kw: list[str] = []
    neg_kw: list[str] = []
    for section in topics.values():
        all_kw.extend(section.get("keywords", []))
        neg_kw.extend(section.get("negative_keywords", []))

    out = raw.get("output", {})
    llm = raw.get("llm", {})
    sources = raw.get("sources", {})

    return Config(
        topics=topics,
        watchlist=raw.get("watchlist", {}),
        intensity=intensity,
        max_items=max_items,
        output_path=out.get("path", "reports"),
        output_format=out.get("format", "markdown"),
        latest_symlink=out.get("latest_symlink", "LATEST.md"),
        llm_provider=llm.get("provider", "auto"),
        llm_model=llm.get("model", "auto"),
        llm_max_tokens=llm.get("max_tokens_per_item", 200),
        email_enabled=raw.get("email", {}).get("enabled", False),
        telegram_enabled=raw.get("telegram", {}).get("enabled", False),
        source_allowlist=sources.get("allowlist", []) or [],
        source_denylist=sources.get("denylist", []) or [],
        all_keywords=all_kw,
        negative_keywords=neg_kw,
    )
