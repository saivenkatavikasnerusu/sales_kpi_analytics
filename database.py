import sqlite3
import pandas as pd
import random
from datetime import datetime, timedelta

REGIONS = ["North", "South", "East", "West"]
CATEGORIES = ["Electronics", "Clothing", "Groceries", "Furniture", "Sports"]
PRODUCTS = {
    "Electronics": ["Laptop", "Phone", "Tablet", "Headphones", "Smartwatch"],
    "Clothing": ["Jacket", "Shirt", "Jeans", "Dress", "Sneakers"],
    "Groceries": ["Organic Milk", "Fresh Bread", "Eggs", "Coffee Beans", "Pasta"],
    "Furniture": ["Office Chair", "Standing Desk", "Bookshelf", "Sofa", "Lamp"],
    "Sports": ["Yoga Mat", "Dumbbells", "Running Shoes", "Bicycle", "Tennis Racket"],
}
SALES_REPS = ["Alice Chen", "Bob Martin", "Carol Singh", "David Lee", "Eva Torres"]


def setup_database(db_path="sales_data.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            sale_id     INTEGER PRIMARY KEY AUTOINCREMENT,
            sale_date   TEXT NOT NULL,
            region      TEXT NOT NULL,
            category    TEXT NOT NULL,
            product     TEXT NOT NULL,
            sales_rep   TEXT NOT NULL,
            units_sold  INTEGER NOT NULL,
            unit_price  REAL NOT NULL,
            revenue     REAL NOT NULL,
            cost        REAL NOT NULL,
            profit      REAL NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS targets (
            month       TEXT PRIMARY KEY,
            target_revenue REAL NOT NULL,
            target_profit  REAL NOT NULL
        )
    """)

    conn.commit()
    return conn


def insert_sample_data(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM sales")
    if cursor.fetchone()[0] > 0:
        return  # Already populated

    base_prices = {
        "Laptop": 999, "Phone": 699, "Tablet": 499, "Headphones": 199, "Smartwatch": 299,
        "Jacket": 89, "Shirt": 39, "Jeans": 59, "Dress": 75, "Sneakers": 110,
        "Organic Milk": 6, "Fresh Bread": 4, "Eggs": 5, "Coffee Beans": 18, "Pasta": 3,
        "Office Chair": 299, "Standing Desk": 499, "Bookshelf": 179, "Sofa": 799, "Lamp": 69,
        "Yoga Mat": 45, "Dumbbells": 120, "Running Shoes": 140, "Bicycle": 399, "Tennis Racket": 85,
    }

    start_date = datetime(2024, 1, 1)
    rows = []
    random.seed(42)

    for i in range(500):
        sale_date = start_date + timedelta(days=random.randint(0, 364))
        region = random.choice(REGIONS)
        category = random.choice(CATEGORIES)
        product = random.choice(PRODUCTS[category])
        rep = random.choice(SALES_REPS)
        units = random.randint(1, 20)
        price = base_prices[product] * random.uniform(0.9, 1.15)
        cost = price * random.uniform(0.55, 0.70)
        revenue = round(price * units, 2)
        cost_total = round(cost * units, 2)
        profit = round(revenue - cost_total, 2)
        rows.append((sale_date.strftime("%Y-%m-%d"), region, category, product,
                     rep, units, round(price, 2), revenue, cost_total, profit))

    cursor.executemany("""
        INSERT INTO sales (sale_date, region, category, product, sales_rep,
                           units_sold, unit_price, revenue, cost, profit)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, rows)

    monthly_targets = [
        ("2024-01", 45000, 15000), ("2024-02", 47000, 16000), ("2024-03", 50000, 17000),
        ("2024-04", 48000, 16500), ("2024-05", 52000, 18000), ("2024-06", 55000, 19000),
        ("2024-07", 53000, 18500), ("2024-08", 56000, 20000), ("2024-09", 58000, 20500),
        ("2024-10", 60000, 21000), ("2024-11", 65000, 23000), ("2024-12", 70000, 25000),
    ]
    cursor.executemany("INSERT OR IGNORE INTO targets VALUES (?, ?, ?)", monthly_targets)
    conn.commit()


def run_sql_queries(conn):
    results = {}

    results["monthly_revenue"] = pd.read_sql_query("""
        SELECT
            strftime('%Y-%m', sale_date) AS month,
            SUM(revenue)                AS total_revenue,
            SUM(profit)                 AS total_profit,
            SUM(units_sold)             AS total_units,
            COUNT(sale_id)              AS total_transactions
        FROM sales
        GROUP BY month
        ORDER BY month
    """, conn)

    results["regional_performance"] = pd.read_sql_query("""
        SELECT
            region,
            SUM(revenue)                            AS total_revenue,
            SUM(profit)                             AS total_profit,
            ROUND(AVG(profit / revenue * 100), 2)   AS avg_margin_pct,
            SUM(units_sold)                         AS total_units
        FROM sales
        GROUP BY region
        ORDER BY total_revenue DESC
    """, conn)

    results["category_performance"] = pd.read_sql_query("""
        SELECT
            category,
            SUM(revenue)                            AS total_revenue,
            SUM(profit)                             AS total_profit,
            ROUND(AVG(profit / revenue * 100), 2)   AS avg_margin_pct,
            COUNT(DISTINCT product)                 AS unique_products
        FROM sales
        GROUP BY category
        ORDER BY total_revenue DESC
    """, conn)

    results["sales_rep_leaderboard"] = pd.read_sql_query("""
        SELECT
            sales_rep,
            SUM(revenue)        AS total_revenue,
            SUM(profit)         AS total_profit,
            SUM(units_sold)     AS total_units,
            COUNT(sale_id)      AS total_transactions,
            ROUND(SUM(revenue) / COUNT(sale_id), 2) AS avg_deal_size
        FROM sales
        GROUP BY sales_rep
        ORDER BY total_revenue DESC
    """, conn)

    results["top_products"] = pd.read_sql_query("""
        SELECT
            product,
            category,
            SUM(revenue)    AS total_revenue,
            SUM(units_sold) AS total_units,
            ROUND(AVG(unit_price), 2) AS avg_price
        FROM sales
        GROUP BY product, category
        ORDER BY total_revenue DESC
        LIMIT 10
    """, conn)

    results["target_vs_actual"] = pd.read_sql_query("""
        SELECT
            t.month,
            t.target_revenue,
            t.target_profit,
            COALESCE(SUM(s.revenue), 0)                                     AS actual_revenue,
            COALESCE(SUM(s.profit), 0)                                      AS actual_profit,
            ROUND((COALESCE(SUM(s.revenue),0) / t.target_revenue)*100, 1)  AS revenue_attainment_pct
        FROM targets t
        LEFT JOIN sales s ON strftime('%Y-%m', s.sale_date) = t.month
        GROUP BY t.month
        ORDER BY t.month
    """, conn)

    return results
