from ui.components.header import render_header
from ui.components.risk_panel import render_risk_summary_boxes
from ui.components.recommendation_panel import render_recommendation_panel
from ui.components.animations import render_animated_status_box
from core.services.history_service import get_latest_snapshot
from core.services.summary_service import generate_auto_summary_paragraph, generate_executive_insight
import streamlit as st


def render_home_page():
    render_header(
        "Water Treatment AI Platform",
        "Offline AI-based monitoring, diagnosis, reporting, and digital-twin-ready water treatment intelligence platform.",
    )

    snapshot = get_latest_snapshot()
    st.markdown("### Executive Overview")
    st.write(generate_auto_summary_paragraph(snapshot))

    render_risk_summary_boxes(
        [
            ("Water Quality", str(snapshot.get("water_quality", {}).get("status", "N/A"))),
            ("Membrane", str(snapshot.get("membrane", {}).get("status", "N/A"))),
            ("Pump", str(snapshot.get("pump", {}).get("status", "N/A"))),
            ("Energy", str(snapshot.get("energy", {}).get("status", "N/A"))),
        ]
    )

    c1, c2, c3 = st.columns(3)
    with c1:
        render_animated_status_box(
            "Water Quality",
            str(snapshot.get("water_quality", {}).get("status", "N/A")),
            str(snapshot.get("water_quality", {}).get("status", "NORMAL")),
        )
    with c2:
        render_animated_status_box(
            "Membrane",
            str(snapshot.get("membrane", {}).get("status", "N/A")),
            str(snapshot.get("membrane", {}).get("status", "NORMAL")),
        )
    with c3:
        render_animated_status_box(
            "Pump",
            str(snapshot.get("pump", {}).get("status", "N/A")),
            str(snapshot.get("pump", {}).get("status", "NORMAL")),
        )

    st.markdown("---")
    render_recommendation_panel("Executive Insights", generate_executive_insight(snapshot))
