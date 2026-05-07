# Project Overview — Retail Sales KPI Analytics System

## Business Problem

Retail businesses generate large volumes of daily sales transactions across regions, product categories, and sales teams. Without a structured analytics pipeline, leadership cannot track performance against targets, identify underperforming segments, or make data-driven decisions quickly.

This project solves that by building an end-to-end analytics system that ingests raw transactional data, applies SQL-based analysis, calculates business KPIs, and delivers a formatted executive report in Excel — all in under 10 seconds.

## Who This Is For

- Business Analysts who need to demonstrate data pipeline and reporting skills
- Hiring managers evaluating SQL + Python proficiency in a real-world BA context
- Teams wanting a lightweight reporting template they can adapt to their own data

## Real-World Use Case

This is the kind of work done daily at consulting firms and analytics teams:

1. Pull transactional data from a database (replicated here with SQLite)
2. Run standard SQL analyses (regional breakdown, rep performance, category trends)
3. Calculate business KPIs and compare against targets
4. Validate data before distributing reports
5. Deliver a clean, formatted Excel report to stakeholders

## Architecture

```
Raw Data (SQLite DB)
        ↓
   SQL Queries (6 analytical views)
        ↓
   Pandas EDA (growth rates, margins, variance)
        ↓
   Data Validation (null checks, anomaly detection)
        ↓
   Excel Report Generator (7 sheets + charts)
        ↓
   Sales_KPI_Report.xlsx  ←  Ready for stakeholders
```

## KPIs Tracked

| KPI | Description |
|---|---|
| Total Revenue | Sum of all sales revenue for the period |
| Total Profit | Revenue minus cost of goods |
| Profit Margin % | Profit as a percentage of revenue |
| MoM Revenue Growth | Month-over-month revenue change |
| Target Attainment % | Actual revenue vs. monthly sales targets |
| Regional Performance | Revenue and margin by geographic region |
| Category Mix | Revenue contribution by product category |
| Rep Leaderboard | Individual sales rep performance ranking |

## Business Value

- Eliminates manual Excel data pulls — analysis runs in seconds
- Standardized KPI definitions ensure consistent reporting across teams
- Conditional formatting in the report makes target misses immediately visible
- Reusable template — swap in real database credentials to use in production
