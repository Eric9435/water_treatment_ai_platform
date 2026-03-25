import streamlit as st

from ui.components.header import render_header
from ui.maps.plant_map import build_plant_map
from ui.maps.risk_map import build_risk_map
from ui.maps.asset_map import build_asset_map


def render_map_page():
    render_header(
        "Maps",
        "Geospatial plant, risk, and asset visualization for water treatment operations.",
    )

    tab1, tab2, tab3 = st.tabs(["Plant Map", "Risk Map", "Asset Map"])

    with tab1:
        st.plotly_chart(build_plant_map(), use_container_width=True)

    with tab2:
        st.plotly_chart(build_risk_map(), use_container_width=True)

    with tab3:
        st.plotly_chart(build_asset_map(), use_container_width=True)
