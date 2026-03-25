from __future__ import annotations

from core.services.history_service import get_latest_snapshot
from core.services.summary_service import (
    generate_auto_summary_paragraph,
    generate_executive_insight,
)
from reports.builder import build_report_sections


def build_full_executive_report() -> dict:
    snapshot = get_latest_snapshot()

    summary = generate_auto_summary_paragraph(snapshot)
    insights = generate_executive_insight(snapshot)
    sections = build_report_sections(snapshot)

    return {
        "summary": summary,
        "insights": insights,
        "sections": sections,
        "snapshot": snapshot,
    }
