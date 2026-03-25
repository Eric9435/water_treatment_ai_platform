from __future__ import annotations

from datetime import datetime
from storage.db import get_connection


def insert_forecast(
    forecast_type: str,
    asset_name: str,
    period_label: str,
    forecast_value: float,
    scenario_name: str = "Base",
) -> None:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO forecast
        (forecast_type, asset_name, period_label, forecast_value, scenario_name, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        forecast_type,
        asset_name,
        period_label,
        forecast_value,
        scenario_name,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    ))

    conn.commit()
    conn.close()


def get_recent_forecasts(limit: int = 50):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM forecast
        ORDER BY created_at DESC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()
    conn.close()

    return [dict(r) for r in rows]
