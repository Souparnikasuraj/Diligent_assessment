import sqlite3
import pandas as pd

# The database file created by ingest.py
db_file = 'ecom_data.db'
conn = sqlite3.connect(db_file)

# The SQL query to join multiple tables, calculate total spent, and rank.
# This query addresses Exercise 4: Top 5 Customers by Total Spending.
sql_query = """
SELECT
    T1.customer_id,
    T1.first_name || ' ' || T1.last_name AS customer_full_name,
    SUM(T2.total_amount) AS total_spent
FROM
    customers AS T1
JOIN
    orders AS T2 ON T1.customer_id = T2.customer_id
GROUP BY
    T1.customer_id, customer_full_name
ORDER BY
    total_spent DESC
LIMIT 5;
"""

# Execute the query using Pandas for clean, readable output
try:
    df_report = pd.read_sql_query(sql_query, conn)

    print("\n--- Report: Top 5 Customers by Total Spending ---")
    print(df_report.to_markdown(index=False, floatfmt=".2f")) # Format output nicely

except Exception as e:
    print(f"An error occurred while running the SQL query: {e}")

finally:
    conn.close()
    print("\nDatabase connection closed.")