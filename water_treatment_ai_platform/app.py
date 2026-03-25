import streamlit as st

from config import APP_NAME
from storage.db import init_db
from ui.components.header import load_custom_css
from ui.components.sidebar import render_sidebar_info

from ui.pages.home import render_home_page
from ui.pages.dashboard import render_dashboard_page
from ui.pages.water_quality import render_water_quality_page
from ui.pages.membrane import render_membrane_page
from ui.pages.pumps import render_pumps_page
from ui.pages.energy import render_energy_page
from ui.pages.ai_analysis import render_ai_analysis_page
from ui.pages.forecast import render_forecast_page
from ui.pages.compare import render_compare_page
from ui.pages.upload import render_upload_page
from ui.pages.map import render_map_page
from ui.pages.tools import render_tools_page
from ui.pages.digital_twin import render_digital_twin_page
from ui.pages.executive_summary import render_executive_summary_page
from ui.pages.history import render_history_page
from ui.pages.reports import render_reports_page
from ui.pages.realtime import render_realtime_page


def main():
    st.set_page_config(
        page_title=APP_NAME,
        layout="wide",
        initial_sidebar_state="expanded",
    )

    init_db()
    load_custom_css()
    render_sidebar_info()

    st.sidebar.title("Navigation")
    page = st.sidebar.radio(
        "Go to",
        [
            "Home",
            "Dashboard",
            "Executive Summary",
            "Water Quality",
            "Membrane",
            "Pumps",
            "Energy",
            "AI Analysis",
            "Forecast",
            "Compare",
            "Upload",
            "Map",
            "Tools",
            "Digital Twin",
            "Realtime",
            "History",
            "Reports",
        ],
        key="main_navigation_radio",
    )

    if page == "Home":
        render_home_page()
    elif page == "Dashboard":
        render_dashboard_page()
    elif page == "Executive Summary":
        render_executive_summary_page()
    elif page == "Water Quality":
        render_water_quality_page()
    elif page == "Membrane":
        render_membrane_page()
    elif page == "Pumps":
        render_pumps_page()
    elif page == "Energy":
        render_energy_page()
    elif page == "AI Analysis":
        render_ai_analysis_page()
    elif page == "Forecast":
        render_forecast_page()
    elif page == "Compare":
        render_compare_page()
    elif page == "Upload":
        render_upload_page()
    elif page == "Map":
        render_map_page()
    elif page == "Tools":
        render_tools_page()
    elif page == "Digital Twin":
        render_digital_twin_page()
    elif page == "Realtime":
        render_realtime_page()
    elif page == "History":
        render_history_page()
    elif page == "Reports":
        render_reports_page()


if __name__ == "__main__":
    main()
