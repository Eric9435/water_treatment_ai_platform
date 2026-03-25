import streamlit as st

from ui.components.header import render_header
from ui.charts.compare import build_compare_chart
from core.services.compare_service import compare_numeric_records
from core.services.history_service import get_module_history


def render_compare_page():
    render_header(
        "Compare",
        "Compare historical records side by side for trend and performance review.",
    )

    module = st.selectbox(
        "Select Module",
        ["water_quality", "membrane", "pump", "energy"],
        key="compare_module_select",
    )
    records = get_module_history(module, limit=20)

    if len(records) < 2:
        st.info("At least two records are required for comparison.")
        return

    options = [f"{r['id']} | {r.get('created_at', '')}" for r in records]

    a_idx = st.selectbox("Record A", range(len(options)), format_func=lambda i: options[i], key="compare_a")
    b_idx = st.selectbox("Record B", range(len(options)), index=1, format_func=lambda i: options[i], key="compare_b")

    record_a = records[a_idx]
    record_b = records[b_idx]

    if module == "water_quality":
        keys = ["quality_index", "ph", "turbidity_ntu", "tds_mg_l", "chlorine_mg_l"]
    elif module == "membrane":
        keys = ["differential_pressure", "recovery_pct", "rejection_pct", "fouling_index"]
    elif module == "pump":
        keys = ["efficiency_pct", "flow_m3_h", "head_m", "runtime_hr"]
    else:
        keys = ["total_energy_kwh", "specific_energy_kwh_m3", "total_cost_mmk"]

    rows = compare_numeric_records(record_a, record_b, keys)

    st.dataframe(rows, use_container_width=True)

    st.plotly_chart(
        build_compare_chart(
            [r["metric"] for r in rows],
            [r["record_a"] for r in rows],
            [r["record_b"] for r in rows],
            "Record A",
            "Record B",
            f"{module.title()} Comparison",
        ),
        use_container_width=True,
    )
