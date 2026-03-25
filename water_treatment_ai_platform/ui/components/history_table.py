import pandas as pd
import streamlit as st


def render_history_table(records: list[dict], title: str = "History") -> None:
    st.markdown(f"### {title}")
    if not records:
        st.info("No records found.")
        return

    df = pd.DataFrame(records)
    st.markdown('<div class="table-card">', unsafe_allow_html=True)
    st.dataframe(df, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)
