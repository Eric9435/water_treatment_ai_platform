import streamlit as st

from core.services.analysis_service import analyze_energy_input
from storage.repositories.energy_repo import insert_energy, get_recent_energy
from ui.components.header import render_header
from ui.components.kpi_cards import render_kpi_cards
from ui.components.alerts import render_status_badge
from ui.components.recommendation_panel import render_recommendation_panel
from ui.charts.gauge import build_gauge_chart
from ui.charts.bar import build_bar_chart


def render_energy_page():
    render_header(
        "Energy Analysis",
        "Analyze system energy performance, specific energy, and operating cost.",
    )

    with st.form("energy_form"):
        area_name = st.text_input("Area Name", "Main Plant")
        power_kw = st.number_input("Power (kW)", value=120.0)
        hours = st.number_input("Hours", value=12.0)
        treated_water_m3 = st.number_input("Treated Water (m3)", value=1000.0)
        chemical_cost_mmk = st.number_input("Chemical Cost (MMK)", value=120000.0)
        energy_cost_mmk = st.number_input("Energy Cost (MMK)", value=350000.0)

        submitted = st.form_submit_button("Analyze Energy")

    if submitted:
        result = analyze_energy_input(
            {
                "area_name": area_name,
                "power_kw": power_kw,
                "hours": hours,
                "treated_water_m3": treated_water_m3,
                "chemical_cost_mmk": chemical_cost_mmk,
                "energy_cost_mmk": energy_cost_mmk,
            }
        )
        insert_energy(result)
        st.success("Energy analysis completed and saved.")

        render_kpi_cards(
            [
                {"label": "Total Energy", "value": result["total_energy_kwh"], "css_class": "status-normal"},
                {"label": "Specific Energy", "value": result["specific_energy_kwh_m3"], "css_class": "status-warning" if result["specific_energy_kwh_m3"] > 1.2 else "status-normal"},
                {"label": "Total Cost", "value": result["total_cost_mmk"], "css_class": "status-normal"},
            ]
        )

        c1, c2 = st.columns(2)
        with c1:
            st.plotly_chart(build_gauge_chart(result["specific_energy_kwh_m3"], "Specific Energy", max_value=3.0), use_container_width=True)
        with c2:
            st.markdown("### Status")
            render_status_badge(result["status"])
            st.write(f"**Area:** {result['area_name']}")

        st.plotly_chart(
            build_bar_chart(
                ["Energy Cost", "Chemical Cost", "Total Cost"],
                [result["energy_cost_mmk"], result["chemical_cost_mmk"], result["total_cost_mmk"]],
                "Cost Overview",
            ),
            use_container_width=True,
        )

        render_recommendation_panel(
            "Recommendations",
            [
                "Track specific energy against plant target KPI.",
                "Review pump efficiency if specific energy rises.",
                "Compare cost per m3 over time for optimization.",
            ],
        )

    st.markdown("---")
    recent = get_recent_energy(limit=5)
    if recent:
        st.dataframe(recent, use_container_width=True)
