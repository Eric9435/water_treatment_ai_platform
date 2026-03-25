import streamlit as st


def render_sidebar_info() -> None:
    st.sidebar.markdown("## Water Treatment AI")
    st.sidebar.caption(
        "Offline AI-based monitoring, diagnostics, reporting, and digital-twin-ready platform."
    )

    st.sidebar.markdown("### Core Modules")
    st.sidebar.write("- Water Quality")
    st.sidebar.write("- Membrane")
    st.sidebar.write("- Pumps")
    st.sidebar.write("- Energy")
    st.sidebar.write("- AI Analysis")

    st.sidebar.markdown("### System Modules")
    st.sidebar.write("- Dashboard")
    st.sidebar.write("- History")
    st.sidebar.write("- Reports")
