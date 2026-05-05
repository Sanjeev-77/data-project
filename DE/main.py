import psycopg2
import pandas as pd

# Connect to Postgres
conn = psycopg2.connect(
    dbname="postgres",
    user="postgres",
    password="postgres123",
    host="localhost",
    port="5432"
)

# Extract: Read data
query = "SELECT * FROM sales;"
df = pd.read_sql(query, conn)

print("Raw Data:")
print(df)

# Transform: Add total column
df["total"] = df["quantity"] * df["price"]

# Aggregate: Total sales per product
agg_df = df.groupby("product")["total"].sum().reset_index()

print("\nTransformed Data:")
print(agg_df)

# Load: Write back to Postgres
cursor = conn.cursor()
cursor.execute("DROP TABLE IF EXISTS sales_summary;")
cursor.execute("CREATE TABLE sales_summary (product VARCHAR(50), total NUMERIC);")

for _, row in agg_df.iterrows():
    cursor.execute("INSERT INTO sales_summary (product, total) VALUES (%s, %s)", (row["product"], row["total"]))

conn.commit()
cursor.close()
conn.close()
