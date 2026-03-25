import streamlit as st


def render_status_badge(level: str) -> None:
    level = str(level).upper()

    if level in ["CRITICAL", "HIGH", "POOR"]:
        css_class = "badge badge-red"
    elif level in ["WARNING", "MEDIUM", "AVERAGE"]:
        css_class = "badge badge-yellow"
    else:
        css_class = "badge badge-green"

    st.markdown(f'<span class="{css_class}">{level}</span>', unsafe_allow_html=True)


def render_issue_list(title: str, lines: list[str] | str) -> None:
    st.markdown(f"### {title}")

    if isinstance(lines, str):
        items = [x.strip() for x in lines.split("\n") if x.strip()]
    else:
        items = [str(x).strip() for x in lines if str(x).strip()]

    if not items:
        st.success("No major issues detected.")
        return

    for item in items:
        st.write(f"- {item}")
