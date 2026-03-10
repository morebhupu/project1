#data_preprocessing.py
import pandas as pd
import os
import sqlite3
from src.config import DATA_PATH, DB_PATH

def prepare_database():
    # Check if the file exists at the specified path
    if not os.path.exists(DATA_PATH):
        return f"Error: File not found at {os.path.abspath(DATA_PATH)}"

    try:
        # Use read_excel for .xlsx files
        # Note: This reads the first sheet by default. 
        df = pd.read_excel(DATA_PATH)
        
        # Ensure numeric columns are correct for calculations
        df['sales_amount'] = pd.to_numeric(df['sales_amount'], errors='coerce')
        df['unit_price'] = pd.to_numeric(df['unit_price'], errors='coerce')
        
        # Connect to SQLite (Task 1)
        conn = sqlite3.connect(DB_PATH)
        
        # Load the dataframe into the 'sales' table
        df.to_sql('sales', conn, if_exists='replace', index=False)
        conn.close()
        return "Database Prepared Successfully"
    except Exception as e:
        return f"An error occurred while reading the Excel file: {e}"

def query_db(sql_query):
    conn = sqlite3.connect(DB_PATH)
    result = pd.read_sql_query(sql_query, conn)
    conn.close()
    return result