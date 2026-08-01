"""
STAGE 3 — Data Wrangling
Rubric: 1.7 (Data Wrangling Methodology slide)
 
This script wrangles the dataset from `data/dataset_part_2.csv`. It standardizes
column names, handles missing values, and engineers new features required for
the analysis and modeling stages, such as `LandingOutcome` and `Year`.
"""
import pandas as pd
import numpy as np
import os
os.makedirs("data", exist_ok=True)
# --- Load the project's dataset ---
df = pd.read_csv("data/dataset_part_2.csv")   # As per README, this project used dataset_part_2.csv
df.rename(columns={"Outcome": "OutcomeString"}, inplace=True) # Avoid conflict with dataframe method

# --- Missing value handling ---
# The dataset is already clean, but this ensures robustness.
df["PayloadMass"] = df["PayloadMass"].fillna(df["PayloadMass"].mean())
df["LandingPad"] = df["LandingPad"].fillna("Unknown")

# --- Engineer 'LandingOutcome' from the 'OutcomeString' column ---
# The 'OutcomeString' column contains values like "True ASDS", "False Ocean", "None None".
# We will create a 3-class outcome: Success, Failure, No Attempt.
def classify_landing(value):
    if pd.isna(value) or value is None:
        return "No Attempt"
    v = str(value).lower()
    if "true" in v:
        return "Success"
    if "false" in v:
        return "Failure"
    if "none" in v:
        return "No Attempt"
    return "Unknown"

df["LandingOutcome"] = df["OutcomeString"].apply(classify_landing)

# --- Engineer 'LandingType' from the 'OutcomeString' column ---
# This extracts the method of landing (e.g., ASDS, RTLS, Ocean).
def landing_type(value):
    if pd.isna(value):
        return "None"
    v = str(value).split()[1].upper() if len(str(value).split()) > 1 else "None"
    if v == "ASDS":
        return "ASDS" # Autonomous Spaceport Drone Ship
    if v == "RTLS":
        return "RTLS" # Return To Launch Site
    if "OCEAN" in v:
        return "Ocean"
    return "None"

df["LandingType"] = df["OutcomeString"].apply(landing_type)

# --- Add Year column for time-series analysis ---
df["Year"] = pd.to_datetime(df["Date"]).dt.year

# --- One-hot encode for modeling later (Stage 8) ---
cat_cols = [c for c in ["Orbit", "LaunchSite", "LandingType", "Serial"] if c in df.columns]
features_df = pd.get_dummies(df, columns=cat_cols)
# Keep only numeric + boolean dummy columns for the model.
# NOTE: pd.get_dummies returns booleans for the dummy columns. Booleans are
# NOT included in np.number, so select_dtypes(include=np.number) would silently
# drop all one-hot encoded features. Include bool explicitly to avoid that bug.
model_cols = features_df.select_dtypes(include=[np.number, bool]).columns
cols_to_drop = ["Class", "Year", "Longitude", "Latitude"]
features_df = features_df[[c for c in model_cols if c not in cols_to_drop]]
# Convert boolean dummies to 0/1 so StandardScaler and scikit-learn can use them.
bool_cols = features_df.select_dtypes(include=bool).columns
features_df[bool_cols] = features_df[bool_cols].astype(int)

df.to_csv("data/spacex_clean.csv", index=False)
features_df.to_csv("data/spacex_features.csv", index=False)
print(f"\nSaved data/spacex_clean.csv ({len(df)} rows)")
print(f"Saved data/spacex_features.csv ({features_df.shape[1]} model-ready features)")
if "LandingOutcome" in df.columns:
    print("\nLanding outcome distribution:")
    print(df["LandingOutcome"].value_counts())
