import streamlit as st

from core.services.analysis_service import run_ai_analysis
from ui.components.header import render_header
from ui.components.alerts import render_status_badge
from ui.components.recommendation_panel import render_recommendation_panel
from ui.charts.gauge import build_gauge_chart
from ui.charts.bar import build_bar_chart


def render_ai_analysis_page():
    render_header(
        "AI Analysis",
        "Run offline AI-based prediction, anomaly scoring, and confidence assessment.",
    )

    with st.form("ai_form"):
        col1, col2 = st.columns(2)

        with col1:
            ph = st.number_input("pH", value=7.1)
            turbidity_ntu = st.number_input("Turbidity (NTU)", value=8.0)
            tds_mg_l = st.number_input("TDS (mg/L)", value=420.0)
            chlorine_mg_l = st.number_input("Chlorine (mg/L)", value=0.15)
            hardness_mg_l = st.number_input("Hardness (mg/L)", value=180.0)
            feed_pressure_bar = st.number_input("Feed Pressure (bar)", value=12.0)
            permeate_pressure_bar = st.number_input("Permeate Pressure (bar)", value=1.5)

        with col2:
            recovery_pct = st.number_input("Recovery (%)", value=65.0)
            rejection_pct = st.number_input("Rejection (%)", value=93.0)
            flow_m3_h = st.number_input("Flow (m3/h)", value=85.0)
            head_m = st.number_input("Head (m)", value=32.0)
            power_kw = st.number_input("Power (kW)", value=19.5)
            runtime_hr = st.number_input("Runtime (hr)", value=14.0)
            specific_energy_kwh_m3 = st.number_input("Specific Energy (kWh/m3)", value=1.61)

        submitted = st.form_submit_button("Run AI Analysis")

    if submitted:
        result = run_ai_analysis(
            {
                "ph": ph,
                "turbidity_ntu": turbidity_ntu,
                "tds_mg_l": tds_mg_l,
                "chlorine_mg_l": chlorine_mg_l,
                "hardness_mg_l": hardness_mg_l,
                "feed_pressure_bar": feed_pressure_bar,
                "permeate_pressure_bar": permeate_pressure_bar,
                "recovery_pct": recovery_pct,
                "rejection_pct": rejection_pct,
                "flow_m3_h": flow_m3_h,
                "head_m": head_m,
                "power_kw": power_kw,
                "runtime_hr": runtime_hr,
                "specific_energy_kwh_m3": specific_energy_kwh_m3,
            }
        )

        c1, c2 = st.columns(2)
        with c1:
            st.plotly_chart(build_gauge_chart(result["confidence_score"], "Confidence Score"), use_container_width=True)
        with c2:
            st.plotly_chart(build_gauge_chart(result["anomaly_score"], "Anomaly Score"), use_container_width=True)

        st.markdown("### AI Prediction")
        render_status_badge(result["prediction_label"])
        st.write(f"**Anomaly Status:** {result['anomaly_status']}")

        if result["probabilities"]:
            st.plotly_chart(
                build_bar_chart(
                    list(result["probabilities"].keys()),
                    list(result["probabilities"].values()),
                    "Prediction Probability Distribution",
                ),
                use_container_width=True,
            )

        render_recommendation_panel(
            "AI Interpretation",
            [
                f"Prediction label: {result['prediction_label']}",
                f"Confidence: {result['confidence_score']}%",
                f"Anomaly score: {result['anomaly_score']}",
                f"Anomaly status: {result['anomaly_status']}",
            ],
        )

        st.markdown("### Feature Values")
        st.json(result["feature_values"])
