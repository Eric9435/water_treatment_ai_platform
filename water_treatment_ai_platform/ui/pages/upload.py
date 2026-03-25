import streamlit as st

from ui.components.header import render_header
from core.services.upload_service import (
    import_water_quality_csv,
    import_membrane_csv,
    import_pump_csv,
    import_energy_csv,
)


def render_upload_page():
    render_header(
        "CSV Upload",
        "Bulk import water quality, membrane, pump, and energy data from CSV files.",
    )

    module = st.selectbox(
        "Select Upload Module",
        ["Water Quality", "Membrane", "Pump", "Energy"],
        key="upload_module_select",
    )

    uploaded_file = st.file_uploader("Choose CSV file", type=["csv"], key="csv_uploader")

    if uploaded_file is not None and st.button("Import CSV", key="import_csv_button"):
        try:
            if module == "Water Quality":
                count = import_water_quality_csv(uploaded_file)
            elif module == "Membrane":
                count = import_membrane_csv(uploaded_file)
            elif module == "Pump":
                count = import_pump_csv(uploaded_file)
            else:
                count = import_energy_csv(uploaded_file)

            st.success(f"Imported {count} records into {module}.")
        except Exception as e:
            st.error(f"Import failed: {e}")

    st.markdown("### Expected Columns")
    if module == "Water Quality":
        st.code("sample_name,source_type,ph,turbidity_ntu,tds_mg_l,conductivity_us_cm,chlorine_mg_l,hardness_mg_l")
    elif module == "Membrane":
        st.code("skid_name,membrane_type,feed_pressure_bar,permeate_pressure_bar,feed_flow_m3_h,permeate_flow_m3_h,reject_flow_m3_h,feed_tds_mg_l,permeate_tds_mg_l")
    elif module == "Pump":
        st.code("pump_name,line_name,flow_m3_h,head_m,power_kw,current_a,runtime_hr,suction_pressure_bar")
    else:
        st.code("area_name,power_kw,hours,treated_water_m3,chemical_cost_mmk,energy_cost_mmk")
