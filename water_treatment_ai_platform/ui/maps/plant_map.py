import plotly.graph_objects as go


def build_plant_map():
    fig = go.Figure()

    fig.add_trace(
        go.Scattergeo(
            lon=[96.1951, 96.0891, 95.9560],
            lat=[16.8661, 21.9588, 19.7633],
            text=["Yangon WTP", "Mandalay WTP", "Naypyidaw WTP"],
            mode="markers+text",
            textposition="top center",
            marker=dict(size=12, color="cyan"),
            name="Treatment Plants",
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
        title="Water Treatment Plant Map",
        height=520,
        margin=dict(l=20, r=20, t=50, b=20),
    )
    return fig
