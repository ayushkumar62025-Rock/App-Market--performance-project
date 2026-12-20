import pandas as pd

# Dataset load
df = pd.read_csv("app_market_performance_dataset.csv")

print("First 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
print(df.info())


import pandas as pd
from pathlib import Path

# Script jis folder me hai waha se file dhoondhna
BASE_DIR = Path(__file__).resolve().parent

# Check karega dono location me (same folder ya data folder)
csv_path = BASE_DIR / "app_market_performance_dataset.csv"
if not csv_path.exists():
    csv_path = BASE_DIR.parent / "data" / "app_market_performance_dataset.csv"

# Dataset load
df = pd.read_csv(csv_path)

print("=" * 55)
print("1. DATASET SHAPE:")
print(f"Total Rows: {df.shape[0]} | Total Columns: {df.shape[1]}")

print("\n" + "=" * 55)
print("2. MISSING (NULL) VALUES:")
print(df.isnull().sum())
print(f"\nTotal Missing Values in Entire Dataset: {df.isnull().sum().sum()}")

print("\n" + "=" * 55)
print("3. DUPLICATE ROWS:")
duplicates = df.duplicated().sum()
print(f"Total Duplicate Rows: {duplicates}")

print("\n" + "=" * 55)
print("4. DATA TYPES:")
print(df.dtypes)

print("\n" + "=" * 55)
print("5. BASIC STATISTICAL SUMMARY:")
print(df.describe())