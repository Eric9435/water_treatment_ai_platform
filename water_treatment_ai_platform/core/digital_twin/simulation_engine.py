from __future__ import annotations

from core.digital_twin.plant_model import PlantState
from core.digital_twin.hydraulics import pressure_drop_bar
from core.digital_twin.membrane_physics import membrane_flux
from core.digital_twin.energy_balance import pump_power_kw


def simulate_step(state: PlantState, control: dict) -> PlantState:
    pump_speed = float(control.get("pump_speed", 1.0))
    valve = float(control.get("valve", 1.0))
    diameter_m = float(control.get("pipe_diameter_m", 0.30))
    length_m = float(control.get("pipe_length_m", 100.0))
    membrane_coeff = float(control.get("membrane_coeff", 1.2))

    flow = state.flow_m3_h * pump_speed * valve

    loss_bar = pressure_drop_bar(flow, diameter_m=diameter_m, length_m=length_m)
    pressure = max(0.0, state.pressure_bar * pump_speed - loss_bar)

    _flux = membrane_flux(membrane_coeff, pressure, state.tds_mg_l)

    new_tds = max(1.0, state.tds_mg_l * 0.10)
    new_eff = max(40.0, state.efficiency_pct * (1 - 0.005 * max(0.0, pump_speed - 1.0)))

    head_m = pressure * 10.0
    power_kw = pump_power_kw(flow, head_m=head_m, efficiency_pct=new_eff)

    return PlantState(
        flow_m3_h=round(flow, 3),
        pressure_bar=round(pressure, 3),
        tds_mg_l=round(new_tds, 3),
        efficiency_pct=round(new_eff, 3),
        energy_kwh=round(power_kw, 3),
    )
