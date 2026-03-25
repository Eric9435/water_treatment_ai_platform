from __future__ import annotations

from core.digital_twin.simulation_engine import simulate_step
from core.digital_twin.plant_model import PlantState


def run_scenario(initial_state: PlantState, steps: int = 10, control: dict | None = None) -> list[PlantState]:
    history: list[PlantState] = []
    current = initial_state

    for _ in range(steps):
        current = simulate_step(current, control or {})
        history.append(current)

    return history
