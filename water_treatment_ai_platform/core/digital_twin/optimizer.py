from __future__ import annotations

from core.digital_twin.simulation_engine import simulate_step
from core.digital_twin.plant_model import PlantState


def optimize_energy(initial_state: PlantState) -> PlantState:
    best_state = initial_state
    best_energy = initial_state.energy_kwh

    for speed in [0.8, 0.9, 1.0, 1.1]:
        trial = simulate_step(initial_state, {"pump_speed": speed, "valve": 1.0})
        if trial.energy_kwh < best_energy:
            best_energy = trial.energy_kwh
            best_state = trial

    return best_state
