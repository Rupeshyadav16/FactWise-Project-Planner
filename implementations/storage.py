
import json
import os
import uuid
from pathlib import Path
from datetime import datetime, timezone


BASE_DIR = Path(__file__).resolve().parent.parent
DB_DIR = BASE_DIR / "db"


class JSONStorage:

    @staticmethod
    def read(collection):
        DB_DIR.mkdir(parents=True, exist_ok=True)
        path = DB_DIR / f"{collection}.json"

        if not path.exists():
            return []

        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    @staticmethod
    def write(collection, records):
        DB_DIR.mkdir(parents=True, exist_ok=True)
        path = DB_DIR / f"{collection}.json"
        temp_path = path.with_suffix(".tmp")

        with temp_path.open("w", encoding="utf-8") as file:
            json.dump(records, file, indent=4)

        os.replace(temp_path, path)

    @staticmethod
    def new_id():
        return str(uuid.uuid4())

    @staticmethod
    def current_time():
        return datetime.now(timezone.utc).isoformat()
