import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Cleaned CSV dhoondhna
csv_path = BASE_DIR.parent / "data" / "cleaned_app_market_performance.csv"
if not csv_path.exists():
    csv_path = BASE_DIR / "cleaned_app_market_performance.csv"
if not csv_path.exists():
    csv_path = BASE_DIR.parent / "data" / "app_market_performance_dataset.csv"
if not csv_path.exists():
    csv_path = BASE_DIR / "app_market_performance_dataset.csv"

df = pd.read_csv(csv_path)

# Date format ensure karna
if 'Last_Updated' in df.columns:
    df['Last_Updated'] = pd.to_datetime(df['Last_Updated'])
    if 'Update_Year' not in df.columns:
        df['Update_Year'] = df['Last_Updated'].dt.year
    if 'Update_Month' not in df.columns:
        df['Update_Month'] = df['Last_Updated'].dt.month_name()
    df['Last_Updated'] = df['Last_Updated'].dt.strftime('%Y-%m-%d')

# Output SQL file path
sql_dir = BASE_DIR.parent / "sql" if (BASE_DIR.parent / "sql").exists() else BASE_DIR
output_sql = sql_dir / "insert_apps.sql"

print("SQL script generate ho rahi hai...")

with open(output_sql, "w", encoding="utf-8") as f:
    f.write("USE app_market_db;\n\n")
    f.write("-- Purana data clear karein (agar pehle se ho)\n")
    f.write("DELETE FROM apps;\n\n")
    
    # 100-100 rows ke batch me INSERT likhenge taaki fast execute ho
    batch_size = 100
    for i in range(0, len(df), batch_size):
        batch = df.iloc[i:i+batch_size]
        values_list = []
        for _, row in batch.iterrows():
            def fmt(val):
                if pd.isna(val):
                    return "NULL"
                if isinstance(val, (int, float)):
                    return str(val)
                # Single quotes escape
                clean = str(val).replace("'", "''")
                return f"'{clean}'"
            
            row_vals = ", ".join(fmt(row[col]) for col in df.columns)
            values_list.append(f"({row_vals})")
            
        cols_str = ", ".join(df.columns)
        f.write(f"INSERT INTO apps ({cols_str}) VALUES\n" + ",\n".join(values_list) + ";\n\n")

print(f"✅ Success! SQL script ban gayi:\n{output_sql}")