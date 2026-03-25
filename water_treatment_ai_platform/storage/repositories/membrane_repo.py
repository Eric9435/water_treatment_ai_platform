from __future__ import annotations

from datetime import datetime
from storage.db import get_connection


def insert_membrane(data: dict) -> None:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO membrane
        (skid_name, membrane_type, feed_pressure_bar, permeate_pressure_bar,
         differential_pressure, feed_flow_m3_h, permeate_flow_m3_h,
         reject_flow_m3_h, recovery_pct, rejection_pct,
         fouling_index, scaling_index, status, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data.get("skid_name"),
        data.get("membrane_type"),
        data.get("feed_pressure_bar"),
        data.get("permeate_pressure_bar"),
        data.get("differential_pressure"),
        data.get("feed_flow_m3_h"),
        data.get("permeate_flow_m3_h"),
        data.get("reject_flow_m3_h"),
        data.get("recovery_pct"),
        data.get("rejection_pct"),
        data.get("fouling_index"),
        data.get("scaling_index"),
        data.get("status"),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    ))

    conn.commit()
    conn.close()


def get_recent_membrane(limit: int = 50):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM membrane
        ORDER BY created_at DESC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()
    conn.close()

    return [dict(r) for r in rows]
