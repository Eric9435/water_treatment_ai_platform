from pathlib import Path
import json
import pandas as pd
import streamlit as st
from streamlit_autorefresh import st_autorefresh

from ui.components.header import render_header

LIVE_FILE = Path("data/uploads/realtime_live.csv")


def _status_badge(value: str) -> str:
    value = str(value).upper()
    if value == "CRITICAL":
        return "badge badge-red"
    if value == "WARNING":
        return "badge badge-yellow"
    return "badge badge-green"


def _flow_status(flow: float) -> str:
    if flow < 10:
        return "CRITICAL"
    if flow < 20:
        return "WARNING"
    return "NORMAL"


def _pressure_status(pressure: float) -> str:
    if pressure > 12:
        return "CRITICAL"
    if pressure > 10:
        return "WARNING"
    return "NORMAL"

def _tds_status(tds: float) -> str:
    if tds > 800:
        return "CRITICAL"
    if tds > 600:
        return "WARNING"
    return "NORMAL"


def _energy_status(energy: float) -> str:
    if energy > 1500:
        return "CRITICAL"
    if energy > 1200:
        return "WARNING"
    return "NORMAL"


def _build_alarm_list(flow: float, pressure: float, tds: float, energy: float) -> list[str]:
    alarms = []

    if flow < 10:
        alarms.append("CRITICAL: Low flow")
    elif flow < 20:
        alarms.append("WARNING: Flow below preferred range")

    if pressure > 12:
        alarms.append("CRITICAL: High pressure")
    elif pressure > 10:
        alarms.append("WARNING: Pressure elevated")

    if tds > 800:
        alarms.append("CRITICAL: High TDS")
    elif tds > 600:
        alarms.append("WARNING: TDS elevated")

    if energy > 1500:
        alarms.append("CRITICAL: High energy consumption")
    elif energy > 1200:
        alarms.append("WARNING: Energy above preferred range")

    return alarms


def _render_kpi_card(title: str, value: float, unit: str, status: str) -> None:
    glow = "kpi-glow-green"
    text_class = "status-normal"

    if status == "CRITICAL":
        glow = "kpi-glow-red alarm-critical"
        text_class = "status-critical"
    elif status == "WARNING":
        glow = "kpi-glow-yellow alarm-warning"
        text_class = "status-warning"

    st.markdown(
        f"""
        <div class="kpi-card scada-card-hover {glow}">
            <div class="kpi-label">{title}</div>
            <div class="kpi-value {text_class}">{value:.2f}</div>
            <div class="kpi-label">{unit}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _render_status_panel(flow: float, pressure: float, tds: float, energy: float) -> None:
    status_items = [
        ("Flow Status", _flow_status(flow)),
        ("Pressure Status", _pressure_status(pressure)),
        ("TDS Status", _tds_status(tds)),
        ("Energy Status", _energy_status(energy)),
    ]

    st.markdown(
        """
        <div class="section-card">
            <div style="font-size:1rem; font-weight:700; margin-bottom:12px;">Process Status</div>
        """,
        unsafe_allow_html=True,
    )

    for name, value in status_items:
        st.markdown(
            f"""
            <div style="display:flex; justify-content:space-between; align-items:center; padding:10px 0; border-bottom:1px solid rgba(255,255,255,0.06);">
                <span style="color:#bfcde0;">{name}</span>
                <span class="{_status_badge(value)}">{value}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("</div>", unsafe_allow_html=True)


def _render_snapshot_panel(flow: float, pressure: float, tds: float, energy: float) -> None:
    left, right = st.columns(2)

    with left:
        st.markdown(
            """
            <div class="section-card">
                <div style="font-size:1rem; font-weight:700; margin-bottom:10px;">Process Values</div>
            """,
            unsafe_allow_html=True,
        )
        for k, v in {
            "Flow": f"{flow:.2f} m³/h",
            "Pressure": f"{pressure:.2f} bar",
        }.items():
            st.markdown(
                f"""
                <div style="display:flex; justify-content:space-between; padding:10px 0; border-bottom:1px solid rgba(255,255,255,0.06);">
                    <span style="color:#bfcde0;">{k}</span>
                    <span style="font-weight:700; color:#ffffff;">{v}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown(
            """
            <div class="section-card">
                <div style="font-size:1rem; font-weight:700; margin-bottom:10px;">Quality / Energy</div>
            """,
            unsafe_allow_html=True,
        )
        for k, v in {
            "TDS": f"{tds:.2f} mg/L",
            "Energy": f"{energy:.2f} kW",
        }.items():
            st.markdown(
                f"""
                <div style="display:flex; justify-content:space-between; padding:10px 0; border-bottom:1px solid rgba(255,255,255,0.06);">
                    <span style="color:#bfcde0;">{k}</span>
                    <span style="font-weight:700; color:#ffffff;">{v}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)


def render_realtime_page():
    render_header(
        "Realtime Monitoring",
        "Advanced SCADA-style live monitoring from CSV / OPC UA / Modbus sources.",
    )

    # Auto refresh every 2 seconds
    st_autorefresh(interval=2000, key="realtime_auto_refresh")

    if not LIVE_FILE.exists():
        st.warning("No realtime data yet. Start replay first.")
        return

    df = pd.read_csv(LIVE_FILE)

    if df.empty:
        st.warning("Realtime file is empty.")
        return

    latest = df.iloc[-1].to_dict()

    flow = float(latest.get("flow", 0))
    pressure = float(latest.get("pressure", 0))
    tds = float(latest.get("tds", 0))
    energy = float(latest.get("energy", 0))

    alarms = _build_alarm_list(flow, pressure, tds, energy)

    st.markdown("### Live KPI Overview")
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        _render_kpi_card("Flow", flow, "m³/h", _flow_status(flow))
    with c2:
        _render_kpi_card("Pressure", pressure, "bar", _pressure_status(pressure))
    with c3:
        _render_kpi_card("TDS", tds, "mg/L", _tds_status(tds))
    with c4:
        _render_kpi_card("Energy", energy, "kW", _energy_status(energy))

    st.markdown("### Alarm Banner")
    if alarms:
        for alarm in alarms:
            if "CRITICAL" in alarm:
                st.error(alarm)
            else:
                st.warning(alarm)
    else:
        st.success("System Normal")

    st.markdown("### Live Process Snapshot")
    _render_snapshot_panel(flow, pressure, tds, energy)

    st.markdown("### Operator Status Panel")
    _render_status_panel(flow, pressure, tds, energy)

    st.markdown("### SCADA Trends")
    t1, t2 = st.columns(2)
    t3, t4 = st.columns(2)

    with t1:
        st.markdown("#### Flow Trend")
        st.line_chart(df[["flow"]])

    with t2:
        st.markdown("#### Pressure Trend")
        st.line_chart(df[["pressure"]])

    with t3:
        st.markdown("#### TDS Trend")
        st.line_chart(df[["tds"]])

    with t4:
        st.markdown("#### Energy Trend")
        st.line_chart(df[["energy"]])

    st.markdown("### Operator Guidance")
    g1, g2, g3 = st.columns(3)

    with g1:
        st.markdown(
            """
            <div class="section-card">
                <b>Flow Guidance</b><br><br>
                Normal: ≥ 20 m³/h<br>
                Warning: 10–19.99 m³/h<br>
                Critical: &lt; 10 m³/h
            </div>
            """,
            unsafe_allow_html=True,
        )

    with g2:
        st.markdown(
            """
            <div class="section-card">
                <b>Pressure Guidance</b><br><br>
                Normal: ≤ 10 bar<br>
                Warning: 10–12 bar<br>
                Critical: &gt; 12 bar
            </div>
            """,
            unsafe_allow_html=True,
        )

    with g3:
        st.markdown(
            """
            <div class="section-card">
                <b>TDS Guidance</b><br><br>
                Normal: ≤ 600 mg/L<br>
                Warning: 600–800 mg/L<br>
                Critical: &gt; 800 mg/L
            </div>
            """,
            unsafe_allow_html=True,
        )

    with st.expander("View Raw Data"):
        st.code(json.dumps(latest, indent=2), language="json")

