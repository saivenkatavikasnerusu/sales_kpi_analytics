# Project Documentation — Retail Sales KPI Analytics System

## 1. Project Summary

**Project Name:** Retail Sales KPI Analytics System
**Category:** Business Intelligence / Reporting Automation
**Technology Stack:** Python, SQLite, SQL, Pandas, openpyxl
**Duration to Build:** 1–2 days
**Output:** Automated Excel KPI report with 7 analytical sheets

---

## 2. Business Context

This project simulates the core analytics workflow of a Business Analyst at a retail consulting firm:

- Stakeholders request weekly/monthly performance reports
- Data lives in a relational database
- Reports must track KPIs against targets and be ready for leadership review
- Turnaround time is critical — manual Excel work is too slow and error-prone

This system automates that end-to-end pipeline.

---

## 3. Functional Requirements

| Requirement | Implementation |
|---|---|
| Load and store transactional sales data | SQLite database with `sales` and `targets` tables |
| Analyze revenue and profit by time, region, category | 6 SQL queries returning structured results |
| Track performance vs. monthly targets | LEFT JOIN between targets and actuals |
| Calculate business KPIs | Pandas aggregations in `analysis.py` |
| Validate data quality before reporting | Three-layer validation in `validate_data()` |
| Deliver formatted stakeholder report | 7-sheet Excel file with charts and conditional formatting |

---

## 4. Data Dictionary

### Sales Table

| Field | Type | Business Meaning |
|---|---|---|
| sale_date | DATE | When the transaction occurred |
| region | VARCHAR | Geographic territory (North/South/East/West) |
| category | VARCHAR | Product group |
| product | VARCHAR | Specific item sold |
| sales_rep | VARCHAR | Employee responsible for sale |
| units_sold | INT | Quantity of items in transaction |
| unit_price | DECIMAL | Selling price per unit |
| revenue | DECIMAL | Total transaction value |
| cost | DECIMAL | Cost of goods for this transaction |
| profit | DECIMAL | Gross profit (revenue − cost) |

### Targets Table

| Field | Business Meaning |
|---|---|
| month | Reference period (YYYY-MM) |
| target_revenue | Revenue goal set by leadership |
| target_profit | Profit goal set by leadership |

---

## 5. KPI Definitions

| KPI | Formula | Business Interpretation |
|---|---|---|
| Total Revenue | SUM(revenue) | Top-line sales performance |
| Total Profit | SUM(profit) | Bottom-line profitability |
| Profit Margin % | (profit / revenue) × 100 | Efficiency of converting sales to profit |
| MoM Growth % | (current − prior) / prior × 100 | Monthly business momentum |
| Target Attainment % | (actual / target) × 100 | Performance against sales targets |
| Avg Deal Size | revenue / transactions | Quality of individual sales opportunities |

---

## 6. Data Flow Diagram

```
[SQLite Database]
        |
        | run_sql_queries()
        ↓
[6 Pandas DataFrames]
        |
        | perform_eda()
        ↓
[Enriched DataFrames]  ←→  [KPI Dictionary]
        |                         |
        |    calculate_kpis()     |
        ↓                         ↓
[validate_data()]       [generate_excel_report()]
        |                         |
        ↓                         ↓
[Console QA log]      [Sales_KPI_Report.xlsx]
```

---

## 7. SQL Analysis Descriptions

### Monthly Revenue Trend
Groups all transactions by calendar month to produce a revenue timeline. Enables trend analysis and MoM comparison.

### Regional Performance
Aggregates revenue and profit at the region level. The margin percentage (`profit / revenue * 100`) identifies which regions are most profitable, not just highest-revenue.

### Category Performance
Shows which product categories drive the most revenue and margin. Informs inventory and pricing strategy.

### Sales Rep Leaderboard
Ranks sales representatives by total revenue, with average deal size as a secondary quality metric. Useful for compensation planning and coaching decisions.

### Top 10 Products
Identifies the highest revenue-generating individual products. Feeds into purchasing, marketing, and promotional planning.

### Target vs Actual
The most executive-critical view: compares actual monthly performance against pre-set targets. Revenue attainment percentage determines whether a month is colored green (met) or red (missed) in the report.

---

## 8. Limitations and Future Improvements

| Limitation | Suggested Improvement |
|---|---|
| Uses synthetic data | Connect to PostgreSQL or SQL Server with real data |
| Static report (no interactivity) | Add Tableau or Power BI integration |
| No email delivery | Add `smtplib` to auto-email reports to stakeholders |
| No forecasting | Add linear regression for next-month revenue projection |
| No web UI | Build a Streamlit dashboard for browser-based access |

---

## 9. Skills This Project Demonstrates

| Skill | Evidence in Project |
|---|---|
| SQL Analysis | 6 complex queries with JOINs, GROUP BY, CASE, COALESCE |
| Python (Pandas) | EDA, pct_change, aggregations, idxmax/idxmin |
| Data Validation | Null checks, range checks, variance checks |
| Excel Automation | openpyxl — multi-sheet reports, charts, conditional formatting |
| KPI Definition | Documented metric definitions in DATA DICTIONARY |
| Business Reporting | Executive Summary sheet with decision-ready insights |
| Database Design | Normalized two-table schema with proper data types |
| Agile Thinking | Modular design — each file = one responsibility |

---

## 10. How to Present This in Interviews

**What to say:**
> "I built a retail sales analytics pipeline in Python that queries a relational database using SQL, performs exploratory data analysis with Pandas, validates data quality, and automatically generates a formatted multi-sheet Excel KPI report for stakeholders. It tracks six key business metrics including target attainment and profit margins across regions, product categories, and sales reps."

**What to highlight:**
- The SQL queries replicate real-world BA reporting patterns (target vs. actual, rep leaderboards)
- Data validation before reporting is a real compliance and accuracy requirement
- The Excel output is something a non-technical stakeholder can open and use immediately
- The modular Python structure follows software engineering best practices
