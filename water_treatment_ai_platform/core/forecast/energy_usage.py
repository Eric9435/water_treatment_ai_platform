from __future__ import annotations


def forecast_energy_usage(current_kwh: float, growth_pct: float, periods: int = 6) -> list[dict]:
    results = []
    energy = float(current_kwh)

    for i in range(1, periods + 1):
        energy = energy * (1 + growth_pct / 100.0)
        results.append(
            {
                "period_label": f"Month {i}",
                "forecast_value": round(energy, 2),
            }
        )

    return results
