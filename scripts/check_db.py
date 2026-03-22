import sqlite3
import pandas as pd

conn = sqlite3.connect('../database/sales.db')
df = pd.read_sql("SELECT * FROM sales", conn)

print(df)
