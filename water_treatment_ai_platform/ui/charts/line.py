import plotly.graph_objects as go


def build_line_chart(x_values, y_values, title: str, y_label: str = ""):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=x_values,
            y=y_values,
            mode="lines+markers",
            name=title,
        )
    )
    fig.update_layout(
        title=title,
        yaxis_title=y_label,
        height=360,
        margin=dict(l=20, r=20, t=50, b=20),
    )
    return fig
