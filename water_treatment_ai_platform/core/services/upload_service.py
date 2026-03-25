from __future__ import annotations

import pandas as pd

from core.services.analysis_service import (
    analyze_water_quality_input,
    analyze_membrane_input,
    analyze_pump_input,
    analyze_energy_input,
)
from storage.repositories.water_quality_repo import insert_water_quality
from storage.repositories.membrane_repo import insert_membrane
from storage.repositories.pump_repo import insert_pump
from storage.repositories.energy_repo import insert_energy


def import_water_quality_csv(uploaded_file) -> int:
    df = pd.read_csv(uploaded_file)
    count = 0

    for _, row in df.iterrows():
        result = analyze_water_quality_input(
            {
                "sample_name": row["sample_name"],
                "source_type": row["source_type"],
                "ph": row["ph"],
                "turbidity_ntu": row["turbidity_ntu"],
                "tds_mg_l": row["tds_mg_l"],
                "conductivity_us_cm": row["conductivity_us_cm"],
                "chlorine_mg_l": row["chlorine_mg_l"],
                "hardness_mg_l": row["hardness_mg_l"],
            }
        )
        insert_water_quality(result)
        count += 1

    return count


def import_membrane_csv(uploaded_file) -> int:
    df = pd.read_csv(uploaded_file)
    count = 0

    for _, row in df.iterrows():
        result = analyze_membrane_input(
            {
                "skid_name": row["skid_name"],
                "membrane_type": row["membrane_type"],
                "feed_pressure_bar": row["feed_pressure_bar"],
                "permeate_pressure_bar": row["permeate_pressure_bar"],
                "feed_flow_m3_h": row["feed_flow_m3_h"],
                "permeate_flow_m3_h": row["permeate_flow_m3_h"],
                "reject_flow_m3_h": row["reject_flow_m3_h"],
                "feed_tds_mg_l": row["feed_tds_mg_l"],
                "permeate_tds_mg_l": row["permeate_tds_mg_l"],
            }
        )
        insert_membrane(result)
        count += 1

    return count


def import_pump_csv(uploaded_file) -> int:
    df = pd.read_csv(uploaded_file)
    count = 0

    for _, row in df.iterrows():
        result = analyze_pump_input(
            {
                "pump_name": row["pump_name"],
                "line_name": row["line_name"],
                "flow_m3_h": row["flow_m3_h"],
                "head_m": row["head_m"],
                "power_kw": row["power_kw"],
                "current_a": row["current_a"],
                "runtime_hr": row["runtime_hr"],
                "suction_pressure_bar": row["suction_pressure_bar"],
            }
        )
        insert_pump(result)
        count += 1

    return count


def import_energy_csv(uploaded_file) -> int:
    df = pd.read_csv(uploaded_file)
    count = 0

    for _, row in df.iterrows():
        result = analyze_energy_input(
            {
                "area_name": row["area_name"],
                "power_kw": row["power_kw"],
                "hours": row["hours"],
                "treated_water_m3": row["treated_water_m3"],
                "chemical_cost_mmk": row["chemical_cost_mmk"],
                "energy_cost_mmk": row["energy_cost_mmk"],
            }
        )
        insert_energy(result)
        count += 1

    return count
