from __future__ import annotations

from dataclasses import dataclass


@dataclass
class PlantState:
    flow_m3_h: float
    pressure_bar: float
    tds_mg_l: float
    efficiency_pct: float
    energy_kwh: float


def build_initial_state(data: dict) -> PlantState:
    return PlantState(
        flow_m3_h=float(data.get("flow_m3_h", 0.0)),
        pressure_bar=float(data.get("pressure_bar", 0.0)),
        tds_mg_l=float(data.get("tds_mg_l", 0.0)),
        efficiency_pct=float(data.get("efficiency_pct", 0.0)),
        energy_kwh=float(data.get("energy_kwh", 0.0)),
    )
