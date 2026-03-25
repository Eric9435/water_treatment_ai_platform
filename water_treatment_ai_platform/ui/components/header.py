from pathlib import Path
import streamlit as st


def load_custom_css() -> None:
    css_files = [
        Path("assets/styles/custom.css"),
        Path("assets/styles/animations.css"),
    ]
    for css_file in css_files:
        if css_file.exists():
            st.markdown(
                f"<style>{css_file.read_text(encoding='utf-8')}</style>",
                unsafe_allow_html=True,
            )


def render_header(title: str, subtitle: str) -> None:
    st.markdown(
        f"""
        <div class="hero-card fade-in">
            <div class="hero-title">{title}</div>
            <div class="hero-subtitle">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
