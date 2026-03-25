from __future__ import annotations


def calculate_anomaly_score(feature_dict: dict[str, float]) -> float:
    score = 0.0

    ph = feature_dict.get("ph", 7.0)
    turbidity = feature_dict.get("turbidity_ntu", 0.0)
    tds = feature_dict.get("tds_mg_l", 0.0)
    chlorine = feature_dict.get("chlorine_mg_l", 0.0)
    recovery = feature_dict.get("recovery_pct", 0.0)
    rejection = feature_dict.get("rejection_pct", 0.0)
    runtime = feature_dict.get("runtime_hr", 0.0)
    se = feature_dict.get("specific_energy_kwh_m3", 0.0)

    if ph < 6.5 or ph > 8.5:
        score += 15

    if turbidity > 5:
        score += min((turbidity - 5) * 2, 20)

    if tds > 500:
        score += min((tds - 500) / 50, 15)

    if chlorine < 0.2 or chlorine > 0.8:
        score += 15

    if recovery < 60:
        score += 12

    if rejection < 90:
        score += 15

    if runtime > 20:
        score += 8

    if se > 1.5:
        score += min((se - 1.5) * 20, 15)

    return round(min(score, 100.0), 2)


def anomaly_level(score: float) -> str:
    if score >= 70:
        return "CRITICAL"
    if score >= 40:
        return "WARNING"
    return "NORMAL"
