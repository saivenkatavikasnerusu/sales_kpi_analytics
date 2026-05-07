import pandas as pd


def perform_eda(results: dict) -> dict:
    monthly = results["monthly_revenue"]
    monthly["month"] = pd.to_datetime(monthly["month"])
    monthly = monthly.sort_values("month")

    monthly["revenue_mom_growth"] = monthly["total_revenue"].pct_change() * 100
    monthly["profit_mom_growth"] = monthly["total_profit"].pct_change() * 100
    monthly["profit_margin_pct"] = (monthly["total_profit"] / monthly["total_revenue"]) * 100

    results["monthly_revenue"] = monthly
    return results


def calculate_kpis(results: dict) -> dict:
    monthly = results["monthly_revenue"]
    target_vs_actual = results["target_vs_actual"]
    regional = results["regional_performance"]
    category = results["category_performance"]
    reps = results["sales_rep_leaderboard"]

    total_revenue = monthly["total_revenue"].sum()
    total_profit = monthly["total_profit"].sum()
    total_units = monthly["total_units"].sum()
    overall_margin = (total_profit / total_revenue) * 100

    best_month_row = monthly.loc[monthly["total_revenue"].idxmax()]
    worst_month_row = monthly.loc[monthly["total_revenue"].idxmin()]

    avg_revenue_attainment = target_vs_actual["revenue_attainment_pct"].mean()
    months_target_met = (target_vs_actual["revenue_attainment_pct"] >= 100).sum()

    top_region = regional.iloc[0]["region"]
    top_region_revenue = regional.iloc[0]["total_revenue"]

    top_category = category.iloc[0]["category"]
    top_rep = reps.iloc[0]["sales_rep"]
    top_rep_revenue = reps.iloc[0]["total_revenue"]

    avg_monthly_growth = monthly["revenue_mom_growth"].mean(skipna=True)

    kpis = {
        "total_revenue": round(total_revenue, 2),
        "total_profit": round(total_profit, 2),
        "total_units_sold": int(total_units),
        "overall_profit_margin_pct": round(overall_margin, 2),
        "best_month": str(best_month_row["month"].strftime("%B %Y")),
        "best_month_revenue": round(best_month_row["total_revenue"], 2),
        "worst_month": str(worst_month_row["month"].strftime("%B %Y")),
        "worst_month_revenue": round(worst_month_row["total_revenue"], 2),
        "avg_revenue_attainment_pct": round(avg_revenue_attainment, 1),
        "months_target_met": int(months_target_met),
        "top_region": top_region,
        "top_region_revenue": round(top_region_revenue, 2),
        "top_category": top_category,
        "top_sales_rep": top_rep,
        "top_rep_revenue": round(top_rep_revenue, 2),
        "avg_monthly_revenue_growth_pct": round(avg_monthly_growth, 2),
    }

    return kpis


def validate_data(results: dict) -> list:
    issues = []
    monthly = results["monthly_revenue"]

    null_counts = monthly.isnull().sum()
    if null_counts.any():
        issues.append(f"Null values detected in monthly data: {null_counts[null_counts > 0].to_dict()}")

    neg_revenue = monthly[monthly["total_revenue"] < 0]
    if not neg_revenue.empty:
        issues.append(f"Negative revenue found in {len(neg_revenue)} months — investigate source data.")

    if monthly["total_revenue"].std() / monthly["total_revenue"].mean() > 1.5:
        issues.append("High variance in monthly revenue — possible data anomaly or seasonality spike.")

    if not issues:
        issues.append("Data validation passed — no anomalies detected.")

    return issues
