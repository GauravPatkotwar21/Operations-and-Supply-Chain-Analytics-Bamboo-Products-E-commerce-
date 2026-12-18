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
    query = "SELECT * FROM orders"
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

    # Feature Engineering (Operational & Financial Metrics)
    # Add business-critical dimensions and KPIs to the cleaned data for SQL analysis and Power BI visuals

    # Delivery Lead Time (Days):
    # Number of days between order placement and estimated delivery date
    df['Delivery_Lead_Time_Days'] = (df['Estimated_Delivery_Date'] - df['Order_Date']).dt.days

    # Cost of Goods Sold (Total Cost) & Net Profit:
    # Calculate total cost and net profit from unit cost, quantity, and total revenue
    df['Total_Cost'] = (df['Unit_Cost'] * df['Quantity_Ordered']).round(2)
    df['Net_Profit'] = (df['Total_Revenue'] - df['Total_Cost']).round(2)

    # Profit Margin Percentage:
    # Percentage profit margin earned on each order
    df['Profit_Margin_Pct'] = ((df['Net_Profit'] / df['Total_Revenue']) * 100).round(2)

    # Inventory Risk Buckets (Stock_Status):
    # Classify stock availability across warehouses
    conditions = [
        df['Stock_Level'] <= 25,
        (df['Stock_Level'] > 25) & (df['Stock_Level'] <= 100),
        df['Stock_Level'] > 100
    ]
    choices = ['Out of Stock Risk', 'Low Stock', 'Healthy Stock']
    df['Stock_Status'] = np.select(conditions, choices, default='Healthy Stock')

    print(f"\nTotal Rows and Columns: {df.shape}")

    # Load the cleaned DataFrame into MySQL
    table_name = "orders_cleaned"

    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",  # Replace the table with fresh data if it already exists
        index=False,
        chunksize=1000        # Insert data in batches of 1,000 rows
    )

    print(f"Cleaned dataset successfully saved to table '{table_name}'!")

    # Export cleaned CSV file as a backup
    df.to_csv("bamboo_products_cleaned.csv", index=False)

except Exception as e:
    print(f"\nError occurred: {e}")
