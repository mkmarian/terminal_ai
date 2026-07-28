import json
import os

from core.config import BASE_DIR
from core.database import get_connection, init_db
from core.logger import Logger


class HistoryManager:
    def __init__(self):
        self.logger = Logger()

        init_db()
        self._migrate_from_json()

    def _migrate_from_json(self):

        old_path = os.path.join(BASE_DIR, "data", "history.json")

        if not os.path.exists(old_path):
            return

        with get_connection() as conn:

            count = conn.execute(
                "SELECT COUNT(*) FROM history"
            ).fetchone()[0]

            if count > 0:
                return

            try:
                with open(old_path, "r", encoding="utf-8") as file:
                    old_history = json.load(file)

            except (OSError, json.JSONDecodeError) as e:
                self.logger.log(f"HistoryManager: nu am putut migra {old_path}: {e}")
                return

            conn.executemany(
                "INSERT INTO history (sender, message) VALUES (?, ?)",
                [
                    (message.get("sender", ""), message.get("message", ""))
                    for message in old_history
                ]
            )

        os.rename(old_path, old_path + ".migrated.bak")

    def add_message(self, sender, message):

        try:
            with get_connection() as conn:
                conn.execute(
                    "INSERT INTO history (sender, message) VALUES (?, ?)",
                    (sender, message)
                )

        except Exception as e:
            self.logger.log(f"HistoryManager: eroare la salvare mesaj: {e}")

    def get_history(self):

        try:
            with get_connection() as conn:
                rows = conn.execute(
                    "SELECT sender, message FROM history ORDER BY id"
                ).fetchall()

        except Exception as e:
            self.logger.log(f"HistoryManager: eroare la citire istoric: {e}")
            return []

        return [
            {"sender": sender, "message": message}
            for sender, message in rows
        ]
