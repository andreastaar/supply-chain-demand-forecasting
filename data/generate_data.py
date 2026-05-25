import numpy as np
import pandas as pd
from pathlib import Path

np.random.seed(42)

n_skus = 20
n_locations = 5
start_date = "2022-01-03"
n_weeks = 104  # 2 years

dates = pd.date_range(start=start_date, periods=n_weeks, freq="W")
categories = ["Electronics", "Apparel", "Food", "Home", "Sports"]
locations = [f"DC-{i:02d}" for i in range(1, n_locations + 1)]
skus = [f"SKU-{i:04d}" for i in range(1, n_skus + 1)]

rows = []
for sku_id, sku in enumerate(skus):
    category = categories[sku_id % len(categories)]
    base_demand = np.random.randint(80, 400)
    trend = np.random.uniform(-0.5, 1.5)
    seasonality_amp = np.random.uniform(0.1, 0.4)

    for loc in locations:
        loc_factor = np.random.uniform(0.6, 1.4)
        for i, date in enumerate(dates):
            week_of_year = date.isocalendar()[1]
            # Seasonal component (peaks around week 48-52 for holiday)
            seasonal = 1 + seasonality_amp * np.sin(2 * np.pi * (week_of_year - 10) / 52)
            trend_component = 1 + trend * i / n_weeks
            noise = np.random.normal(1, 0.08)
            demand = max(0, int(base_demand * loc_factor * seasonal * trend_component * noise))

            rows.append({
                "date": date,
                "sku": sku,
                "category": category,
                "location": loc,
                "demand": demand,
                "price": round(np.random.uniform(10, 200), 2),
                "promotion": int(np.random.random() < 0.15),
                "holiday_week": int(week_of_year in [1, 23, 48, 49, 50, 51, 52]),
            })

df = pd.DataFrame(rows)
Path("data").mkdir(exist_ok=True)
df.to_csv("data/demand_history.csv", index=False)
print(f"Generated {len(df):,} records → data/demand_history.csv")
