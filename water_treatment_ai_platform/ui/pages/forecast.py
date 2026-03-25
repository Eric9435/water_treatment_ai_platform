import pandas as pd
import streamlit as st

from ui.components.header import render_header
from ui.charts.trend import build_trend_chart

from core.forecast.water_demand import forecast_water_demand
from core.forecast.membrane_degradation import forecast_membrane_degradation
from core.forecast.chemical_usage import forecast_chemical_usage
from core.forecast.energy_usage import forecast_energy_usage

from storage.repositories.forecast_repo import insert_forecast


def render_forecast_page():
    render_header(
        "Forecast",
        "Forecast water demand, membrane decline, chemical usage, and energy trend.",
    )

    forecast_type = st.selectbox(
        "Forecast Type",
        ["Water Demand", "Membrane Recovery", "Chemical Usage", "Energy Usage"],
        key="forecast_type_select",
    )

    periods = st.slider("Forecast Periods (months)", min_value=3, max_value=12, value=6)

    results = []
    label = ""

    if forecast_type == "Water Demand":
        current_value = st.number_input("Current Demand (m3/day)", value=1000.0, key="wd_current")
        growth_pct = st.number_input("Growth (%)", value=4.0, key="wd_growth")
        if st.button("Run Forecast", key="run_forecast_wd"):
            results = forecast_water_demand(current_value, growth_pct, periods)
            label = "Water Demand"

    elif forecast_type == "Membrane Recovery":
        current_value = st.number_input("Current Recovery (%)", value=70.0, key="mr_current")
        decline_pct = st.number_input("Decline per period (%)", value=1.5, key="mr_decline")
        if st.button("Run Forecast", key="run_forecast_mr"):
            results = forecast_membrane_degradation(current_value, decline_pct, periods)
            label = "Membrane Recovery"

    elif forecast_type == "Chemical Usage":
        current_value = st.number_input("Current Chemical Usage", value=100.0, key="cu_current")
        growth_pct = st.number_input("Growth (%)", value=3.0, key="cu_growth")
        if st.button("Run Forecast", key="run_forecast_cu"):
            results = forecast_chemical_usage(current_value, growth_pct, periods)
            label = "Chemical Usage"

    else:
        current_value = st.number_input("Current Energy (kWh)", value=1200.0, key="eu_current")
        growth_pct = st.number_input("Growth (%)", value=2.0, key="eu_growth")
        if st.button("Run Forecast", key="run_forecast_eu"):
            results = forecast_energy_usage(current_value, growth_pct, periods)
            label = "Energy Usage"

    if results:
        df = pd.DataFrame(results)
        st.dataframe(df, use_container_width=True)

        st.plotly_chart(
            build_trend_chart(
                df["period_label"].tolist(),
                df["forecast_value"].tolist(),
                f"{label} Forecast",
                "",
            ),
            use_container_width=True,
        )

        if st.button("Save Forecast Records", key="save_forecast_records"):
            for _, row in df.iterrows():
                insert_forecast(
                    forecast_type=forecast_type,
                    asset_name=label,
                    period_label=row["period_label"],
                    forecast_value=float(row["forecast_value"]),
                    scenario_name="Base",
                )
            st.success("Forecast records saved.")
