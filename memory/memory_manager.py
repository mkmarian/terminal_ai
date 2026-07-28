import json
import os

from core.config import BASE_DIR
from core.database import get_connection, init_db
from core.logger import Logger


class MemoryManager:
    def __init__(self):
        self.logger = Logger()

        self.files = {
            "profile": "profile.json",
            "preferences": "preferences.json",
            "facts": "facts.json"
        }

        init_db()

        self.memory = {}

        self.load_all()

    def _migrate_category_from_json(self, category):

        old_path = os.path.join(
            BASE_DIR, "memory", "data", self.files[category]
        )

        if not os.path.exists(old_path):
            return None

        try:
            with open(old_path, "r", encoding="utf-8") as file:
                data = json.load(file)

        except (OSError, json.JSONDecodeError) as e:
            self.logger.log(f"MemoryManager: nu am putut migra {old_path}: {e}")
            return None

        os.rename(old_path, old_path + ".migrated.bak")

        return data

    def load_all(self):

        with get_connection() as conn:

            for category in self.files:

                row = conn.execute(
                    "SELECT data FROM memory WHERE category = ?",
                    (category,)
                ).fetchone()

                if row:
                    self.memory[category] = json.loads(row[0])
                    continue

                migrated = self._migrate_category_from_json(category)
                self.memory[category] = migrated or {}

                conn.execute(
                    "INSERT OR REPLACE INTO memory (category, data) VALUES (?, ?)",
                    (category, json.dumps(self.memory[category], ensure_ascii=False))
                )

    def save(self, category):

        try:
            with get_connection() as conn:
                conn.execute(
                    "INSERT OR REPLACE INTO memory (category, data) VALUES (?, ?)",
                    (category, json.dumps(self.memory[category], ensure_ascii=False))
                )

        except Exception as e:
            self.logger.log(f"MemoryManager: nu am putut salva '{category}': {e}")



    def set(self, category, key, value):

        self.memory[category][key] = value

        self.save(category)


    def get(self, category, key):

        return self.memory[category].get(key)


    def add_to_list(self, category, key, value):

        if key not in self.memory[category]:
            self.memory[category][key] = []

        if value not in self.memory[category][key]:
            self.memory[category][key].append(value)

        self.save(category)


    def get_all(self):

        return self.memory