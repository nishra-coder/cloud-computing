# Week 2, Lab 6 (Part 2): convert sales.csv to JSON and Parquet.
# Run make_data.py first. Then run: python convert.py
# It prints the size of each file in KB.
import os
import pandas as pd
df = pd.read_csv("sales.csv")
df.to_json("sales.json", orient="records", lines=True)
df.to_parquet("sales.parquet", index=False)
for f in ["sales.csv", "sales.json", "sales.parquet"]:
    print(f, round(os.path.getsize(f) / 1024), "KB")
