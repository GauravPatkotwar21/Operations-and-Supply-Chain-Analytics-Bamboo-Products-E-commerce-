import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# Set seed for reproducibility
np.random.seed(42)

n_rows = 10000

# Product Categories and sub-items
categories = {
    'Kitchen & Dining': ['Bamboo Cutting Board', 'Bamboo Cutlery Set', 'Bamboo Cooking Utensils', 'Bamboo Straw Pack', 'Bamboo Salad Bowl'],
    'Home & Decor': ['Bamboo Floor Mat', 'Bamboo Tissue Box Cover', 'Bamboo Coaster Set', 'Bamboo Picture Frame', 'Bamboo Plant Stand'],
    'Furniture': ['Bamboo Coffee Table', 'Bamboo Shoe Rack', 'Bamboo Bookshelf', 'Bamboo Folding Chair', 'Bamboo Nightstand'],
    'Apparel & Textiles': ['Bamboo Fiber T-Shirt', 'Bamboo Bedsheet Set', 'Bamboo Bath Towel', 'Bamboo Socks (Pack of 5)', 'Bamboo Pillowcase'],
    'Personal Care': ['Bamboo Toothbrush (Pack of 4)', 'Bamboo Hair Brush', 'Bamboo Cotton Swabs', 'Bamboo Soap Dish', 'Bamboo Charcoal Cleanser']
}

flat_products = []
for cat, items in categories.items():
    for item in items:
        flat_products.append((cat, item))

# Generate base data
product_indices = np.random.choice(len(flat_products), size=n_rows)
selected_categories = [flat_products[i][0] for i in product_indices]
selected_products = [flat_products[i][1] for i in product_indices]

# IDs
order_ids = [f"BMB-{100000 + i}" for i in range(n_rows)]
customer_ids = [f"CUST-{np.random.randint(1000, 9999)}" for _ in range(n_rows)]
seller_ids = [f"VEND-{np.random.randint(10, 50)}" for _ in range(n_rows)]

# Dates (spanning 2 years)
start_date = datetime(2024, 1, 1)
order_dates = [start_date + timedelta(days=int(np.random.randint(0, 730))) for _ in range(n_rows)]
transit_days = np.random.randint(1, 8, size=n_rows)
delivery_dates = [od + timedelta(days=int(td)) for od, td in zip(order_dates, transit_days)]

# Pricing and Costs (in USD or local currency)
base_prices = {
    'Kitchen & Dining': (12, 45),
    'Home & Decor': (15, 60),
    'Furniture': (50, 250),
    'Apparel & Textiles': (10, 80),
    'Personal Care': (5, 25)
}

unit_prices = [
    round(np.random.uniform(base_prices[cat][0], base_prices[cat][1]), 2)
    for cat in selected_categories
]
cost_margins = np.random.uniform(0.40, 0.65, size=n_rows)  # Cost of Goods Sold is 40-65% of price
unit_costs = [round(p * m, 2) for p, m in zip(unit_prices, cost_margins)]

quantities = np.random.choice([1, 2, 3, 4, 5], size=n_rows, p=[0.60, 0.22, 0.10, 0.05, 0.03])
total_revenues = [round(p * q, 2) for p, q in zip(unit_prices, quantities)]
shipping_costs = np.random.choice([0.0, 4.99, 7.99, 12.50], size=n_rows, p=[0.40, 0.35, 0.15, 0.10])

# Operations & Logistics
order_statuses = np.random.choice(['Delivered', 'In Transit', 'Returned', 'Cancelled'], size=n_rows, p=[0.88, 0.05, 0.04, 0.03])
payment_methods = np.random.choice(['Credit Card', 'UPI / Direct Debit', 'PayPal', 'Cash on Delivery'], size=n_rows)
customer_regions = np.random.choice(['North America', 'Europe', 'Asia-Pacific', 'Latin America'], size=n_rows, p=[0.45, 0.30, 0.18, 0.07])
warehouse_locations = np.random.choice(['Warehouse-East', 'Warehouse-West', 'Warehouse-Central'], size=n_rows)
customer_ratings = np.random.choice([5, 4, 3, 2, 1], size=n_rows, p=[0.62, 0.23, 0.08, 0.04, 0.03])
inventory_stock = np.random.randint(0, 500, size=n_rows)

# Create DataFrame
bamboo_df = pd.DataFrame({
    'Order_ID': order_ids,
    'Customer_ID': customer_ids,
    'Order_Date': order_dates,
    'Estimated_Delivery_Date': delivery_dates,
    'Order_Status': order_statuses,
    'Product_Name': selected_products,
    'Product_Category': selected_categories,
    'Warehouse_Location': warehouse_locations,
    'Stock_Level': inventory_stock,
    'Unit_Cost': unit_costs,
    'Unit_Price': unit_prices,
    'Quantity_Ordered': quantities,
    'Total_Revenue': total_revenues,
    'Shipping_Fee': shipping_costs,
    'Customer_Region': customer_regions,
    'Payment_Method': payment_methods,
    'Customer_Rating': customer_ratings,
    'Seller_ID': seller_ids
})

# Save to CSV
bamboo_df.to_csv("bamboo_products_10000.csv", index=False)
print(f"Dataset generated successfully with shape: {bamboo_df.shape}")
print(bamboo_df.head(3))