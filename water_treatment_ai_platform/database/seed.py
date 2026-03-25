from datetime import datetime
from storage.db import get_connection


def seed_water_quality():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO water_quality
        (sample_name, source_type, ph, turbidity_ntu, tds_mg_l,
         conductivity_us_cm, chlorine_mg_l, hardness_mg_l,
         quality_index, status, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        "Seed Water",
        "Test",
        7.2,
        2.0,
        180,
        320,
        0.4,
        120,
        85,
        "NORMAL",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    ))

    conn.commit()
    conn.close()


if __name__ == "__main__":
    seed_water_quality()
