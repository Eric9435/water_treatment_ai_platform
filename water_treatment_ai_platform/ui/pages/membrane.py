import streamlit as st

from core.services.analysis_service import analyze_membrane_input
from storage.repositories.membrane_repo import insert_membrane, get_recent_membrane
from ui.components.header import render_header
from ui.components.kpi_cards import render_kpi_cards
from ui.components.alerts import render_status_badge, render_issue_list
from ui.components.recommendation_panel import render_recommendation_panel
from ui.charts.gauge import build_gauge_chart
from ui.charts.bar import build_bar_chart
from ui.charts.pie import build_pie_chart


def render_membrane_page():
    render_header(
        "Membrane Analysis",
        "Analyze membrane pressure, recovery, rejection, and fouling risk.",
    )

    with st.form("membrane_form"):
        col1, col2 = st.columns(2)

        with col1:
            skid_name = st.text_input("Skid Name", "RO-01")
            membrane_type = st.selectbox("Membrane Type", ["RO", "UF", "NF"])
            feed_pressure_bar = st.number_input("Feed Pressure (bar)", value=12.0)
            permeate_pressure_bar = st.number_input("Permeate Pressure (bar)", value=1.2)
            feed_flow_m3_h = st.number_input("Feed Flow (m3/h)", value=40.0)

        with col2:
            permeate_flow_m3_h = st.number_input("Permeate Flow (m3/h)", value=28.0)
            reject_flow_m3_h = st.number_input("Reject Flow (m3/h)", value=12.0)
            feed_tds_mg_l = st.number_input("Feed TDS (mg/L)", value=800.0)
            permeate_tds_mg_l = st.number_input("Permeate TDS (mg/L)", value=28.0)

        submitted = st.form_submit_button("Analyze Membrane")

    if submitted:
        result = analyze_membrane_input(
            {
                "skid_name": skid_name,
                "membrane_type": membrane_type,
                "feed_pressure_bar": feed_pressure_bar,
                "permeate_pressure_bar": permeate_pressure_bar,
                "feed_flow_m3_h": feed_flow_m3_h,
                "permeate_flow_m3_h": permeate_flow_m3_h,
                "reject_flow_m3_h": reject_flow_m3_h,
                "feed_tds_mg_l": feed_tds_mg_l,
                "permeate_tds_mg_l": permeate_tds_mg_l,
            }
        )
        insert_membrane(result)
        st.success("Membrane analysis completed and saved.")

        render_kpi_cards(
            [
                {"label": "DP (bar)", "value": result["differential_pressure"], "css_class": "status-critical" if result["differential_pressure"] > 2 else "status-normal"},
                {"label": "Recovery %", "value": result["recovery_pct"], "css_class": "status-warning" if result["recovery_pct"] < 60 else "status-normal"},
                {"label": "Rejection %", "value": result["rejection_pct"], "css_class": "status-warning" if result["rejection_pct"] < 90 else "status-normal"},
                {"label": "Fouling Index", "value": result["fouling_index"], "css_class": "status-warning" if result["fouling_index"] >= 50 else "status-normal"},
            ]
        )

        c1, c2 = st.columns(2)
        with c1:
            st.plotly_chart(build_gauge_chart(result["recovery_pct"], "Recovery %"), use_container_width=True)
        with c2:
            st.markdown("### Status")
            render_status_badge(result["status"])
            st.write(f"**Skid:** {result['skid_name']}")
            st.write(f"**Type:** {result['membrane_type']}")

        issues = []
        if result["differential_pressure"] > 2:
            issues.append("Differential pressure is elevated, fouling suspected.")
        if result["recovery_pct"] < 60:
            issues.append("Recovery is below preferred target.")
        if result["rejection_pct"] < 90:
            issues.append("Rejection is below preferred target.")

        lcol, rcol = st.columns(2)
        with lcol:
            st.plotly_chart(
                build_bar_chart(
                    ["Feed P", "Perm P", "DP"],
                    [result["feed_pressure_bar"], result["permeate_pressure_bar"], result["differential_pressure"]],
                    "Pressure Overview",
                ),
                use_container_width=True,
            )
        with rcol:
            st.plotly_chart(
                build_pie_chart(
                    ["Permeate Flow", "Reject Flow"],
                    [result["permeate_flow_m3_h"], result["reject_flow_m3_h"]],
                    "Flow Split",
                ),
                use_container_width=True,
            )

        render_issue_list("Detected Issues", issues)
        render_recommendation_panel(
            "Recommendations",
            [
                "Review pretreatment performance if differential pressure rises.",
                "Check CIP schedule if fouling trend continues.",
                "Inspect rejection decline for membrane integrity risk.",
            ],
        )

    st.markdown("---")
    recent = get_recent_membrane(limit=5)
    if recent:
        st.dataframe(recent, use_container_width=True)
