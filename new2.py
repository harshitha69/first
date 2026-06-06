import pandas as pd
import psycopg2
from psycopg2.extras import execute_values 

df = pd.read_csv("C:\\Users\\RAMANA\\Downloads\\Example - Sheet1.csv")
print(df)
print(df.isnull().sum())
print(df.duplicated().sum())
print(df.dtypes)

