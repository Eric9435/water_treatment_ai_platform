from __future__ import annotations

from core.digital_twin.physics import RHO_WATER, G


def pump_power_kw(flow_m3_h: float, head_m: float, efficiency_pct: float) -> float:
    if flow_m3_h <= 0 or head_m <= 0 or efficiency_pct <= 0:
        return 0.0

    flow_m3_s = flow_m3_h / 3600.0
    efficiency = efficiency_pct / 100.0

    power_w = (RHO_WATER * G * flow_m3_s * head_m) / efficiency
    return power_w / 1000.0


def specific_energy_kw_per_m3h(power_kw: float, flow_m3_h: float) -> float:
    if flow_m3_h == 0:
        return 0.0
    return power_kw / flow_m3_h
