import streamlit as st

from ui.components.header import render_header
from ui.components.risk_panel import render_risk_summary_boxes
from ui.components.recommendation_panel import render_recommendation_panel
from ui.components.alerts import render_status_badge
from ui.charts.bar import build_bar_chart
from ui.charts.line import build_line_chart
from core.services.history_service import get_latest_snapshot
from core.services.summary_service import generate_executive_insight, generate_auto_summary_paragraph


def render_dashboard_page():
    render_header(
        "Integrated Dashboard",
        "Combined system view across water quality, membrane, pump, and energy modules.",
    )

    snapshot = get_latest_snapshot()
    water = snapshot.get("water_quality", {})
    membrane = snapshot.get("membrane", {})
    pump = snapshot.get("pump", {})
    energy = snapshot.get("energy", {})

    render_risk_summary_boxes(
        [
            ("Quality Index", str(water.get("quality_index", "N/A"))),
            ("DP (bar)", str(membrane.get("differential_pressure", "N/A"))),
            ("Pump Efficiency", str(pump.get("efficiency_pct", "N/A"))),
            ("Specific Energy", str(energy.get("specific_energy_kwh_m3", "N/A"))),
            ("Pump Status", str(pump.get("status", "N/A"))),
            ("Energy Status", str(energy.get("status", "N/A"))),
        ]
    )

    st.markdown("### Executive Paragraph")
    st.write(generate_auto_summary_paragraph(snapshot))

    left, right = st.columns(2)
    with left:
        st.plotly_chart(
            build_bar_chart(
                ["Quality", "DP", "Pump Eff", "Spec Energy"],
                [
                    float(water.get("quality_index", 0) or 0),
                    float(membrane.get("differential_pressure", 0) or 0),
                    float(pump.get("efficiency_pct", 0) or 0),
                    float(energy.get("specific_energy_kwh_m3", 0) or 0),
                ],
                "Integrated KPI Overview",
            ),
            use_container_width=True,
        )
    with right:
        st.markdown("### Current Status")
        st.write("Water Quality")
        render_status_badge(str(water.get("status", "N/A")))
        st.write("Membrane")
        render_status_badge(str(membrane.get("status", "N/A")))
        st.write("Pump")
        render_status_badge(str(pump.get("status", "N/A")))
        st.write("Energy")
        render_status_badge(str(energy.get("status", "N/A")))

    st.plotly_chart(
        build_line_chart(
            ["Water Quality", "Membrane Recovery", "Pump Eff", "Specific Energy"],
            [
                float(water.get("quality_index", 0) or 0),
                float(membrane.get("recovery_pct", 0) or 0),
                float(pump.get("efficiency_pct", 0) or 0),
                float(energy.get("specific_energy_kwh_m3", 0) or 0),
            ],
            "Cross-Module Snapshot Trend",
            "",
        ),
        use_container_width=True,
    )

    render_recommendation_panel("Dashboard Insights", generate_executive_insight(snapshot))
