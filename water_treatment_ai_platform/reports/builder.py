from __future__ import annotations

from core.services.summary_service import generate_auto_summary_paragraph, generate_executive_insight


def build_report_sections(snapshot: dict) -> dict[str, list[str]]:
    summary = generate_auto_summary_paragraph(snapshot)
    insights = generate_executive_insight(snapshot)

    coverage = []
    for key, value in snapshot.items():
        coverage.append(f"{key}: {'available' if value else 'no data'}")

    return {
        "Executive Summary": [summary],
        "Executive Insights": insights,
        "Snapshot Coverage": coverage,
    }
