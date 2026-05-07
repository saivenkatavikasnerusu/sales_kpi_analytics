import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, LineChart, Reference
import pandas as pd
from datetime import datetime


DARK_BLUE = "1F3864"
ACCENT_BLUE = "2E75B6"
LIGHT_BLUE = "D6E4F0"
GREEN = "70AD47"
ORANGE = "ED7D31"
RED = "FF0000"
WHITE = "FFFFFF"
LIGHT_GRAY = "F2F2F2"


def _header_style(cell, bg=DARK_BLUE, font_color=WHITE, bold=True, size=11):
    cell.font = Font(bold=bold, color=font_color, size=size)
    cell.fill = PatternFill("solid", fgColor=bg)
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def _border(cell):
    thin = Side(style="thin", color="CCCCCC")
    cell.border = Border(left=thin, right=thin, top=thin, bottom=thin)


def _auto_width(ws, min_w=10, max_w=40):
    for col in ws.columns:
        width = min_w
        for cell in col:
            try:
                width = max(width, len(str(cell.value or "")) + 4)
            except Exception:
                pass
        ws.column_dimensions[get_column_letter(col[0].column)].width = min(width, max_w)


def _write_df(ws, df, start_row=1, start_col=1, header_bg=ACCENT_BLUE):
    for ci, col_name in enumerate(df.columns, start=start_col):
        cell = ws.cell(row=start_row, column=ci, value=str(col_name).replace("_", " ").title())
        _header_style(cell, bg=header_bg)
        _border(cell)

    for ri, row in enumerate(df.itertuples(index=False), start=start_row + 1):
        fill = PatternFill("solid", fgColor=LIGHT_GRAY if ri % 2 == 0 else WHITE)
        for ci, value in enumerate(row, start=start_col):
            cell = ws.cell(row=ri, column=ci, value=value)
            cell.fill = fill
            cell.alignment = Alignment(horizontal="center", vertical="center")
            _border(cell)

    return start_row + 1 + len(df)


def generate_excel_report(kpis: dict, results: dict, output_path="Sales_KPI_Report.xlsx"):
    wb = openpyxl.Workbook()

    # ── Sheet 1: Executive Summary ──────────────────────────────────────────
    ws_exec = wb.active
    ws_exec.title = "Executive Summary"
    ws_exec.sheet_view.showGridLines = False

    ws_exec.merge_cells("A1:F1")
    title_cell = ws_exec["A1"]
    title_cell.value = "RETAIL SALES KPI REPORT — 2024"
    title_cell.font = Font(bold=True, size=16, color=WHITE)
    title_cell.fill = PatternFill("solid", fgColor=DARK_BLUE)
    title_cell.alignment = Alignment(horizontal="center", vertical="center")
    ws_exec.row_dimensions[1].height = 35

    ws_exec.merge_cells("A2:F2")
    sub = ws_exec["A2"]
    sub.value = f"Generated on {datetime.now().strftime('%B %d, %Y')}  |  Business Analytics Division"
    sub.font = Font(italic=True, size=10, color="555555")
    sub.alignment = Alignment(horizontal="center")

    kpi_blocks = [
        ("Total Revenue", f"${kpis['total_revenue']:,.2f}", ACCENT_BLUE),
        ("Total Profit", f"${kpis['total_profit']:,.2f}", GREEN),
        ("Profit Margin", f"{kpis['overall_profit_margin_pct']}%", ORANGE),
        ("Units Sold", f"{kpis['total_units_sold']:,}", DARK_BLUE),
        ("Target Attainment", f"{kpis['avg_revenue_attainment_pct']}%", ACCENT_BLUE),
        ("Targets Met", f"{kpis['months_target_met']} / 12 months", GREEN),
    ]

    ws_exec.row_dimensions[4].height = 20
    ws_exec.row_dimensions[5].height = 50
    ws_exec.row_dimensions[6].height = 25

    for col_idx, (label, value, color) in enumerate(kpi_blocks, start=1):
        lc = ws_exec.cell(row=4, column=col_idx, value=label)
        lc.font = Font(bold=True, size=9, color=WHITE)
        lc.fill = PatternFill("solid", fgColor=color)
        lc.alignment = Alignment(horizontal="center", vertical="center")

        vc = ws_exec.cell(row=5, column=col_idx, value=value)
        vc.font = Font(bold=True, size=14, color=color)
        vc.alignment = Alignment(horizontal="center", vertical="center")
        _border(vc)

    insight_rows = [
        ("Best Month", kpis["best_month"], f"${kpis['best_month_revenue']:,.2f}"),
        ("Worst Month", kpis["worst_month"], f"${kpis['worst_month_revenue']:,.2f}"),
        ("Top Region", kpis["top_region"], f"${kpis['top_region_revenue']:,.2f}"),
        ("Top Category", kpis["top_category"], "—"),
        ("Top Sales Rep", kpis["top_sales_rep"], f"${kpis['top_rep_revenue']:,.2f}"),
        ("Avg Monthly Growth", "MoM Revenue", f"{kpis['avg_monthly_revenue_growth_pct']}%"),
    ]

    ws_exec.cell(row=8, column=1, value="Key Business Insights").font = Font(bold=True, size=12, color=DARK_BLUE)

    for r, (metric, label, value) in enumerate(insight_rows, start=9):
        ws_exec.cell(row=r, column=1, value=metric).font = Font(bold=True, size=10)
        ws_exec.cell(row=r, column=2, value=label)
        vc = ws_exec.cell(row=r, column=3, value=value)
        vc.font = Font(bold=True, color=ACCENT_BLUE)

    _auto_width(ws_exec)

    # ── Sheet 2: Monthly Revenue ─────────────────────────────────────────────
    ws_monthly = wb.create_sheet("Monthly Revenue")
    ws_monthly.sheet_view.showGridLines = False

    monthly_df = results["monthly_revenue"].copy()
    monthly_df["month"] = monthly_df["month"].dt.strftime("%b %Y")
    display_cols = ["month", "total_revenue", "total_profit", "total_units",
                    "total_transactions", "profit_margin_pct", "revenue_mom_growth"]
    end_row = _write_df(ws_monthly, monthly_df[display_cols], start_row=2)

    chart = BarChart()
    chart.type = "col"
    chart.title = "Monthly Revenue vs Profit"
    chart.y_axis.title = "Amount ($)"
    chart.x_axis.title = "Month"
    data = Reference(ws_monthly, min_col=2, max_col=3, min_row=2, max_row=end_row - 1)
    cats = Reference(ws_monthly, min_col=1, min_row=3, max_row=end_row - 1)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)
    chart.shape = 4
    chart.width = 22
    chart.height = 14
    ws_monthly.add_chart(chart, f"A{end_row + 2}")
    _auto_width(ws_monthly)

    # ── Sheet 3: Regional Performance ───────────────────────────────────────
    ws_region = wb.create_sheet("Regional Performance")
    ws_region.sheet_view.showGridLines = False
    _write_df(ws_region, results["regional_performance"], start_row=2)
    _auto_width(ws_region)

    # ── Sheet 4: Category Performance ───────────────────────────────────────
    ws_cat = wb.create_sheet("Category Performance")
    ws_cat.sheet_view.showGridLines = False
    _write_df(ws_cat, results["category_performance"], start_row=2)
    _auto_width(ws_cat)

    # ── Sheet 5: Sales Rep Leaderboard ──────────────────────────────────────
    ws_rep = wb.create_sheet("Sales Rep Leaderboard")
    ws_rep.sheet_view.showGridLines = False
    _write_df(ws_rep, results["sales_rep_leaderboard"], start_row=2, header_bg=GREEN)
    _auto_width(ws_rep)

    # ── Sheet 6: Top Products ───────────────────────────────────────────────
    ws_prod = wb.create_sheet("Top Products")
    ws_prod.sheet_view.showGridLines = False
    _write_df(ws_prod, results["top_products"], start_row=2)
    _auto_width(ws_prod)

    # ── Sheet 7: Target vs Actual ────────────────────────────────────────────
    ws_target = wb.create_sheet("Target vs Actual")
    ws_target.sheet_view.showGridLines = False
    end_row2 = _write_df(ws_target, results["target_vs_actual"], start_row=2, header_bg=ORANGE)

    for row in range(3, end_row2):
        cell = ws_target.cell(row=row, column=6)
        val = cell.value
        if isinstance(val, (int, float)):
            if val >= 100:
                cell.font = Font(bold=True, color="00B050")
            else:
                cell.font = Font(bold=True, color=RED)

    _auto_width(ws_target)

    wb.save(output_path)
    print(f"  Excel report saved → {output_path}")
    return output_path
