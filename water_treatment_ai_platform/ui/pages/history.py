import streamlit as st

from ui.components.header import render_header
from ui.components.history_table import render_history_table
from core.services.history_service import get_module_history


def render_history_page():
    render_header(
        "History",
        "Review saved records across water quality, membrane, pump, energy, forecast, and reports.",
    )

    module = st.selectbox(
        "Select Module",
        ["water_quality", "membrane", "pump", "energy", "forecast", "report"],
    )
    limit = st.slider("Records to show", min_value=5, max_value=100, value=20, step=5)

    records = get_module_history(module, limit=limit)
    render_history_table(records, title=f"{module.replace('_', ' ').title()} History")
