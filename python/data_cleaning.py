import numpy as np
import pandas as pd
from sqlalchemy import create_engine
import urllib.parse  # For encoding special characters in the password

# Database connection credentials
DB_USER = "root"
# Wrap your password inside urllib.parse.quote_plus()
DB_PASSWORD = urllib.parse.quote_plus("password")
DB_HOST = "localhost"
DB_PORT = "1234"
DATABASE_NAME = "e_commerce"

# Create the SQLAlchemy engine
connection_url = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DATABASE_NAME}"
engine = create_engine(connection_url)

print("MySQL Engine successfully created.")


try:
    # Execute SQL query to load the data
    query = "SELECT * FROM bamboo_orders_final"
    df = pd.read_sql(query, con=engine)

    # Check basic data overview
    print(f"\nTotal Rows and Columns: {df.shape}")
    print("\n--- Dataframe Info ---")
    print(df.info())

    # Preview the first 5 rows (Optional)
    print("\n--- First 5 Rows ---")
    print(df.head())

    # Check for missing values
    print("Missing values in each column:\n", df.isnull().sum())

    # Check for duplicate rows
    duplicates = df.duplicated(subset=['Order_ID']).sum()
    print(f"Number of duplicate Order IDs: {duplicates}")

    # Remove duplicate rows
    df.drop_duplicates(subset=['Order_ID'], keep='first', inplace=True)

    # Handle missing values (Imputation): If Shipping_Fee is missing (NaN), fill it with 0.0 (Free Shipping)
    df['Shipping_Fee'] = df['Shipping_Fee'].fillna(0.0)

    # Date formatting & standardization
    df['Order_Date'] = pd.to_datetime(df['Order_Date'])
    df['Estimated_Delivery_Date'] = pd.to_datetime(df['Estimated_Delivery_Date'])

    # Data integrity & outlier filtering:
    # Filter out rows where quantity < 1 or unit price <= 0
    df = df[(df['Quantity_Ordered'] > 0) & (df['Unit_Price'] > 0)]

    # String normalization & whitespace trimming
    # Text from user input or multiple systems may contain hidden spaces or casing errors
    text_columns = ['Product_Name', 'Product_Category', 'Warehouse_Location', 'Customer_Region', 'Payment_Method', 'Order_Status']

    for col in text_columns:
        df[col] = df[col].astype(str).str.strip().str.title()

except Exception as e:
    print(f"\nError occurred: {e}")
