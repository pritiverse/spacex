# TODO — Debug & Run SpaceX Pipeline

## Steps
- [x] Inspect all stage scripts and reproduce the pipeline
- [x] Identify bugs:
  - `spacex_features.csv` missing one-hot dummy columns (bool excluded by `np.number`)
  - `06_folium_map.py` popup references non-existent `payload_name`
  - `07_plotly_dash_app.py` labels dict uses wrong key (`class` instead of `Class`)
- [x] Fix `03_data_wrangling.py` — include bool dummies, cast bool -> int
- [x] Fix `06_folium_map.py` — popup uses `FlightNumber`
- [x] Fix `07_plotly_dash_app.py` — correct labels key
- [x] Re-run `03` -> `08` and verify outputs
- [x] Verify final feature count and updated model metrics

