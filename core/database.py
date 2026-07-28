import sqlite3
import os

from core.config import Config


def get_connection():
    """Deschide o conexiune SQLite noua (sigura pentru folosire din thread-uri diferite)."""

    os.makedirs(
        os.path.dirname(Config.DB_PATH),
        exist_ok=True
    )

    conn = sqlite3.connect(Config.DB_PATH)
    conn.execute("PRAGMA journal_mode=WAL")

    return conn


def init_db():
    """Creeaza tabelele necesare, daca nu exista deja."""

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sender TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS memory (
                category TEXT PRIMARY KEY,
                data TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
