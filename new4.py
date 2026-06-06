import pandas as pd
import psycopg2
from psycopg2.extras import execute_values

# Read CSV
df = pd.read_csv(r"C:\Users\Public\Example - Sheet1.csv")
print(df.columns.tolist())

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="harshitha",
    user="postgres",
    password="12345"
)

cur = conn.cursor()

# Example table
cur.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INT,
    name VARCHAR(100),
    dept VARCHAR(100),
    salary INT
)
""")

df["Revenue"] = df["Quantity"] * df["Unit_Price"]

total_revenue = df["Revenue"].sum()

print("Total Revenue =", total_revenue)

conn.commit()
cur.close()
conn.close()

print("Data inserted successfully!")