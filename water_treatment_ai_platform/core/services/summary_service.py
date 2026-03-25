from __future__ import annotations


def generate_water_quality_summary(record: dict) -> list[str]:
    lines = []

    q_index = float(record.get("quality_index", 0))
    status = record.get("status", "UNKNOWN")

    lines.append(f"Water quality index = {q_index:.2f}.")
    lines.append(f"Overall water quality status = {status}.")

    if record.get("ph_status") == "CRITICAL":
        lines.append("pH is outside acceptable range.")
    if record.get("turbidity_status") == "WARNING":
        lines.append("Turbidity is above recommended threshold.")
    if record.get("tds_status") == "WARNING":
        lines.append("TDS is above recommended threshold.")
    if record.get("chlorine_status") == "CRITICAL":
        lines.append("Chlorine is outside acceptable range.")
    if record.get("hardness_status") == "WARNING":
        lines.append("Hardness is above target limit.")

    return lines


def generate_membrane_summary(record: dict) -> list[str]:
    lines = []

    lines.append(f"Differential pressure = {record.get('differential_pressure', 0)} bar.")
    lines.append(f"Recovery = {record.get('recovery_pct', 0)}%.")
    lines.append(f"Rejection = {record.get('rejection_pct', 0)}%.")
    lines.append(f"Membrane status = {record.get('status', 'UNKNOWN')}.")

    if float(record.get("differential_pressure", 0)) > 2:
        lines.append("Differential pressure is elevated, possible fouling risk.")

    return lines


def generate_pump_summary(record: dict) -> list[str]:
    lines = []

    lines.append(f"Pump efficiency = {record.get('efficiency_pct', 0)}.")
    lines.append(f"Pump runtime = {record.get('runtime_hr', 0)} hr.")
    lines.append(f"Pump status = {record.get('status', 'UNKNOWN')}.")

    if float(record.get("efficiency_pct", 0)) < 60:
        lines.append("Pump efficiency is poor and should be reviewed.")

    return lines


def generate_energy_summary(record: dict) -> list[str]:
    lines = []

    lines.append(f"Total energy = {record.get('total_energy_kwh', 0)} kWh.")
    lines.append(f"Specific energy = {record.get('specific_energy_kwh_m3', 0)} kWh/m3.")
    lines.append(f"Total cost = {record.get('total_cost_mmk', 0)} MMK.")
    lines.append(f"Energy status = {record.get('status', 'UNKNOWN')}.")

    return lines


def generate_auto_summary_paragraph(snapshot: dict) -> str:
    parts = []

    if snapshot.get("water_quality"):
        parts.append(
            f"water quality index at {snapshot['water_quality'].get('quality_index', 0)}"
        )

    if snapshot.get("membrane"):
        parts.append(
            f"membrane differential pressure at {snapshot['membrane'].get('differential_pressure', 0)} bar"
        )

    if snapshot.get("pump"):
        parts.append(
            f"pump efficiency at {snapshot['pump'].get('efficiency_pct', 0)}"
        )

    if snapshot.get("energy"):
        parts.append(
            f"specific energy at {snapshot['energy'].get('specific_energy_kwh_m3', 0)} kWh/m3"
        )

    if not parts:
        return "No system data is available."

    return "Latest plant snapshot indicates " + ", ".join(parts) + "."


def generate_executive_insight(snapshot: dict) -> list[str]:
    insights = []

    if snapshot.get("water_quality"):
        insights.extend(generate_water_quality_summary(snapshot["water_quality"]))

    if snapshot.get("membrane"):
        insights.extend(generate_membrane_summary(snapshot["membrane"]))

    if snapshot.get("pump"):
        insights.extend(generate_pump_summary(snapshot["pump"]))

    if snapshot.get("energy"):
        insights.extend(generate_energy_summary(snapshot["energy"]))

    if not insights:
        insights.append("System is operating with no available insights yet.")

    return insights
