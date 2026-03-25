from __future__ import annotations

from datetime import datetime
from storage.db import get_connection


def insert_energy(data: dict) -> None:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO energy
        (area_name, power_kw, hours, total_energy_kwh,
         treated_water_m3, specific_energy_kwh_m3,
         chemical_cost_mmk, energy_cost_mmk,
         total_cost_mmk, status, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data.get("area_name"),
        data.get("power_kw"),
        data.get("hours"),
        data.get("total_energy_kwh"),
        data.get("treated_water_m3"),
        data.get("specific_energy_kwh_m3"),
        data.get("chemical_cost_mmk"),
        data.get("energy_cost_mmk"),
        data.get("total_cost_mmk"),
        data.get("status"),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    ))

    conn.commit()
    conn.close()


def get_recent_energy(limit: int = 50):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM energy
        ORDER BY created_at DESC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()
    conn.close()

    return [dict(r) for r in rows]
