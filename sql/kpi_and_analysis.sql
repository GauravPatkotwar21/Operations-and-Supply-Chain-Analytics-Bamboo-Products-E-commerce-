-- ============================================================
-- Operations & Supply Chain Analytics (Bamboo Products)
-- Table: bamboo_orders_final (10,000 Orders | 2024–2025)
-- ============================================================

-- 1. Executive Sales & Profitability KPIs
SELECT
    COUNT(Order_ID) AS total_orders,
    ROUND(SUM(Total_Revenue), 2) AS total_revenue,
    ROUND(SUM(Total_Cost), 2) AS total_cost,
    ROUND(SUM(Net_Profit), 2) AS total_net_profit,
    ROUND((SUM(Net_Profit) / SUM(Total_Revenue)) * 100, 2) AS net_profit_margin_pct,
    ROUND(AVG(Customer_Rating), 2) AS avg_customer_rating
FROM bamboo_orders_final;


-- 2. Overall Delivery, Return & Cancellation KPIs
SELECT
    COUNT(*) AS total_orders,
    SUM(CASE WHEN Order_Status = 'Delivered' THEN 1 ELSE 0 END) AS delivered_orders,
    SUM(CASE WHEN Order_Status = 'In Transit' THEN 1 ELSE 0 END) AS in_transit_orders,
    SUM(CASE WHEN Order_Status = 'Returned' THEN 1 ELSE 0 END) AS returned_orders,
    SUM(CASE WHEN Order_Status = 'Cancelled' THEN 1 ELSE 0 END) AS cancelled_orders,
    ROUND(SUM(CASE WHEN Order_Status = 'Returned' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS return_rate_pct,
    ROUND(SUM(CASE WHEN Order_Status = 'Cancelled' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS cancel_rate_pct
FROM bamboo_orders_final;


-- 3. Overall SLA Performance (On-Time vs Late)
SELECT
    SLA_Delivery_Status,
    COUNT(*) AS order_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS percentage
FROM bamboo_orders_final
WHERE SLA_Delivery_Status IN ('On-Time', 'Delayed')
GROUP BY SLA_Delivery_Status;


-- 4. Warehouse-Wise SLA Performance (Central Warehouse Delay Analysis)
SELECT
    Warehouse_Location,
    COUNT(*) AS total_evaluated_orders,
    SUM(CASE WHEN SLA_Delivery_Status = 'On-Time' THEN 1 ELSE 0 END) AS on_time_orders,
    SUM(CASE WHEN SLA_Delivery_Status = 'Delayed' THEN 1 ELSE 0 END) AS delayed_orders,
    ROUND(SUM(CASE WHEN SLA_Delivery_Status = 'On-Time' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS on_time_pct,
    ROUND(SUM(CASE WHEN SLA_Delivery_Status = 'Delayed' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS delay_rate_pct,
    ROUND(AVG(Delivery_Lead_Time_Days), 2) AS avg_lead_time_days
FROM bamboo_orders_final
WHERE SLA_Delivery_Status IN ('On-Time', 'Delayed')
GROUP BY Warehouse_Location
ORDER BY delay_rate_pct DESC;


-- 5. Revenue & Profit by Product Category
SELECT
    Product_Category,
    COUNT(Order_ID) AS total_orders,
    ROUND(SUM(Total_Revenue), 2) AS category_revenue,
    ROUND(SUM(Total_Revenue) * 100.0 / SUM(SUM(Total_Revenue)) OVER (), 2) AS revenue_share_pct,
    ROUND(SUM(Net_Profit), 2) AS category_profit
FROM bamboo_orders_final
GROUP BY Product_Category
ORDER BY category_revenue DESC;


-- 6. Revenue Share by Customer Region
SELECT
    Customer_Region,
    COUNT(Order_ID) AS total_orders,
    ROUND(SUM(Total_Revenue), 2) AS region_revenue,
    ROUND(SUM(Total_Revenue) * 100.0 / SUM(SUM(Total_Revenue)) OVER (), 2) AS revenue_share_pct
FROM bamboo_orders_final
GROUP BY Customer_Region
ORDER BY region_revenue DESC;


-- 7. Orders by Payment Method
SELECT
    Payment_Method,
    COUNT(Order_ID) AS total_orders,
    ROUND(COUNT(Order_ID) * 100.0 / SUM(COUNT(Order_ID)) OVER (), 2) AS order_share_pct
FROM bamboo_orders_final
GROUP BY Payment_Method
ORDER BY total_orders DESC;


-- 8. Hourly Order Demand Pattern (Identifying 10 AM & 5–7 PM Peaks)
SELECT
    HOUR(Order_Time) AS order_hour,
    COUNT(Order_ID) AS total_orders
FROM bamboo_orders_final
GROUP BY HOUR(Order_Time)
ORDER BY order_hour;


-- 9. Critical Inventory Health (Low Stock & Out-of-Stock Risk SKUs)
SELECT
    Product_Name,
    Product_Category,
    Stock_Status,
    MIN(Stock_Level) AS min_stock_level,
    COUNT(Order_ID) AS order_lines_affected
FROM bamboo_orders_final
WHERE Stock_Status IN ('Out of Stock Risk', 'Low Stock')
GROUP BY Product_Name, Product_Category, Stock_Status
ORDER BY min_stock_level ASC, order_lines_affected DESC;


-- 10. Duplicate Record Verification (Excluding Order_ID)
WITH RankedDuplicates AS (
    SELECT
        Order_ID,
        Customer_ID,
        Order_Date,
        Order_Time,
        Product_Name,
        Quantity_Ordered,
        Total_Revenue,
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
        ) AS row_occurrence
    FROM bamboo_orders_final
)
SELECT *
FROM RankedDuplicates
WHERE row_occurrence > 1;