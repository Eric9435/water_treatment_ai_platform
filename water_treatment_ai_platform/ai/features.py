from __future__ import annotations

from typing import Any

FEATURE_COLUMNS = [
    "ph",
    "turbidity_ntu",
    "tds_mg_l",
    "chlorine_mg_l",
    "hardness_mg_l",
    "feed_pressure_bar",
    "permeate_pressure_bar",
    "recovery_pct",
    "rejection_pct",
    "flow_m3_h",
    "head_m",
    "power_kw",
    "runtime_hr",
    "specific_energy_kwh_m3",
]


def to_float(value: Any, default: float = 0.0) -> float:
    try:
        if value is None:
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def build_feature_vector(payload: dict[str, Any]) -> list[float]:
    return [to_float(payload.get(col, 0.0)) for col in FEATURE_COLUMNS]


def build_feature_dict(payload: dict[str, Any]) -> dict[str, float]:
    return {col: to_float(payload.get(col, 0.0)) for col in FEATURE_COLUMNS}
