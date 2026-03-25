import streamlit as st


def render_recommendation_panel(title: str, recommendation_text: str | list[str]) -> None:
    st.markdown(
        f"""
        <div class="ai-card fade-in">
            <div class="ai-title">{title}</div>
        """,
        unsafe_allow_html=True,
    )

    if isinstance(recommendation_text, str):
        items = [line.strip() for line in recommendation_text.split("\n") if line.strip()]
    else:
        items = [str(x).strip() for x in recommendation_text if str(x).strip()]

    if not items:
        items = ["No recommendation available."]

    for item in items:
        st.markdown(f'<div class="ai-item">• {item}</div>', unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)
