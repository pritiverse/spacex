"""
STAGE 1 — Data Collection: SpaceX REST API
Rubric: 1.5 (Data Collection - SpaceX API slide)

Pulls every past Falcon 9 launch from the public SpaceX v4 API, resolves the
foreign keys (rocket, launchpad, payload ids -> names), and saves a flat CSV.
"""
import requests
import pandas as pd
import numpy as np
import os

os.makedirs("data", exist_ok=True)

API = "https://api.spacexdata.com/v5"

def get_json(endpoint):
    r = requests.get(f"{API}/{endpoint}")
    r.raise_for_status()
    return r.json()

print("Fetching launches...")
launches = get_json("launches/past")

print("Fetching rockets, launchpads, payloads (for name lookups)...")
rockets = {r["id"]: r["name"] for r in get_json("rockets")}
launchpads = {l["id"]: l for l in get_json("launchpads")}
payloads = {p["id"]: p for p in get_json("payloads")}

rows = []
for launch in launches:
    # Only Falcon 9 launches (skip Falcon Heavy for a clean binary landing-outcome dataset)
    rocket_name = rockets.get(launch.get("rocket"), None)
    if rocket_name != "Falcon 9":
        continue

    lp = launchpads.get(launch.get("launchpad"), {})

    # first core / landing outcome
    cores = launch.get("cores", [])
    core = cores[0] if cores else {}

    # payload mass (first payload)
    payload_ids = launch.get("payloads", [])
    payload = payloads.get(payload_ids[0], {}) if payload_ids else {}

    rows.append({
        "flight_number": launch.get("flight_number"),
        "date_utc": launch.get("date_utc"),
        "mission_name": launch.get("name"),
        "rocket": rocket_name,
        "launchpad_name": lp.get("name"),
        "launchpad_region": lp.get("region"),
        "launchpad_lat": lp.get("latitude"),
        "launchpad_long": lp.get("longitude"),
        "payload_name": payload.get("name"),
        "payload_mass_kg": payload.get("mass_kg"),
        "orbit": payload.get("orbit"),
        "landing_success": core.get("landing_success"),
        "Serial": core.get("core"),
        "landing_type": core.get("landing_type"),
        "landpad_id": core.get("landpad"),
        "reused_core": core.get("reused"),
        "flights_on_core": core.get("flight"),
        "success": launch.get("success"),   # overall mission success
    })

df = pd.DataFrame(rows).sort_values("flight_number").reset_index(drop=True)
df.to_csv("data/spacex_api.csv", index=False)
print(f"Saved {len(df)} Falcon 9 launches to data/spacex_api.csv")
print(df.head())
