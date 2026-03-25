from __future__ import annotations

from core.water_quality.ph import check_ph
from core.water_quality.turbidity import check_turbidity
from core.water_quality.tds import check_tds
from core.water_quality.chlorine import check_chlorine
from core.water_quality.hardness import check_hardness
from core.water_quality.quality_index import calculate_quality_index

from core.membrane.pressure import calculate_dp
from core.membrane.recovery import calculate_recovery
from core.membrane.rejection import calculate_rejection
from core.membrane.fouling import fouling_index

from core.pumps.efficiency import calculate_efficiency
from core.pumps.cavitation import check_cavitation

from core.energy.consumption import total_energy
from core.energy.specific_energy import specific_energy
from core.energy.cost import total_cost
from core.energy.kpi import energy_status

from core.prediction.inference import predict_from_payload


def _merge_status(status_list: list[str]) -> str:
    if "CRITICAL" in status_list:
        return "CRITICAL"
    if "WARNING" in status_list:
        return "WARNING"
    return "NORMAL"


def analyze_water_quality_input(payload: dict) -> dict:
    ph_status, ph_score = check_ph(float(payload["ph"]))
    turbidity_status, turbidity_score = check_turbidity(float(payload["turbidity_ntu"]))
    tds_status, tds_score = check_tds(float(payload["tds_mg_l"]))
    chlorine_status, chlorine_score = check_chlorine(float(payload["chlorine_mg_l"]))
    hardness_status, hardness_score = check_hardness(float(payload["hardness_mg_l"]))

    quality_index = calculate_quality_index(
        [ph_score, turbidity_score, tds_score, chlorine_score, hardness_score]
    )

    status = _merge_status([
        ph_status,
        turbidity_status,
        tds_status,
        chlorine_status,
        hardness_status,
    ])

    return {
        "sample_name": payload["sample_name"],
        "source_type": payload["source_type"],
        "ph": float(payload["ph"]),
        "turbidity_ntu": float(payload["turbidity_ntu"]),
        "tds_mg_l": float(payload["tds_mg_l"]),
        "conductivity_us_cm": float(payload["conductivity_us_cm"]),
        "chlorine_mg_l": float(payload["chlorine_mg_l"]),
        "hardness_mg_l": float(payload["hardness_mg_l"]),
        "quality_index": round(quality_index, 2),
        "status": status,
        "ph_status": ph_status,
        "turbidity_status": turbidity_status,
        "tds_status": tds_status,
        "chlorine_status": chlorine_status,
        "hardness_status": hardness_status,
    }


def analyze_membrane_input(payload: dict) -> dict:
    dp = calculate_dp(
        float(payload["feed_pressure_bar"]),
        float(payload["permeate_pressure_bar"]),
    )

    recovery = calculate_recovery(
        float(payload["feed_flow_m3_h"]),
        float(payload["permeate_flow_m3_h"]),
    )

    rejection = calculate_rejection(
        float(payload["feed_tds_mg_l"]),
        float(payload["permeate_tds_mg_l"]),
    )

    fouling_value, fouling_status = fouling_index(dp)

    return {
        "skid_name": payload["skid_name"],
        "membrane_type": payload["membrane_type"],
        "feed_pressure_bar": float(payload["feed_pressure_bar"]),
        "permeate_pressure_bar": float(payload["permeate_pressure_bar"]),
        "differential_pressure": round(dp, 3),
        "feed_flow_m3_h": float(payload["feed_flow_m3_h"]),
        "permeate_flow_m3_h": float(payload["permeate_flow_m3_h"]),
        "reject_flow_m3_h": float(payload["reject_flow_m3_h"]),
        "recovery_pct": round(recovery, 2),
        "rejection_pct": round(rejection, 2),
        "fouling_index": round(fouling_value, 2),
        "scaling_index": 0.0,
        "status": fouling_status,
    }


def analyze_pump_input(payload: dict) -> dict:
    efficiency = calculate_efficiency(
        float(payload["flow_m3_h"]),
        float(payload["head_m"]),
        float(payload["power_kw"]),
    )

    cavitation_status, cavitation_score = check_cavitation(
        float(payload["suction_pressure_bar"])
    )

    status = cavitation_status
    if efficiency < 60 and status != "CRITICAL":
        status = "WARNING"

    return {
        "pump_name": payload["pump_name"],
        "line_name": payload["line_name"],
        "flow_m3_h": float(payload["flow_m3_h"]),
        "head_m": float(payload["head_m"]),
        "power_kw": float(payload["power_kw"]),
        "current_a": float(payload["current_a"]),
        "runtime_hr": float(payload["runtime_hr"]),
        "efficiency_pct": round(efficiency, 2),
        "cavitation_risk": cavitation_score,
        "status": status,
    }


def analyze_energy_input(payload: dict) -> dict:
    total_kwh = total_energy(
        float(payload["power_kw"]),
        float(payload["hours"]),
    )
    se = specific_energy(
        total_kwh,
        float(payload["treated_water_m3"]),
    )
    total_cost_value = total_cost(
        float(payload["chemical_cost_mmk"]),
        float(payload["energy_cost_mmk"]),
    )
    status = energy_status(se)

    return {
        "area_name": payload["area_name"],
        "power_kw": float(payload["power_kw"]),
        "hours": float(payload["hours"]),
        "total_energy_kwh": round(total_kwh, 2),
        "treated_water_m3": float(payload["treated_water_m3"]),
        "specific_energy_kwh_m3": round(se, 4),
        "chemical_cost_mmk": float(payload["chemical_cost_mmk"]),
        "energy_cost_mmk": float(payload["energy_cost_mmk"]),
        "total_cost_mmk": round(total_cost_value, 2),
        "status": status,
    }


def run_ai_analysis(payload: dict) -> dict:
    return predict_from_payload(payload)
