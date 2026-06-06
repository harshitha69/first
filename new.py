import pandas as pd
import psycopg2
from psycopg2.extras import execute_values   # ✅ FIX 1

df = pd.read_csv("C:\\Users\\RAMANA\\Downloads\\Data-1.csv")

print(df)
print(df.isnull().sum())
print(df.duplicated().sum())
print(df.dtypes)

conn = psycopg2.connect(
    host="localhost",
    database="harshitha",
    user="postgres",
    password="12345",
    port="5432"
)

cursor = conn.cursor()
print("connected")

cursor.execute("""
CREATE TABLE IF NOT EXISTS data (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    age INT,
    marks INT
)
""")
conn.commit()

# ✅ FIX 2: do NOT insert id
query = "INSERT INTO data (name, age, marks) VALUES %s"

data = [tuple(row) for row in df[['name', 'age', 'marks']].to_numpy()]  # safer

execute_values(cursor, query, data)

conn.commit()
print("Data inserted successfully")

cursor.close()
conn.close()