from __future__ import annotations

from datetime import datetime
from storage.db import get_connection


def insert_pump(data: dict) -> None:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO pump
        (pump_name, line_name, flow_m3_h, head_m, power_kw,
         current_a, runtime_hr, efficiency_pct, cavitation_risk,
         status, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data.get("pump_name"),
        data.get("line_name"),
        data.get("flow_m3_h"),
        data.get("head_m"),
        data.get("power_kw"),
        data.get("current_a"),
        data.get("runtime_hr"),
        data.get("efficiency_pct"),
        data.get("cavitation_risk"),
        data.get("status"),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    ))

    conn.commit()
    conn.close()


def get_recent_pump(limit: int = 50):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM pump
        ORDER BY created_at DESC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()
    conn.close()

    return [dict(r) for r in rows]
