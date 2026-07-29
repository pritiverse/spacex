"""
STAGE 4 — EDA with Data Visualization
Rubric: 1.8 (EDA with Data Visualization slide), 1.11 (EDA visualization results)

Produces the scatter plots, bar charts, and yearly trend chart the rubric
asks for, and saves each as a PNG you can drop straight into slides.
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("images", exist_ok=True)
sns.set_style("whitegrid")

df = pd.read_csv("data/spacex_clean.csv")

# 1. Flight number vs launch site (scatter, colored by outcome)
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x="FlightNumber", y="LaunchSite", hue="LandingOutcome")
plt.title("Launch Site vs Flight Number, by Landing Outcome")
plt.xlabel("Flight Number")
plt.ylabel("Launch Site")
plt.tight_layout()
plt.savefig("images/scatter_flight_vs_site.png", dpi=150)
plt.close()

# 2. Payload mass vs launch site (scatter, colored by outcome)
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x="PayloadMass", y="LaunchSite", hue="LandingOutcome")
plt.title("Payload Mass vs Launch Site, by Landing Outcome")
plt.xlabel("Payload Mass (kg)")
plt.ylabel("Launch Site")
plt.tight_layout()
plt.savefig("images/scatter_payload_vs_site.png", dpi=150)
plt.close()

# 3. Success rate by orbit type (bar chart)
orbit_success = df.groupby("Orbit")["Class"].mean().sort_values(ascending=False)
plt.figure(figsize=(10, 6))
# Color-code bars by success rate for better visual distinction
colors = sns.color_palette("coolwarm_r", n_colors=len(orbit_success))
orbit_success.plot(kind="bar", color=colors)
plt.title("Landing Success Rate by Orbit Type")
plt.ylabel("Success Rate")
plt.xlabel("Orbit")
plt.ylim(0, 1.1)  # Extend y-axis to make 100% success clear
plt.tight_layout()
plt.savefig("images/bar_success_by_orbit.png", dpi=150)
plt.close()

# 4. Flight number vs payload mass (scatter, colored by outcome)
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x="FlightNumber", y="PayloadMass", hue="LandingOutcome")
plt.title("Payload Mass vs Flight Number, by Landing Outcome")
plt.tight_layout()
plt.savefig("images/scatter_flight_vs_payload.png", dpi=150)
plt.close()

# 5. Yearly landing success trend (line chart)
yearly = df.groupby("Year")["Class"].mean()
plt.figure(figsize=(10, 6))
yearly.plot(marker="o", color="#d63b3b")
plt.title("Yearly Trend: Falcon 9 Landing Success Rate")
plt.xlabel("Year")
plt.ylabel("Success Rate")
plt.tight_layout()
plt.savefig("images/line_yearly_success_trend.png", dpi=150)
plt.close()

print("Saved 5 charts to images/:")
for f in ["scatter_flight_vs_site.png", "scatter_payload_vs_site.png",
          "bar_success_by_orbit.png", "scatter_flight_vs_payload.png",
          "line_yearly_success_trend.png"]:
    print(" -", f)
