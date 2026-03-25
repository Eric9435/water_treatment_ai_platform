import streamlit as st

from core.services.analysis_service import analyze_pump_input
from storage.repositories.pump_repo import insert_pump, get_recent_pump
from ui.components.header import render_header
from ui.components.kpi_cards import render_kpi_cards
from ui.components.alerts import render_status_badge, render_issue_list
from ui.components.recommendation_panel import render_recommendation_panel
from ui.charts.gauge import build_gauge_chart
from ui.charts.bar import build_bar_chart


def render_pumps_page():
    render_header(
        "Pump Analysis",
        "Analyze pump hydraulic performance, efficiency, runtime, and cavitation risk.",
    )

    with st.form("pump_form"):
        col1, col2 = st.columns(2)

        with col1:
            pump_name = st.text_input("Pump Name", "Feed Pump-01")
            line_name = st.text_input("Line Name", "Intake Line")
            flow_m3_h = st.number_input("Flow (m3/h)", value=85.0)
            head_m = st.number_input("Head (m)", value=32.0)

        with col2:
            power_kw = st.number_input("Power (kW)", value=18.5)
            current_a = st.number_input("Current (A)", value=31.0)
            runtime_hr = st.number_input("Runtime (hr)", value=14.0)
            suction_pressure_bar = st.number_input("Suction Pressure (bar)", value=2.2)

        submitted = st.form_submit_button("Analyze Pump")

    if submitted:
        result = analyze_pump_input(
            {
                "pump_name": pump_name,
                "line_name": line_name,
                "flow_m3_h": flow_m3_h,
                "head_m": head_m,
                "power_kw": power_kw,
                "current_a": current_a,
                "runtime_hr": runtime_hr,
                "suction_pressure_bar": suction_pressure_bar,
            }
        )
        insert_pump(result)
        st.success("Pump analysis completed and saved.")

        render_kpi_cards(
            [
                {"label": "Efficiency", "value": result["efficiency_pct"], "css_class": "status-critical" if result["efficiency_pct"] < 60 else "status-warning" if result["efficiency_pct"] < 75 else "status-normal"},
                {"label": "Flow", "value": result["flow_m3_h"], "css_class": "status-normal"},
                {"label": "Head", "value": result["head_m"], "css_class": "status-normal"},
                {"label": "Runtime", "value": result["runtime_hr"], "css_class": "status-warning" if result["runtime_hr"] > 20 else "status-normal"},
            ]
        )

        c1, c2 = st.columns(2)
        with c1:
            st.plotly_chart(build_gauge_chart(result["efficiency_pct"], "Pump Efficiency"), use_container_width=True)
        with c2:
            st.markdown("### Status")
            render_status_badge(result["status"])
            st.write(f"**Pump:** {result['pump_name']}")
            st.write(f"**Line:** {result['line_name']}")

        issues = []
        if result["efficiency_pct"] < 60:
            issues.append("Pump efficiency is poor.")
        if result["status"] == "CRITICAL":
            issues.append("Low suction pressure indicates cavitation risk.")

        st.plotly_chart(
            build_bar_chart(
                ["Flow", "Head", "Power", "Current"],
                [result["flow_m3_h"], result["head_m"], result["power_kw"], result["current_a"]],
                "Pump Operating Overview",
            ),
            use_container_width=True,
        )

        render_issue_list("Detected Issues", issues)
        render_recommendation_panel(
            "Recommendations",
            [
                "Inspect suction conditions if cavitation risk is present.",
                "Review operating point if pump efficiency is poor.",
                "Track runtime and duty-standby rotation.",
            ],
        )

    st.markdown("---")
    recent = get_recent_pump(limit=5)
    if recent:
        st.dataframe(recent, use_container_width=True)
