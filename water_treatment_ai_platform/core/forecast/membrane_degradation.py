from __future__ import annotations


def forecast_membrane_degradation(current_recovery_pct: float, decline_pct_per_period: float, periods: int = 6) -> list[dict]:
    results = []
    value = float(current_recovery_pct)

    for i in range(1, periods + 1):
        value = value * (1 - decline_pct_per_period / 100.0)
        results.append(
            {
                "period_label": f"Month {i}",
                "forecast_value": round(value, 2),
            }
        )

    return results
