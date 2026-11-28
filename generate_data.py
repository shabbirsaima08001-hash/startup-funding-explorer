"""Makes a FAKE startup funding table (startups.csv). No real companies."""
import random
import pandas as pd

random.seed(11)
sectors = ["Fintech", "HealthTech", "SaaS", "Climate", "EdTech", "AI", "E-commerce"]
countries = ["Italy", "Germany", "France", "Spain", "Poland", "Netherlands", "Sweden"]
stages = ["Pre-seed", "Seed", "Series A", "Series B"]
stage_range = {"Pre-seed": (0.1, 0.6), "Seed": (0.5, 3), "Series A": (3, 15), "Series B": (12, 50)}  # million EUR
sector_boost = {"AI": 1.4, "Fintech": 1.2, "Climate": 1.1, "SaaS": 1.0, "HealthTech": 1.0, "EdTech": 0.7, "E-commerce": 0.8}

rows = []
for i in range(1, 301):
    stage = random.choices(stages, weights=[30, 40, 20, 10])[0]
    low, high = stage_range[stage]
    sector = random.choice(sectors)
    rows.append({
        "startup_id": f"S{i:04d}",
        "sector": sector,
        "country": random.choices(countries, weights=[15, 25, 18, 12, 10, 12, 8])[0],
        "stage": stage,
        "year": random.randint(2019, 2025),
        "funding_meur": round(random.uniform(low, high) * sector_boost[sector], 2),
    })
pd.DataFrame(rows).to_csv("startups.csv", index=False)
print("Created startups.csv with", len(rows), "fake startups")
