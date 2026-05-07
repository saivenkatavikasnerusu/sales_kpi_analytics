"""
Retail Sales KPI Analytics System
----------------------------------
Entry point: sets up the database, runs SQL analysis, performs EDA,
validates data, and generates a formatted Excel report.
"""

import os
from database import setup_database, insert_sample_data, run_sql_queries
from analysis import perform_eda, calculate_kpis, validate_data
from report_generator import generate_excel_report


def main():
    print("=" * 55)
    print("  RETAIL SALES KPI ANALYTICS SYSTEM")
    print("=" * 55)

    db_path = "sales_data.db"
    output_path = "Sales_KPI_Report.xlsx"

    print("\n[1/4] Setting up SQLite database and loading data...")
    conn = setup_database(db_path)
    insert_sample_data(conn)
    print(f"      Database ready → {db_path}")

    print("\n[2/4] Running SQL queries for analysis...")
    results = run_sql_queries(conn)
    for query_name in results:
        print(f"      {query_name}: {len(results[query_name])} rows returned")

    print("\n[3/4] Performing EDA and calculating KPIs...")
    results = perform_eda(results)
    kpis = calculate_kpis(results)

    print("\n      --- KEY PERFORMANCE INDICATORS ---")
    print(f"      Total Revenue          : ${kpis['total_revenue']:>12,.2f}")
    print(f"      Total Profit           : ${kpis['total_profit']:>12,.2f}")
    print(f"      Profit Margin          : {kpis['overall_profit_margin_pct']:>11.2f}%")
    print(f"      Units Sold             : {kpis['total_units_sold']:>12,}")
    print(f"      Best Month             : {kpis['best_month']}")
    print(f"      Avg Target Attainment  : {kpis['avg_revenue_attainment_pct']:>11.1f}%")
    print(f"      Top Region             : {kpis['top_region']}")
    print(f"      Top Sales Rep          : {kpis['top_sales_rep']}")

    print("\n      --- DATA VALIDATION ---")
    issues = validate_data(results)
    for issue in issues:
        print(f"      {issue}")

    print("\n[4/4] Generating Excel report...")
    generate_excel_report(kpis, results, output_path)

    conn.close()
    print("\n" + "=" * 55)
    print("  ANALYSIS COMPLETE")
    print(f"  Report : {os.path.abspath(output_path)}")
    print(f"  Database: {os.path.abspath(db_path)}")
    print("=" * 55)


if __name__ == "__main__":
    main()
