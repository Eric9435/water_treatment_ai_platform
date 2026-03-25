import streamlit as st


def render_kpi_cards(cards: list[dict]) -> None:
    if not cards:
        return

    cols = st.columns(len(cards))
    for col, card in zip(cols, cards):
        col.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-value {card.get('css_class', 'status-normal')}">
                    {card.get('value', '')}
                </div>
                <div class="kpi-label">{card.get('label', '')}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
