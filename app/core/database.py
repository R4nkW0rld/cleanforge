"""SQLite database management."""
import sqlite3
import json
from datetime import datetime
from pathlib import Path
from typing import Optional
import threading


class Database:
    _instance = None
    _local = threading.local()

    def __new__(cls, config=None):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self, config=None):
        if self._initialized:
            return
        self._initialized = True
        self.config = config
        self.db_path = config.db_path if config else Path("cleanforge.db")

    def _get_conn(self) -> sqlite3.Connection:
        if not hasattr(self._local, "conn") or self._local.conn is None:
            self._local.conn = sqlite3.connect(str(self.db_path), timeout=10)
            self._local.conn.row_factory = sqlite3.Row
            self._local.conn.execute("PRAGMA journal_mode=WAL")
            self._local.conn.execute("PRAGMA foreign_keys=ON")
        return self._local.conn

    @property
    def conn(self):
        return self._get_conn()

    def initialize(self):
        self.conn.executescript(SCHEMA)

    def insert_scan_history(self, scan_type: str, total_files: int, total_size: int,
                            categories: dict, duration: float):
        self.conn.execute(
            "INSERT INTO scan_history (scan_type, total_files, total_size, categories, duration, timestamp) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (scan_type, total_files, total_size, json.dumps(categories), duration, datetime.now().isoformat()),
        )
        self.conn.commit()

    def insert_clean_history(self, action: str, files_cleaned: int, space_recovered: int,
                             categories: list[str]):
        self.conn.execute(
            "INSERT INTO clean_history (action, files_cleaned, space_recovered, categories, timestamp) "
            "VALUES (?, ?, ?, ?, ?)",
            (action, files_cleaned, space_recovered, json.dumps(categories), datetime.now().isoformat()),
        )
        self.conn.commit()

    def insert_achievement(self, achievement_id: str, name: str, description: str, badge: str):
        try:
            self.conn.execute(
                "INSERT INTO achievements (achievement_id, name, description, badge, unlocked_at) "
                "VALUES (?, ?, ?, ?, ?)",
                (achievement_id, name, description, badge, datetime.now().isoformat()),
            )
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def get_scan_history(self, limit: int = 50) -> list[dict]:
        rows = self.conn.execute(
            "SELECT * FROM scan_history ORDER BY timestamp DESC LIMIT ?", (limit,)
        ).fetchall()
        return [dict(r) for r in rows]

    def get_clean_history(self, limit: int = 50) -> list[dict]:
        rows = self.conn.execute(
            "SELECT * FROM clean_history ORDER BY timestamp DESC LIMIT ?", (limit,)
        ).fetchall()
        return [dict(r) for r in rows]

    def get_total_recovered(self) -> int:
        row = self.conn.execute("SELECT COALESCE(SUM(space_recovered), 0) FROM clean_history").fetchone()
        return row[0]

    def get_achievements(self) -> list[dict]:
        rows = self.conn.execute("SELECT * FROM achievements ORDER BY unlocked_at DESC").fetchall()
        return [dict(r) for r in rows]

    def get_auto_clean_rules(self) -> list[dict]:
        rows = self.conn.execute("SELECT * FROM auto_clean_rules WHERE enabled=1").fetchall()
        return [dict(r) for r in rows]


SCHEMA = """
CREATE TABLE IF NOT EXISTS scan_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_type TEXT NOT NULL,
    total_files INTEGER DEFAULT 0,
    total_size INTEGER DEFAULT 0,
    categories TEXT DEFAULT '{}',
    duration REAL DEFAULT 0,
    timestamp TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS clean_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    action TEXT NOT NULL,
    files_cleaned INTEGER DEFAULT 0,
    space_recovered INTEGER DEFAULT 0,
    categories TEXT DEFAULT '[]',
    timestamp TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS achievements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    achievement_id TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    description TEXT DEFAULT '',
    badge TEXT DEFAULT '',
    unlocked_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS auto_clean_rules (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    rule_type TEXT NOT NULL,
    config TEXT DEFAULT '{}',
    enabled INTEGER DEFAULT 1,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS settings (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
"""
