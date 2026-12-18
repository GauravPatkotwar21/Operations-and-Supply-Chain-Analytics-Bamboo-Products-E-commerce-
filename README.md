# Operations and Supply Chain Analytics (Bamboo Products E-commerce )

An end-to-end data analytics project analyzing **10,000 e-commerce orders** (Jan 2024 – Dec 2025) across **25 Bamboo SKUs**, **3 regional warehouses**, and **4 global markets** to optimize sales performance, warehouse SLAs, and inventory health.

---

## Tech Stack
* **Python:** Data cleaning, duplicate verification, outlier filtering, EDA & KPI feature engineering (`data_cleaning.py`, `duplicate_remove.py`, `kpi.py`)
* **SQL (MySQL):** Multi-table queries, CTEs, window functions & KPI analysis (`operations_supply_chain_analysis.sql`)
* **Power BI:** 2-page interactive dark-theme executive dashboard & DAX measures
* **AI Tools:** Query optimization, visual polish & executive storytelling

---

## Key Performance Indicators (KPIs)
| Metric | Value | Details |
| :--- | :--- | :--- |
| **Total Sales Revenue** | $913.09K | Across 10,000 orders (2024–2025) |
| **Total Net Profit** | $433.38K | 47.46% net profit margin |
| **Average Customer Rating** | 4.36 / 5.0 | High buyer satisfaction score |
| **On-Time Delivery (OTD)** | 84.44% | 7,423 on-time deliveries |
| **Overall SLA Breach / Delay Rate** | 15.56% | 1,368 late deliveries overall |
| **Warehouse-Central Delay Rate** | 16.14% | Highest delay rate among warehouses |
| **Return & Cancel Rate** | 3.99% / 2.85% | 399 returned, 285 cancelled orders |
| **Stock Risk Items** | 25 SKUs | 525 out-of-stock risk order lines |

---

## Dashboard Preview
### Page 1: Sales Overview
![Sales Overview](images/dashboard_sales_overview.png)

### Page 2: Logistics & Inventory Health
![Logistics & Inventory](images/dashboard_logistics_inventory.png)

---

## Key Findings & Actionable Strategy
* **Peak Order Hours:** Order volume spikes at **10 AM** and **5 PM–7 PM** → Align warehouse shifts and packing staff to peak hours.
* **Central Warehouse Delays:** Slow evening dispatch drives a **16.14%** delay rate at Warehouse-Central → Streamline evening dispatch workflows.
* **Inventory Risk:** 20% of order lines occurred during low inventory → Implement automated low-stock email alerts and Python demand forecasting.
* **Category Revenue Driver:** Furniture generates **53.7%** ($490.3K) of total revenue → Bundle Personal Care items with Furniture to grow basket size.

---

## Repository Structure
```text
Operations-Supply-Chain-Analytics/
├── data/           # Cleaned dataset (CSV)
├── images/         # Power BI dashboard screenshots (PNG)
├── powerbi/        # Power BI (.pbix) 2-page dashboard file
├── presentation/   # Final 14-slide executive report (PPTX)
├── python/         # Data cleaning, deduplication & KPI scripts
├── sql/            # SQL KPI & analytical queries
└── README.md       # Project documentation
