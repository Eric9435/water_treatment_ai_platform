from __future__ import annotations

from datetime import datetime
from storage.db import get_connection


def insert_water_quality(data: dict) -> None:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO water_quality
        (sample_name, source_type, ph, turbidity_ntu, tds_mg_l,
         conductivity_us_cm, chlorine_mg_l, hardness_mg_l,
         quality_index, status, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data.get("sample_name"),
        data.get("source_type"),
        data.get("ph"),
        data.get("turbidity_ntu"),
        data.get("tds_mg_l"),
        data.get("conductivity_us_cm"),
        data.get("chlorine_mg_l"),
        data.get("hardness_mg_l"),
        data.get("quality_index"),
        data.get("status"),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    ))

    conn.commit()
    conn.close()


def get_recent_water_quality(limit: int = 50):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM water_quality
        ORDER BY created_at DESC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()
    conn.close()

    return [dict(r) for r in rows]
