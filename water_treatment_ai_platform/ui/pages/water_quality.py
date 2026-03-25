import streamlit as st

from core.services.analysis_service import analyze_water_quality_input
from storage.repositories.water_quality_repo import insert_water_quality, get_recent_water_quality
from ui.components.header import render_header
from ui.components.kpi_cards import render_kpi_cards
from ui.components.alerts import render_status_badge, render_issue_list
from ui.components.recommendation_panel import render_recommendation_panel
from ui.charts.gauge import build_gauge_chart
from ui.charts.bar import build_bar_chart


def render_water_quality_page():
    render_header(
        "Water Quality Analysis",
        "Analyze water quality parameters, compliance status, and engineering risk.",
    )

    with st.form("water_quality_form"):
        col1, col2 = st.columns(2)

        with col1:
            sample_name = st.text_input("Sample Name", "Raw Water A")
            source_type = st.text_input("Source Type", "River")
            ph = st.number_input("pH", value=7.2)
            turbidity_ntu = st.number_input("Turbidity (NTU)", value=14.5)

        with col2:
            tds_mg_l = st.number_input("TDS (mg/L)", value=220.0)
            conductivity_us_cm = st.number_input("Conductivity (uS/cm)", value=410.0)
            chlorine_mg_l = st.number_input("Chlorine (mg/L)", value=0.2)
            hardness_mg_l = st.number_input("Hardness (mg/L)", value=130.0)

        submitted = st.form_submit_button("Analyze Water Quality")

    if submitted:
        result = analyze_water_quality_input(
            {
                "sample_name": sample_name,
                "source_type": source_type,
                "ph": ph,
                "turbidity_ntu": turbidity_ntu,
                "tds_mg_l": tds_mg_l,
                "conductivity_us_cm": conductivity_us_cm,
                "chlorine_mg_l": chlorine_mg_l,
                "hardness_mg_l": hardness_mg_l,
            }
        )
        insert_water_quality(result)
        st.success("Water quality analysis completed and saved.")

        render_kpi_cards(
            [
                {"label": "Quality Index", "value": result["quality_index"], "css_class": "status-normal" if result["quality_index"] >= 80 else "status-warning" if result["quality_index"] >= 60 else "status-critical"},
                {"label": "pH", "value": result["ph"], "css_class": "status-normal"},
                {"label": "Turbidity", "value": result["turbidity_ntu"], "css_class": "status-critical" if result["turbidity_ntu"] > 5 else "status-normal"},
                {"label": "TDS", "value": result["tds_mg_l"], "css_class": "status-warning" if result["tds_mg_l"] > 500 else "status-normal"},
            ]
        )

        c1, c2 = st.columns(2)
        with c1:
            st.plotly_chart(build_gauge_chart(result["quality_index"], "Quality Index"), use_container_width=True)
        with c2:
            st.markdown("### Status")
            render_status_badge(result["status"])
            st.write(f"**Sample:** {result['sample_name']}")
            st.write(f"**Source:** {result['source_type']}")

        issue_lines = []
        if result["ph_status"] == "CRITICAL":
            issue_lines.append("pH is outside acceptable range.")
        if result["turbidity_status"] == "WARNING":
            issue_lines.append("Turbidity is above recommended threshold.")
        if result["tds_status"] == "WARNING":
            issue_lines.append("TDS is above recommended threshold.")
        if result["chlorine_status"] == "CRITICAL":
            issue_lines.append("Chlorine is outside acceptable range.")
        if result["hardness_status"] == "WARNING":
            issue_lines.append("Hardness is above target limit.")

        st.plotly_chart(
            build_bar_chart(
                ["pH", "Turbidity", "TDS", "Chlorine", "Hardness"],
                [result["ph"], result["turbidity_ntu"], result["tds_mg_l"], result["chlorine_mg_l"], result["hardness_mg_l"]],
                "Water Quality Parameter Overview",
            ),
            use_container_width=True,
        )

        render_issue_list("Detected Issues", issue_lines)
        render_recommendation_panel(
            "Recommendations",
            [
                "Review coagulation and filtration if turbidity is high.",
                "Adjust dosing if chlorine is outside target range.",
                "Monitor dissolved solids and source-water quality trend.",
            ],
        )

    st.markdown("---")
    st.markdown("### Latest Records")
    recent = get_recent_water_quality(limit=5)
    if recent:
        st.dataframe(recent, use_container_width=True)
