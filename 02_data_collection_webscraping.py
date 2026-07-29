"""
STAGE 2 — Data Collection: Web Scraping (Wikipedia)
Rubric: 1.6 (Data Collection - Web Scraping slide)

Scrapes the "List of Falcon 9 and Falcon Heavy launches" Wikipedia page for
launch site, payload, orbit, and outcome columns. Wikipedia's table layout
does drift over time, so this parses defensively and prints how many rows
it found — if that number looks low, inspect the printed column names and
adjust COLUMN accordingly.
"""
import requests
from bs4 import BeautifulSoup
import pandas as pd
import os
import re

os.makedirs("data", exist_ok=True)

URL = "https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches"

headers = {"User-Agent": "Mozilla/5.0 (capstone project data collection)"}
resp = requests.get(URL, headers=headers)
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")

tables = soup.find_all("table", class_="wikitable")
print(f"Found {len(tables)} wikitables on the page")

def clean_text(cell):
    text = cell.get_text(separator=" ", strip=True)
    text = re.sub(r"\[\w+\]", "", text)   # strip citation refs like [1]
    return text.strip()

all_rows = []
for table in tables:
    rows = table.find_all("tr")
    if not rows:
        continue
    header_cells = rows[0].find_all(["th", "td"])
    headers_list = [clean_text(h) for h in header_cells]
    # Only keep tables that look like launch tables
    if not any("Date" in h or "Payload" in h for h in headers_list):
        continue

    for row in rows[1:]:
        cells = row.find_all(["td", "th"])
        if len(cells) < 5:
            continue
        values = [clean_text(c) for c in cells]
        all_rows.append(values)

print(f"Collected {len(all_rows)} raw table rows")

# Build a best-effort dataframe; Wikipedia column counts vary row to row
# because of rowspans, so we keep raw rows and let Stage 3 (wrangling) clean it.
max_cols = max((len(r) for r in all_rows), default=0)
padded = [r + [None] * (max_cols - len(r)) for r in all_rows]
df_raw = pd.DataFrame(padded)
df_raw.to_csv("data/spacex_wiki_raw.csv", index=False)
print(f"Saved raw scraped table to data/spacex_wiki_raw.csv ({df_raw.shape[0]} rows x {df_raw.shape[1]} cols)")
print("Inspect this file's columns manually once, then adjust 03_data_wrangling.py's")
print("WIKI_COLUMN_MAP to match, since Wikipedia's exact column order can change.")
