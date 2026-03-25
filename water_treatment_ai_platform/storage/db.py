from __future__ import annotations

import sqlite3
from pathlib import Path
from config import DB_PATH, DATABASE_DIR


def get_connection() -> sqlite3.Connection:
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_connection()
    cursor = conn.cursor()

    schema_file = Path(__file__).resolve().parents[1] / "database" / "schema.sql"

    with open(schema_file, "r", encoding="utf-8") as f:
        cursor.executescript(f.read())

    conn.commit()
    conn.close()
