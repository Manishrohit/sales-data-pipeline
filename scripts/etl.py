import pandas as pd
import sqlite3

# Extract
df = pd.read_csv('../data/raw_sales.csv')

# Transform
df = df.dropna()
df['amount'] = df['amount'].astype(int)

# Load
conn = sqlite3.connect('../database/sales.db')
df.to_sql('sales', conn, if_exists='replace', index=False)

print("ETL Completed Successfully")
