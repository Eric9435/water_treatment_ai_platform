import plotly.graph_objects as go


def build_bar_chart(labels, values, title: str):
    fig = go.Figure()
    fig.add_bar(x=labels, y=values)
    fig.update_layout(
        title=title,
        height=360,
        margin=dict(l=20, r=20, t=50, b=20),
    )
    return fig
