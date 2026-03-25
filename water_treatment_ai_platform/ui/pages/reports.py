import pandas as pd
import streamlit as st

from ui.components.header import render_header
from core.services.history_service import get_latest_snapshot, get_module_history
from core.services.summary_service import generate_auto_summary_paragraph, generate_executive_insight
from core.services.export_service import records_to_csv_bytes
from storage.repositories.report_repo import insert_report
from reports.builder import build_report_sections
from reports.pdf import build_pdf_report


def render_reports_page():
    render_header(
        "Reports",
        "Export CSV and generate executive PDF reports.",
    )

    module = st.selectbox(
        "Select Report Module",
        ["water_quality", "membrane", "pump", "energy"],
        key="report_module_select",
    )

    records = get_module_history(module, limit=100)

    if records:
        df = pd.DataFrame(records)
        st.dataframe(df, use_container_width=True)

        csv_bytes = records_to_csv_bytes(records)
        st.download_button(
            label="Download CSV",
            data=csv_bytes,
            file_name=f"{module}_report.csv",
            mime="text/csv",
            key="download_csv_report",
        )
    else:
        st.info("No records available for this module.")

    st.markdown("---")
    st.markdown("### Executive Report Preview")

    snapshot = get_latest_snapshot()
    summary = generate_auto_summary_paragraph(snapshot)
    st.write(summary)

    insights = generate_executive_insight(snapshot)
    for item in insights:
        st.write(f"- {item}")

    if st.button("Save Executive Report Record", key="save_exec_report"):
        insert_report("executive_summary", summary)
        st.success("Executive summary saved into report history.")

    if st.button("Generate PDF Report", key="generate_pdf_report"):
        sections = build_report_sections(snapshot)
        pdf_bytes = build_pdf_report("Water Treatment Executive Report", sections)

        st.download_button(
            label="Download PDF",
            data=pdf_bytes,
            file_name="water_treatment_executive_report.pdf",
            mime="application/pdf",
            key="download_pdf_report",
        )
