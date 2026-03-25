from __future__ import annotations

from core.digital_twin.plant_model import PlantState


def estimate_state(measured: dict) -> PlantState:
    return PlantState(
        flow_m3_h=float(measured.get("flow_m3_h", 0.0)),
        pressure_bar=float(measured.get("pressure_bar", 0.0)),
        tds_mg_l=float(measured.get("tds_mg_l", 0.0)),
        efficiency_pct=float(measured.get("efficiency_pct", 0.0)),
        energy_kwh=float(measured.get("energy_kwh", 0.0)),
    )



