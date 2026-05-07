# Code Explanation — Retail Sales KPI Analytics System

## File Structure Overview

```
main.py             → Orchestrator: calls all modules in order
database.py         → Data layer: SQLite setup, seed data, SQL queries
analysis.py         → Analytics layer: EDA, KPI calculations, validation
report_generator.py → Presentation layer: Excel report builder
```

---

## database.py

### `setup_database(db_path)`
Creates a SQLite database with two tables:

**`sales` table** — core transactional data:
| Column | Type | Purpose |
|---|---|---|
| sale_id | INTEGER PK | Unique transaction identifier |
| sale_date | TEXT | Date of sale (YYYY-MM-DD) |
| region | TEXT | Geographic region |
| category | TEXT | Product category |
| product | TEXT | Product name |
| sales_rep | TEXT | Assigned sales representative |
| units_sold | INTEGER | Quantity sold |
| unit_price | REAL | Price per unit |
| revenue | REAL | Gross revenue (price × units) |
| cost | REAL | Cost of goods sold |
| profit | REAL | Net profit (revenue − cost) |

**`targets` table** — monthly sales targets:
| Column | Purpose |
|---|---|
| month | YYYY-MM format key |
| target_revenue | Monthly revenue goal |
| target_profit | Monthly profit goal |

### `insert_sample_data(conn)`
Generates 500 realistic transactions with randomized but realistic pricing:
- Uses `random.seed(42)` for reproducible results
- Prices vary ±15% around base prices to simulate real-world fluctuation
- Costs are 55–70% of price to produce realistic profit margins
- Guard check: `SELECT COUNT(*)` prevents duplicate seeding on re-runs

### SQL Queries in `run_sql_queries(conn)`

**1. Monthly Revenue** — Aggregates revenue, profit, units, and transaction count by month using `strftime('%Y-%m', sale_date)`.

**2. Regional Performance** — Groups by region, calculates average margin using `AVG(profit / revenue * 100)`.

**3. Category Performance** — Groups by category, counts distinct products using `COUNT(DISTINCT product)`.

**4. Sales Rep Leaderboard** — Adds average deal size: `SUM(revenue) / COUNT(sale_id)`.

**5. Top Products** — Limits to 10 rows with `LIMIT 10`, ordered by total revenue.

**6. Target vs Actual** — `LEFT JOIN` between targets and sales ensures all 12 months appear even if no sales data exists for that month. `COALESCE` handles NULL values.

---

## analysis.py

### `perform_eda(results)`
Enhances the monthly DataFrame with calculated columns:
- **`revenue_mom_growth`** — `pct_change() * 100` gives month-over-month percentage growth
- **`profit_mom_growth`** — Same calculation applied to profit
- **`profit_margin_pct`** — `(profit / revenue) * 100` gives margin for each month

The function converts the `month` column to `datetime` for proper sorting.

### `calculate_kpis(results)`
Aggregates all DataFrames into a single KPI dictionary:
- `idxmax()` and `idxmin()` find the best and worst performing months
- `pct_change(skipna=True)` skips the first NaN in MoM growth before averaging

Returns a flat dictionary — easy to pass to any reporting module.

### `validate_data(results)`
Three data quality checks:
1. **Null check** — `isnull().sum()` per column
2. **Negative revenue** — Flags rows where `total_revenue < 0`
3. **High variance** — Coefficient of variation (`std / mean > 1.5`) detects anomaly spikes

Returns a list of issue strings — or a passing message if data is clean.

---

## report_generator.py

### Style Helpers
- **`_header_style(cell)`** — Applies font, fill, and alignment to header cells
- **`_border(cell)`** — Adds thin gray borders to all cells
- **`_auto_width(ws)`** — Calculates column widths based on content length
- **`_write_df(ws, df)`** — Generic DataFrame-to-worksheet writer with alternating row shading

### `generate_excel_report(kpis, results, output_path)`

**Sheet 1 — Executive Summary:**
- Merged title row with dark blue background
- Six KPI blocks (Revenue, Profit, Margin, Units, Attainment, Targets Met)
- Key insights table (best month, worst month, top region, top rep)

**Sheet 2 — Monthly Revenue:**
- Full monthly breakdown table
- Clustered BarChart comparing Revenue vs Profit across months

**Sheets 3–6 — Performance breakdowns:**
- Regional, Category, Sales Rep, Top Products — each in its own formatted sheet

**Sheet 7 — Target vs Actual:**
- Revenue attainment column uses conditional formatting:
  - Green font = target met (≥ 100%)
  - Red font = target missed (< 100%)

---

## main.py

Orchestrates all four modules in sequence, printing progress to console:
1. Database setup and seeding
2. SQL query execution with row count logging
3. EDA, KPI calculation, data validation with inline console print
4. Excel report generation

The `if __name__ == "__main__"` guard ensures the pipeline only runs when called directly, not when imported.
