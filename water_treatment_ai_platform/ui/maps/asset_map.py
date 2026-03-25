import plotly.graph_objects as go


def build_asset_map():
    fig = go.Figure()

    fig.add_trace(
        go.Scattergeo(
            lon=[96.1951, 96.2100, 96.2250],
            lat=[16.8661, 16.8700, 16.8750],
            text=["RO Skid", "Feed Pump Station", "Clear Water Tank"],
            mode="markers+text",
            textposition="top center",
            marker=dict(size=10, color="gold"),
            name="Plant Assets",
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
        lataxis_range=[15, 18],
        lonaxis_range=[95, 97],
    )

    fig.update_layout(
        title="Plant Asset Map",
        height=520,
        margin=dict(l=20, r=20, t=50, b=20),
    )
    return fig
