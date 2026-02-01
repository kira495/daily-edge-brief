"""Lightweight SQLite state to track seen items and avoid repeats."""

from __future__ import annotations

import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path

_DEFAULT_DB = Path(__file__).resolve().parent.parent / ".edgebrief_state.db"


class StateDB:
    def __init__(self, path: str | Path | None = None):
        self.path = Path(path) if path else _DEFAULT_DB
        self.conn = sqlite3.connect(str(self.path))
        self._init_tables()

    def _init_tables(self):
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS seen (
                url       TEXT PRIMARY KEY,
                title     TEXT,
                added_at  TEXT
            )
            """
        )
        self.conn.commit()

    def is_seen(self, url: str) -> bool:
        row = self.conn.execute("SELECT 1 FROM seen WHERE url = ?", (url,)).fetchone()
        return row is not None

    def mark_seen(self, url: str, title: str = ""):
        self.conn.execute(
            "INSERT OR IGNORE INTO seen (url, title, added_at) VALUES (?, ?, ?)",
            (url, title, datetime.now(timezone.utc).isoformat()),
        )
        self.conn.commit()

    def prune(self, days: int = 30):
        cutoff = (datetime.now(timezone.utc) - timedelta(days=days)).isoformat()
        self.conn.execute("DELETE FROM seen WHERE added_at < ?", (cutoff,))
        self.conn.commit()

    def close(self):
        self.conn.close()
