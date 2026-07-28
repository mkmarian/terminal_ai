import json
import os

from core.config import BASE_DIR
from core.database import get_connection, init_db
from core.logger import Logger


class NotesPlugin:

    name = "notes"

    description = "Salveaza notite"


    def __init__(self):

        self.logger = Logger()

        init_db()
        self._migrate_from_json()

    def _migrate_from_json(self):

        old_path = os.path.join(BASE_DIR, "memory", "data", "notes.json")

        if not os.path.exists(old_path):
            return

        with get_connection() as conn:

            count = conn.execute(
                "SELECT COUNT(*) FROM notes"
            ).fetchone()[0]

            if count > 0:
                return

            try:
                with open(old_path, "r", encoding="utf-8") as file:
                    old_notes = json.load(file)

            except (OSError, json.JSONDecodeError) as e:
                self.logger.log(f"NotesPlugin: nu am putut migra {old_path}: {e}")
                return

            conn.executemany(
                "INSERT INTO notes (content) VALUES (?)",
                [(note,) for note in old_notes]
            )

        os.rename(old_path, old_path + ".migrated.bak")

    def run(self, data):

        try:
            with get_connection() as conn:
                conn.execute(
                    "INSERT INTO notes (content) VALUES (?)",
                    (data,)
                )

        except Exception as e:
            self.logger.log(f"NotesPlugin: eroare la salvare nota: {e}")
            return "Nu am putut salva nota."

        return "Nota a fost salvata."
