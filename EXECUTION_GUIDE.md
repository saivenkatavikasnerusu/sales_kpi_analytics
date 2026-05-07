# Execution Guide — Retail Sales KPI Analytics System

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

Check your Python version:
```bash
python --version
```

---

## Step 1: Install Dependencies

```bash
pip install pandas openpyxl
```

No other external libraries are required. SQLite is built into Python.

---

## Step 2: Run the Project

Navigate to the project folder and run:

```bash
cd project1_sales_kpi_analytics
python main.py
```

---

## Expected Console Output

```
=======================================================
  RETAIL SALES KPI ANALYTICS SYSTEM
=======================================================

[1/4] Setting up SQLite database and loading data...
      Database ready → sales_data.db

[2/4] Running SQL queries for analysis...
      monthly_revenue: 12 rows returned
      regional_performance: 4 rows returned
      category_performance: 5 rows returned
      sales_rep_leaderboard: 5 rows returned
      top_products: 10 rows returned
      target_vs_actual: 12 rows returned

[3/4] Performing EDA and calculating KPIs...

      --- KEY PERFORMANCE INDICATORS ---
      Total Revenue          :  $XXX,XXX.XX
      Total Profit           :  $XXX,XXX.XX
      Profit Margin          :         XX.XX%
      Units Sold             :       X,XXX
      Best Month             : December 2024
      Avg Target Attainment  :         XX.X%
      Top Region             : North
      Top Sales Rep          : Alice Chen

      --- DATA VALIDATION ---
      Data validation passed — no anomalies detected.

[4/4] Generating Excel report...
      Excel report saved → Sales_KPI_Report.xlsx

=======================================================
  ANALYSIS COMPLETE
  Report  : C:\...\Sales_KPI_Report.xlsx
  Database: C:\...\sales_data.db
=======================================================
```

---

## Output Files

| File | Location | Description |
|---|---|---|
| `sales_data.db` | Project root | SQLite database with 500 sales transactions |
| `Sales_KPI_Report.xlsx` | Project root | 7-sheet formatted Excel report |

---

## Excel Report Sheets

Open `Sales_KPI_Report.xlsx` in Excel or Google Sheets:

| Sheet | Contents |
|---|---|
| Executive Summary | KPI cards, key insights overview |
| Monthly Revenue | Month-by-month revenue, profit, growth + bar chart |
| Regional Performance | Revenue and margin by region |
| Category Performance | Revenue by product category |
| Sales Rep Leaderboard | Individual rep rankings and metrics |
| Top Products | Top 10 revenue-generating products |
| Target vs Actual | Monthly target attainment with green/red highlighting |

---

## Re-Running the Project

The database uses a guard check — re-running `main.py` will not duplicate data. It will:
- Skip seeding (data already exists)
- Re-run all SQL queries on existing data
- Overwrite the Excel report with refreshed output

To start fresh with a new dataset:
```bash
# Delete the database file and re-run
del sales_data.db   # Windows
python main.py
```

---

## Adapting to Real Data

To connect to a real database instead of SQLite:

1. Replace the `sqlite3` connection in `database.py` with your database driver (e.g., `pyodbc` for SQL Server, `psycopg2` for PostgreSQL)
2. Keep the SQL queries as-is — standard SQL works across databases
3. Remove the `insert_sample_data()` call in `main.py`

---

## Troubleshooting

| Issue | Solution |
|---|---|
| `ModuleNotFoundError: openpyxl` | Run `pip install openpyxl` |
| `ModuleNotFoundError: pandas` | Run `pip install pandas` |
| Report not opening | Ensure Excel or LibreOffice is installed |
| Empty report | Delete `sales_data.db` and re-run to regenerate data |
