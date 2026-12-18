-- Query 1: Multi-Table INNER JOIN (Warehouse + Product Category SLA Breach Analysis)
SELECT 
    w.Warehouse_Location,
    p.Product_Category,
    COUNT(f.Order_ID) AS Delivered_Orders,
    SUM(CASE WHEN f.SLA_Delivery_Status = 'Delayed' THEN 1 ELSE 0 END) AS Delayed_Orders,
    ROUND(
        100.0 * SUM(CASE WHEN f.SLA_Delivery_Status = 'Delayed' THEN 1 ELSE 0 END) / COUNT(f.Order_ID), 
        2
    ) AS SLA_Breach_Pct
FROM fact_orders f
INNER JOIN dim_warehouses w ON f.Warehouse_ID = w.Warehouse_ID
INNER JOIN dim_products p ON f.Product_ID = p.Product_ID
WHERE f.Order_Status = 'Delivered'
GROUP BY w.Warehouse_Location, p.Product_Category
ORDER BY SLA_Breach_Pct DESC;

-- Query 2: LEFT JOIN (Top 10 Sellers Performance & Return Rate)
SELECT 
    s.Seller_ID,
    COUNT(f.Order_ID) AS Total_Orders,
    ROUND(SUM(f.Total_Revenue), 2) AS Total_Sales,
    SUM(CASE WHEN f.Order_Status = 'Returned' THEN 1 ELSE 0 END) AS Returns,
    ROUND(AVG(f.Customer_Rating), 2) AS Avg_Rating
FROM dim_sellers s
LEFT JOIN fact_orders f ON s.Seller_ID = f.Seller_ID
GROUP BY s.Seller_ID
ORDER BY Total_Sales DESC
LIMIT 10;