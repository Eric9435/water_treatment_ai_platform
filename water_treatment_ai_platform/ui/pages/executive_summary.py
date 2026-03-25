import streamlit as st

from ui.components.header import render_header
from core.services.reporting_service import build_full_executive_report
from reports.pdf import build_pdf_report
from storage.repositories.report_repo import insert_report


def render_executive_summary_page():
    render_header(
        "Executive Summary",
        "Full AI + engineering system-level summary for management and decision support.",
    )

    report = build_full_executive_report()

    st.markdown("### System Summary")
    st.write(report["summary"])

    st.markdown("### Executive Insights")
    for item in report["insights"]:
        st.write(f"- {item}")

    st.markdown("### Detailed Sections")
    for section, lines in report["sections"].items():
        st.markdown(f"#### {section}")
        for line in lines:
            st.write(f"- {line}")

    if st.button("Save Executive Summary Record", key="save_exec_summary_page"):
        insert_report("executive_summary_page", report["summary"])
        st.success("Executive summary saved.")

    if st.button("Generate Executive PDF", key="generate_exec_pdf"):
        pdf_bytes = build_pdf_report(
            "Water Treatment Executive Report",
            report["sections"],
        )
        st.download_button(
            label="Download Executive PDF",
            data=pdf_bytes,
            file_name="executive_report.pdf",
            mime="application/pdf",
            key="download_exec_pdf",
        )
