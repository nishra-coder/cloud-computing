# Week 2, Lab 6 (Part 1): make a sample sales file.
# Creates sales.csv with 100,000 random orders.
# Nothing to rename. Run it with: python make_data.py
import pandas as pd, numpy as np
n = 100_000
df = pd.DataFrame({
    "order_id": range(1, n + 1),
    "city": np.random.choice(["Chennai","Mumbai","Delhi"], n),
    "amount": np.random.randint(100, 5000, n)})
df.to_csv("sales.csv", index=False)
