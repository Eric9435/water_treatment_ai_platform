import streamlit as st


def render_risk_summary_boxes(items: list[tuple[str, str]]) -> None:
    html = '<div class="risk-summary-grid">'
    for title, value in items:
        html += f"""
        <div class="risk-box">
            <div class="risk-box-title">{title}</div>
            <div class="risk-box-value">{value}</div>
        </div>
        """
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)
