from __future__ import annotations

from storage.repositories.water_quality_repo import get_recent_water_quality
from storage.repositories.membrane_repo import get_recent_membrane
from storage.repositories.pump_repo import get_recent_pump
from storage.repositories.energy_repo import get_recent_energy
from storage.repositories.forecast_repo import get_recent_forecasts
from storage.repositories.report_repo import get_recent_reports


def get_latest_snapshot() -> dict:
    water = get_recent_water_quality(limit=1)
    membrane = get_recent_membrane(limit=1)
    pump = get_recent_pump(limit=1)
    energy = get_recent_energy(limit=1)

    return {
        "water_quality": water[0] if water else {},
        "membrane": membrane[0] if membrane else {},
        "pump": pump[0] if pump else {},
        "energy": energy[0] if energy else {},
    }


def get_module_history(module_name: str, limit: int = 50) -> list[dict]:
    if module_name == "water_quality":
        return get_recent_water_quality(limit=limit)
    if module_name == "membrane":
        return get_recent_membrane(limit=limit)
    if module_name == "pump":
        return get_recent_pump(limit=limit)
    if module_name == "energy":
        return get_recent_energy(limit=limit)
    if module_name == "forecast":
        return get_recent_forecasts(limit=limit)
    if module_name == "report":
        return get_recent_reports(limit=limit)
    return []
