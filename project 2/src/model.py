#model.py
import sqlite3
import pandas as pd
from src.config import DB_PATH

def run_query(query):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql(query, conn)
    conn.close()
    return df

# Total Revenue
def total_sales():
    return run_query("""
        SELECT SUM(sales_amount) AS total_revenue
        FROM sales
    """)

# Sales by Product
def sales_by_product():
    return run_query("""
        SELECT product_name,
               SUM(sales_amount) AS total_sales
        FROM sales
        GROUP BY product_name
        ORDER BY total_sales DESC
    """)

# Monthly Trend
def sales_by_month():
    return run_query("""
        SELECT transaction_month,
               SUM(sales_amount) AS total_sales
        FROM sales
        GROUP BY transaction_month
        ORDER BY transaction_month
    """)