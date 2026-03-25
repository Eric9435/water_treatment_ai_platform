from __future__ import annotations

from pprint import pprint

from core.prediction.inference import predict_from_payload


def main() -> None:
    sample_payload = {
        "ph": 7.1,
        "turbidity_ntu": 8.0,
        "tds_mg_l": 420.0,
        "chlorine_mg_l": 0.15,
        "hardness_mg_l": 180.0,
        "feed_pressure_bar": 12.0,
        "permeate_pressure_bar": 1.5,
        "recovery_pct": 65.0,
        "rejection_pct": 93.0,
        "flow_m3_h": 85.0,
        "head_m": 32.0,
        "power_kw": 19.5,
        "runtime_hr": 14.0,
        "specific_energy_kwh_m3": 1.61,
    }

    result = predict_from_payload(sample_payload)
    pprint(result)


if __name__ == "__main__":
    main()
