from __future__ import annotations


def forecast_chemical_usage(current_dose: float, growth_pct: float, periods: int = 6) -> list[dict]:
    results = []
    dose = float(current_dose)

    for i in range(1, periods + 1):
        dose = dose * (1 + growth_pct / 100.0)
        results.append(
            {
                "period_label": f"Month {i}",
                "forecast_value": round(dose, 2),
            }
        )

    return results
