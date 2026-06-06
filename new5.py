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
import pandas as pd

df = pd.read_csv(r"C:\Users\Public\Example - Sheet1.csv")

# Create Revenue column
df["Revenue"] = df["Quantity"] * df["Unit_Price"]

# Product-wise Revenue
product_revenue = df.groupby("Product")["Revenue"].sum()

print("Product-wise Revenue:")
print(product_revenue)

import pandas as pd

df = pd.read_csv(r"C:\Users\Public\Example - Sheet1.csv")

# Create Revenue column
df["Revenue"] = df["Quantity"] * df["Unit_Price"]

# City-wise Revenue
city_revenue = df.groupby("City")["Revenue"].sum()

print("City-wise Revenue:")
print(city_revenue)

total_orders = df["Order_ID"].nunique()
print("Total Orders =", total_orders)

# Sum quantity for each product
product_sales = df.groupby("Product")["Quantity"].sum()
# Create Revenue column
df["Revenue"] = df["Quantity"] * df["Unit_Price"]

# Group by Product
result = df.groupby("Product").agg({
    "Quantity": "sum",
    "Revenue": "sum"
})

# Find best-selling product
best_product = result["Quantity"].idxmax()

print("Best Selling Product:", best_product)
print("Total Quantity Sold:", result.loc[best_product, "Quantity"])
print("Total Revenue:", result.loc[best_product, "Revenue"])
conn.commit()
cur.close()
conn.close()

print("Data inserted successfully!")