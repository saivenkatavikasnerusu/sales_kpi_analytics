# Retail Sales KPI Analytics System

A Python-based business analytics system that uses SQL, Pandas, and Excel automation to analyze retail sales data, track KPIs, and generate executive-ready reports — built to demonstrate core Business Analyst skills.

## Quick Start

```bash
# Install dependencies
pip install pandas openpyxl

# Run the system
python main.py
```

## What It Does

- Loads 500 realistic sales transactions into a local SQLite database
- Runs 6 SQL queries covering monthly trends, regional breakdown, category performance, sales rep leaderboard, top products, and target vs. actual
- Performs EDA with Pandas — MoM growth, profit margins, variance analysis
- Validates data quality and flags anomalies
- Generates a multi-sheet, formatted Excel report with charts and conditional formatting

## Output Files

| File | Description |
|---|---|
| `sales_data.db` | SQLite database with all sales data |
| `Sales_KPI_Report.xlsx` | 7-sheet formatted Excel report |

## Project Structure

```
project1_sales_kpi_analytics/
├── main.py               # Entry point — orchestrates the full pipeline
├── database.py           # SQLite setup, sample data, SQL queries
├── analysis.py           # EDA, KPI calculations, data validation
├── report_generator.py   # Excel report builder (openpyxl)
├── README.md
├── OVERVIEW.md
├── CODE_EXPLANATION.md
├── EXECUTION_GUIDE.md
└── PROJECT_DOC.md
```

## Skills Demonstrated

`SQL` `Python (Pandas)` `Excel Automation` `KPI Tracking` `Data Validation` `EDA` `Business Reporting` `Data Visualization`

## Requirements

- Python 3.8+
- `pandas`
- `openpyxl`
