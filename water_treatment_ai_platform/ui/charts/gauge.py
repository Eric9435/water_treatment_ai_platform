import plotly.graph_objects as go


def build_gauge_chart(value: float, title: str = "Score", max_value: float = 100.0):
    if value >= 80:
        bar_color = "red"
    elif value >= 60:
        bar_color = "orange"
    elif value >= 30:
        bar_color = "gold"
    else:
        bar_color = "green"

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value,
            title={"text": title},
            gauge={
                "axis": {"range": [0, max_value]},
                "bar": {"color": bar_color},
                "steps": [
                    {"range": [0, 30], "color": "#1f7a1f"},
                    {"range": [30, 60], "color": "#d4a017"},
                    {"range": [60, 80], "color": "#d97706"},
                    {"range": [80, max_value], "color": "#b91c1c"},
                ],
            },
        )
    )
    fig.update_layout(height=300, margin=dict(l=20, r=20, t=40, b=20))
    return fig
