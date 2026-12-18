import numpy as np
import pandas as pd
from sqlalchemy import create_engine, text
import urllib.parse  # For encoding special characters in the password

# Database connection credentials
DB_USER = "root"
# Wrap your password inside urllib.parse.quote_plus()
DB_PASSWORD = urllib.parse.quote_plus("password")
DB_HOST = "localhost"
DB_PORT = "1234"
DATABASE_NAME = "e_commerce"

# Enter your table name here:
TABLE_NAME = "bamboo_orders_final"

# Create the SQLAlchemy engine
connection_url = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DATABASE_NAME}"
engine = create_engine(connection_url)

print("MySQL Engine successfully created.")

# ---------------------------------------------------------
# 2. SQL Query (Check for duplicates across all columns except Order_ID)
# ---------------------------------------------------------
# This query identifies groups where Customer, Date, Time, Product,
# and Amount are identical, but Order_ID is different.
duplicate_check_query = f"""
WITH RankedDuplicates AS (
    SELECT 
        Order_ID,
        Customer_ID,
        Seller_ID,
        Order_Date,
        Order_Time,
        Product_Name,
        Product_Category,
        Quantity_Ordered,
        Total_Revenue,
        Warehouse_Location,
        Order_Status,
        ROW_NUMBER() OVER (
            PARTITION BY 
                Customer_ID, Seller_ID, Order_Date, Order_Time, 
                Product_Name, Product_Category, Stock_Level, Stock_Status, 
                Quantity_Ordered, Unit_Cost, Unit_Price, Total_Cost, Total_Revenue, 
                Shipping_Fee, Net_Profit, Profit_Margin_Pct, Customer_Region, 
                Payment_Method, Customer_Rating, Warehouse_Location, Order_Status, 
                Estimated_Delivery_Date, Actual_Delivery_Date, Delivery_Time, 
                Delivery_Lead_Time_Days, SLA_Delivery_Status
            ORDER BY Order_ID ASC
        ) AS row_occurrence,
        COUNT(*) OVER (
            PARTITION BY 
                Customer_ID, Seller_ID, Order_Date, Order_Time, 
                Product_Name, Product_Category, Stock_Level, Stock_Status, 
                Quantity_Ordered, Unit_Cost, Unit_Price, Total_Cost, Total_Revenue, 
                Shipping_Fee, Net_Profit, Profit_Margin_Pct, Customer_Region, 
                Payment_Method, Customer_Rating, Warehouse_Location, Order_Status, 
                Estimated_Delivery_Date, Actual_Delivery_Date, Delivery_Time, 
                Delivery_Lead_Time_Days, SLA_Delivery_Status
        ) AS total_matches
    FROM {TABLE_NAME}
)
SELECT 
    Order_ID,
    Customer_ID,
    Order_Date,
    Order_Time,
    Product_Name,
    Quantity_Ordered,
    Total_Revenue,
    row_occurrence,
    total_matches
FROM RankedDuplicates
WHERE total_matches > 1
ORDER BY Customer_ID, Order_Date, Order_Time, row_occurrence;
"""

# ---------------------------------------------------------
# 3. Execution and Result Inspection
# ---------------------------------------------------------
try:
    print("Connecting to database and checking for duplicates...")
    df_duplicates = pd.read_sql(duplicate_check_query, con=engine)

    if df_duplicates.empty:
        print("\n✅ Verification Successful!")
        print(
            f"No duplicate entries found in table '{TABLE_NAME}' (excluding 'Order_ID')."
        )
    else:
        total_dup_records = len(df_duplicates)
        print(
            f"\n⚠️ Alert: Found {total_dup_records} duplicate records in the database!"
        )
        print("\nSample Duplicate Records:")
        print(df_duplicates.head(10))

except Exception as e:
    print(f"\n❌ Error occurred: {e}")
