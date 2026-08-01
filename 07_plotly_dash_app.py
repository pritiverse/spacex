"""
STAGE 7 — Interactive Visual Analytics: Plotly Dash App
Rubric: 1.10 (Interactive Visual Analytics slide), 1.14 (Plotly Dash results)

A Dash app with a launch-site dropdown, a success-rate pie chart, a payload
mass slider, and a payload-vs-outcome scatter plot. Run this as a normal
Python script (`python 07_plotly_dash_app.py`) — in Colab, use JupyterDash
instead (see the commented alternative below).
"""
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

df = pd.read_csv("data/spacex_clean.csv")
sites = ["All Sites"] + sorted(df["LaunchSite"].dropna().unique().tolist())

app = Dash(__name__)

app.layout = html.Div([
    html.H1("SpaceX Falcon 9 Launch Records Dashboard", style={"textAlign": "center"}),

    dcc.Dropdown(
        id="site-dropdown",
        options=[{"label": s, "value": s} for s in sites],
        value="All Sites",
        placeholder="Select a Launch Site",
    ),
    dcc.Graph(id="success-pie-chart"),

    html.P("Payload range (kg):"),
    dcc.RangeSlider(
        id="payload-slider",
        min=0, max=int(df["PayloadMass"].max()) + 500, step=500,
        value=[0, int(df["PayloadMass"].max()) + 500],
        marks={0: "0", int(df["PayloadMass"].max()): str(int(df["PayloadMass"].max()))},
    ),
    dcc.Graph(id="payload-scatter-chart"),
])


@app.callback(Output("success-pie-chart", "figure"), Input("site-dropdown", "value"))
def update_pie(site):
    data = df if site == "All Sites" else df[df["LaunchSite"] == site]
    if site == "All Sites":
        fig = px.pie(data, names="LaunchSite", values="Class",
                     title="Total Successful Landings by Site")
    else:
        counts = data["LandingOutcome"].value_counts().reset_index()
        counts.columns = ["outcome", "count"]
        fig = px.pie(counts, names="outcome", values="count",
                     title=f"Landing Outcomes for {site}")
    return fig


@app.callback(
    Output("payload-scatter-chart", "figure"),
    [Input("site-dropdown", "value"), Input("payload-slider", "value")],
)
def update_scatter(site, payload_range):
    data = df if site == "All Sites" else df[df["LaunchSite"] == site]
    data = data[(data["PayloadMass"] >= payload_range[0]) & (data["PayloadMass"] <= payload_range[1])]
    fig = px.scatter(
        data, x="PayloadMass", y="Class", color="Orbit",
        title="Payload Mass vs Landing Outcome",
        labels={"Class": "Landing Outcome (1=Success, 0=Failure)"},
    )
    return fig


if __name__ == "__main__":
    app.run(debug=True)

# --- Colab alternative ---
# from jupyter_dash import JupyterDash
# app = JupyterDash(__name__)
# ... same layout/callbacks ...
# app.run_server(mode="inline")
