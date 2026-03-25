from __future__ import annotations


def forecast_water_demand(current_m3_day: float, growth_pct: float, periods: int = 6) -> list[dict]:
    results = []
    demand = float(current_m3_day)

    for i in range(1, periods + 1):
        demand = demand * (1 + growth_pct / 100.0)
        results.append(
            {
                "period_label": f"Month {i}",
                "forecast_value": round(demand, 2),
            }
        )

    return results

