import pandas as pd
import streamlit as st

from ui.components.header import render_header
from core.digital_twin.plant_model import build_initial_state
from core.digital_twin.simulation_engine import simulate_step
from core.digital_twin.scenario_engine import run_scenario
from core.digital_twin.optimizer import optimize_energy
from ui.charts.line import build_line_chart
from ui.charts.bar import build_bar_chart


def render_digital_twin_page():
    render_header(
        "Digital Twin",
        "Physics-based plant simulation, scenario analysis, and energy optimization.",
    )

    st.markdown("### Initial State")
    col1, col2 = st.columns(2)

    with col1:
        flow = st.number_input("Flow (m3/h)", value=80.0, key="dt_flow")
        pressure = st.number_input("Pressure (bar)", value=10.0, key="dt_pressure")
        tds = st.number_input("TDS (mg/L)", value=500.0, key="dt_tds")

    with col2:
        eff = st.number_input("Efficiency (%)", value=75.0, key="dt_eff")
        energy = st.number_input("Energy (kW)", value=1000.0, key="dt_energy")
        steps = st.slider("Scenario Steps", min_value=3, max_value=20, value=10, key="dt_steps")

    state = build_initial_state(
        {
            "flow_m3_h": flow,
            "pressure_bar": pressure,
            "tds_mg_l": tds,
            "efficiency_pct": eff,
            "energy_kwh": energy,
        }
    )

    st.markdown("### Control Inputs")
    valve = st.slider("Valve Position", 0.5, 1.5, 1.0, key="dt_valve")
    pump_speed = st.slider("Pump Speed", 0.5, 1.5, 1.0, key="dt_pump_speed")

    c1, c2, c3 = st.columns(3)

    with c1:
        if st.button("Run One-Step Simulation", key="dt_run_one"):
            new_state = simulate_step(
                state,
                {"valve": valve, "pump_speed": pump_speed},
            )

            st.markdown("### New State")
            st.json(new_state.__dict__)

            st.plotly_chart(
                build_bar_chart(
                    ["Flow", "Pressure", "TDS", "Efficiency", "Energy"],
                    [
                        new_state.flow_m3_h,
                        new_state.pressure_bar,
                        new_state.tds_mg_l,
                        new_state.efficiency_pct,
                        new_state.energy_kwh,
                    ],
                    "One-Step Simulation Output",
                ),
                use_container_width=True,
            )

    with c2:
        if st.button("Run Scenario", key="dt_run_scenario"):
            history = run_scenario(
                state,
                steps=steps,
                control={"valve": valve, "pump_speed": pump_speed},
            )

            df = pd.DataFrame([s.__dict__ for s in history])
            st.dataframe(df, use_container_width=True)

            st.plotly_chart(
                build_line_chart(
                    list(range(1, len(df) + 1)),
                    df["flow_m3_h"].tolist(),
                    "Scenario Flow Trend",
                    "m3/h",
                ),
                use_container_width=True,
            )

            st.plotly_chart(
                build_line_chart(
                    list(range(1, len(df) + 1)),
                    df["energy_kwh"].tolist(),
                    "Scenario Energy Trend",
                    "kW",
                ),
                use_container_width=True,
            )

    with c3:
        if st.button("Optimize Energy", key="dt_optimize"):
            opt = optimize_energy(state)
            st.success(f"Optimized Energy: {opt.energy_kwh:.2f} kW")
            st.json(opt.__dict__)
