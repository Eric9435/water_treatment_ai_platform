import streamlit as st

from ui.components.header import render_header


def render_tools_page():
    render_header(
        "Engineering Tools",
        "Quick engineering calculators for water treatment operations.",
    )

    tool = st.selectbox(
        "Select Tool",
        [
            "Pump Power Calculator",
            "Chemical Dose Calculator",
            "Energy Cost Calculator",
        ],
        key="tools_select",
    )

    if tool == "Pump Power Calculator":
        flow = st.number_input("Flow (m3/h)", value=80.0, key="tool_flow")
        head = st.number_input("Head (m)", value=30.0, key="tool_head")
        eff = st.number_input("Efficiency (%)", value=70.0, key="tool_eff")

        if st.button("Calculate Power", key="tool_calc_power"):
            power = (flow * head) / (367 * (eff / 100))
            st.success(f"Estimated Power: {power:.2f} kW")

    elif tool == "Chemical Dose Calculator":
        dose = st.number_input("Dose (mg/L)", value=5.0, key="tool_dose")
        flow = st.number_input("Flow (m3/h)", value=100.0, key="tool_chem_flow")

        if st.button("Calculate Chemical", key="tool_calc_chemical"):
            kg_per_hr = dose * flow / 1000
            st.success(f"Chemical Required: {kg_per_hr:.2f} kg/hr")

    else:
        energy = st.number_input("Energy (kWh)", value=1200.0, key="tool_energy")
        tariff = st.number_input("Tariff (MMK/kWh)", value=250.0, key="tool_tariff")

        if st.button("Calculate Cost", key="tool_calc_cost"):
            cost = energy * tariff
            st.success(f"Energy Cost: {cost:,.0f} MMK")
