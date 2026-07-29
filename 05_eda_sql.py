"""
STAGE 5 — EDA with SQL
Rubric: 1.9 (EDA with SQL slide), 1.12 (EDA SQL results)

Loads the cleaned data into an in-memory SQLite database and runs the
required queries: launch sites, payloads, success rates, rankings, and
time analysis. Prints each result so you can screenshot it for slides.
"""
import pandas as pd
import sqlite3

conn = sqlite3.connect(":memory:")
df = pd.read_csv("data/spacex_clean.csv")
df.to_sql("launches", conn, index=False, if_exists="replace")

def run(title, query):
    print(f"\n--- {title} ---")
    result = pd.read_sql(query, conn)
    print(result)
    return result

# 1. Distinct launch sites
run("Launch Sites", """
    SELECT DISTINCT LaunchSite FROM launches;
""")

# 2. Total payload mass carried by boosters
run("Total Payload Mass (kg)", """
    SELECT SUM(PayloadMass) AS total_payload_mass_kg FROM launches;
""")

# 3. Average payload mass by orbit
run("Average Payload Mass by Orbit", """
    SELECT Orbit, AVG(PayloadMass) AS avg_payload_mass_kg
    FROM launches GROUP BY Orbit ORDER BY avg_payload_mass_kg DESC;
""")

# 4. Landing success rate by launch site
run("Landing Success Rate by Launch Site", """
    SELECT LaunchSite,
           ROUND(AVG(Class) * 100, 1) AS success_rate_pct,
           COUNT(*) AS total_launches
    FROM launches GROUP BY LaunchSite ORDER BY success_rate_pct DESC;
""")

# 5. Ranking: launch sites by total launches
run("Launch Sites Ranked by Volume", """
    SELECT LaunchSite, COUNT(*) AS launches
    FROM launches GROUP BY LaunchSite ORDER BY launches DESC;
""")

# 6. Time analysis: launches per year
run("Launches per Year", """
    SELECT Year, COUNT(*) AS launches, SUM(Class) AS successful_landings
    FROM launches GROUP BY Year ORDER BY Year;
""")

# 7. Boosters with highest number of reused flights
run("Most-Reused Cores", """
    SELECT Flights, COUNT(*) AS count
    FROM launches WHERE Reused = 1
    GROUP BY Flights ORDER BY Flights DESC;
""")

conn.close()
print("\nAll SQL queries executed. Screenshot each result block for slide 1.9/1.12.")
