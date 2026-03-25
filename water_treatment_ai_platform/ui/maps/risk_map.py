import plotly.graph_objects as go


def build_risk_map():
    names = ["Yangon", "Mandalay", "Naypyidaw"]
    lons = [96.1951, 96.0891, 95.9560]
    lats = [16.8661, 21.9588, 19.7633]
    colors = ["red", "orange", "green"]
    labels = ["CRITICAL", "WARNING", "NORMAL"]

    fig = go.Figure()

    fig.add_trace(
        go.Scattergeo(
            lon=lons,
            lat=lats,
            text=[f"{n} - {lvl}" for n, lvl in zip(names, labels)],
            mode="markers+text",
            textposition="top center",
            marker=dict(size=[18, 16, 12], color=colors, line=dict(width=1, color="white")),
            name="Risk Zones",
        )
    )

    fig.update_geos(
        scope="asia",
        showcountries=True,
        countrycolor="gray",
        showland=True,
        landcolor="#0f172a",
        coastlinecolor="gray",
        projection_type="natural earth",
        lataxis_range=[9, 29],
        lonaxis_range=[92, 102],
    )

    fig.update_layout(
        title="Plant Risk Map",
        height=520,
        margin=dict(l=20, r=20, t=50, b=20),
    )
    return fig
