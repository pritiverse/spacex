"""
STAGE 6 (revised) — Interactive Visual Analytics: Folium Map
Rubric: 1.10 (Interactive Visual Analytics slide), 1.13 (Folium map results)

No longer depends on the SpaceX API. Falcon 9 only ever launched from 4 known,
fixed pads, so their coordinates are hardcoded below (standard public values,
same ones used throughout the IBM Data Science Capstone materials).
"""
import pandas as pd
import folium
from folium.plugins import MarkerCluster
from math import radians, sin, cos, sqrt, atan2

# Fixed, public launch site coordinates
LAUNCH_SITE_COORDS = {
    "CCAFS LC-40":  (28.562302, -80.577356),
    "CCAFS SLC-40": (28.563197, -80.576820),   # renamed CCSFS in 2020, same pad
    "KSC LC-39A":   (28.573255, -80.646895),
    "VAFB SLC-4E":  (34.632834, -120.610746),
}

df = pd.read_csv("data/spacex_clean.csv")

# Map each row's launch_site text to a coordinate (fuzzy-match on substring,
# since Wikipedia's site names sometimes include extra text)
def match_coords(site_name):
    if pd.isna(site_name):
        return (None, None)
    for key, coord in LAUNCH_SITE_COORDS.items():
        if key.split()[0] in str(site_name) or key in str(site_name):
            return coord
    # fallback: try matching just the site code fragment
    for key, coord in LAUNCH_SITE_COORDS.items():
        if any(part in str(site_name) for part in key.replace("-", " ").split()):
            return coord
    return (None, None)

df[["lat", "lon"]] = df["LaunchSite"].apply(lambda s: pd.Series(match_coords(s)))

unmatched = df[df["lat"].isna()]["LaunchSite"].unique()
if len(unmatched):
    print("WARNING — these launch_site values didn't match a known pad, add them to LAUNCH_SITE_COORDS:")
    print(unmatched)

df = df.dropna(subset=["lat", "lon"])

site_summary = df.groupby(["LaunchSite", "lat", "lon"]).agg(
    launches=("Class", "count"),
    success_rate=("Class", "mean")
).reset_index()

m = folium.Map(location=[28.5, -80.6], zoom_start=4)

for _, row in site_summary.iterrows():
    color = "green" if row["success_rate"] >= 0.7 else ("orange" if row["success_rate"] >= 0.4 else "red")
    folium.Marker(
        location=[row["lat"], row["lon"]],
        popup=f"{row['LaunchSite']}<br>Launches: {row['launches']}<br>Success rate: {row['success_rate']:.0%}",
        icon=folium.Icon(color=color, icon="rocket", prefix="fa"),
    ).add_to(m)
    folium.Circle(
        location=[row["lat"], row["lon"]], radius=1000,
        color=color, fill=True, fill_opacity=0.15,
    ).add_to(m)

cluster = MarkerCluster(name="Individual launches").add_to(m)
for _, row in df.iterrows():
    color = "green" if row["Class"] == 1 else "red"
    folium.CircleMarker(
        location=[row["lat"], row["lon"]], radius=5,
        color=color, fill=True, fill_opacity=0.7,
        popup=f"{row.get('payload_name', 'Payload')} — {row['LandingOutcome']}",
    ).add_to(cluster)

# Proximity analysis: distance from KSC LC-39A to the Atlantic coastline
def haversine_km(lat1, lon1, lat2, lon2):
    R = 6371
    dlat, dlon = radians(lat2 - lat1), radians(lon2 - lon1)
    a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
    return R * 2 * atan2(sqrt(a), sqrt(1 - a))

site_lat, site_lon = LAUNCH_SITE_COORDS["KSC LC-39A"]
COAST_COORD = (28.57, -80.57)  # nearby Atlantic coastline point
dist = haversine_km(site_lat, site_lon, *COAST_COORD)
folium.PolyLine(
    locations=[[site_lat, site_lon], list(COAST_COORD)],
    color="blue", weight=2, dash_array="5",
    tooltip=f"KSC LC-39A to coastline: {dist:.1f} km",
).add_to(m)

folium.LayerControl().add_to(m)
m.save("spacex_map.html")
print("Saved spacex_map.html — open it, then screenshot the map for slide 1.13.")
