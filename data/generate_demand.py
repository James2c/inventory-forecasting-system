import pandas as pd
import random
from datetime import datetime, timedelta
import requests

API_URL = "http://127.0.0.1:8000"

# Product Map (get from real IDs)
products_data = requests.get(f"{API_URL}/products/").json()

products = {
    p["id"]: p["name"]
    for p in products_data
}

rows = []

start_date = datetime(2026, 1, 1)
days = 60

for product_id in products.keys():

    base_demand = random.randint(20, 100)

    for i in range(days):

        date = start_date + timedelta(days=i)

        # add realistic variation (trend + noise)
        trend = i * random.uniform(0.01, 0.05)
        noise = random.randint(-5, 5)

        quantity = max(1, int(base_demand + trend + noise))

        rows.append([
            product_id,
            date.strftime("%Y-%m-%d"),
            quantity
        ])

df = pd.DataFrame(rows, columns=["product_id", "date", "quantity"])

df.to_csv("data/sample_demand_multi.csv", index=False)

print("Generated dataset:")
print(df.head())