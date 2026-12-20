import pandas as pd
from pathlib import Path

# File path setup
BASE_DIR = Path(__file__).resolve().parent

csv_path = BASE_DIR / "app_market_performance_dataset.csv"
if not csv_path.exists():
    csv_path = BASE_DIR.parent / "data" / "app_market_performance_dataset.csv"

# 1. Dataset Load
print("Dataset load ho raha hai...")
df = pd.read_csv(csv_path)

# 2. Date column ko Datetime me convert karna
df['Last_Updated'] = pd.to_datetime(df['Last_Updated'])

# 3. Useful new columns add karna (Feature Engineering)
df['Update_Year'] = df['Last_Updated'].dt.year
df['Update_Month'] = df['Last_Updated'].dt.month_name()

# 4. Data Validation Check
print("\n" + "="*50)
print("DATA VALIDATION CHECK:")
print(f"Rating Range: {df['Rating'].min()} to {df['Rating'].max()} (Valid 1-5)")
print(f"Price Range (USD): ${df['Price_USD'].min()} to ${df['Price_USD'].max()}")
print(f"Installs Range: {df['Installs'].min():,} to {df['Installs'].max():,}")
print(f"Total Free Apps: {(df['App_Type'] == 'Free').sum()}")
print(f"Total Paid Apps: {(df['App_Type'] == 'Paid').sum()}")
print("="*50)

# 5. Cleaned Dataset Save karna
output_dir = BASE_DIR.parent / "data" if (BASE_DIR.parent / "data").exists() else BASE_DIR
output_file = output_dir / "cleaned_app_market_performance.csv"

df.to_csv(output_file, index=False)

print(f"\n✅ Cleaned Dataset successfully save ho gaya:")
print(output_file)
print(f"\nNaye columns add hone ke baad shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")