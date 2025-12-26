import pandas as pd
from src.kpi_calculator import calculate_kpis
from src.utils import convert_numeric
from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.chart import BarChart, Reference, PieChart
from src.pdf_report import create_pdf_report


def add_bar_chart(ws, title, min_col, max_col, min_row, max_row, pos):
    chart = BarChart()
    chart.type = "col"
    chart.title = title
    chart.y_axis.title = "Value"
    chart.x_axis.title = "KPI"
    data = Reference(ws, min_col=min_col, max_col=max_col, min_row=min_row, max_row=max_row)
    categories = Reference(ws, min_col=1, min_row=min_row + 1, max_row=max_row)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)
    ws.add_chart(chart, pos)


def add_pie_chart(ws, title, min_col, max_col, min_row, max_row, pos):
    chart = PieChart()
    chart.title = title
    data = Reference(ws, min_col=min_col, max_col=max_col, min_row=min_row, max_row=max_row)
    labels = Reference(ws, min_col=1, min_row=min_row + 1, max_row=max_row)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(labels)
    ws.add_chart(chart, pos)


def build_dashboard(output_path, kpi_df):
    wb = load_workbook(output_path)
    if "Dashboard" not in wb.sheetnames:
        ws_dash = wb.create_sheet("Dashboard")
    else:
        ws_dash = wb["Dashboard"]

    # KPI Cards (Top 6 KPI averages)
    top_kpis = kpi_df.mean().sort_values(ascending=False).head(6)
    ws_dash.append(["KPI", "Average"])
    for i, (kpi, val) in enumerate(top_kpis.items(), start=2):
        ws_dash.append([kpi, val])
        fill_color = "C6EFCE" if val > 0.8 else ("FFEB9C" if val > 0.5 else "FFC7CE")
        ws_dash[f"B{i}"].fill = PatternFill(start_color=fill_color, end_color=fill_color, fill_type="solid")
        ws_dash[f"A{i}"].alignment = Alignment(horizontal="center")
        ws_dash[f"B{i}"].alignment = Alignment(horizontal="center")
        ws_dash[f"A{i}"].font = Font(bold=True)
        ws_dash[f"B{i}"].font = Font(bold=True)

    # Example: Pie chart for Cost KPIs
    cost_cols = [col for col in kpi_df.columns if "Cost" in col]
    if cost_cols:
        start_row = ws_dash.max_row + 2
        ws_dash.append(["Cost KPI", "Value"])
        for col in cost_cols:
            ws_dash.append([col, kpi_df[col].mean()])
        add_pie_chart(ws_dash, "Cost KPI Distribution", 2, 2, start_row, ws_dash.max_row, "D2")

    # Example: Bar chart for top 6 KPIs
    start_row = ws_dash.max_row + 2
    ws_dash.append(["KPI", "Average"])
    for kpi, val in top_kpis.items():
        ws_dash.append([kpi, val])
    add_bar_chart(ws_dash, "Top KPIs Overview", 2, 2, start_row, ws_dash.max_row, "D15")

    wb.save(output_path)


def main():
    input_path = "data/manufacturing_input.xlsx"
    output_path = "outputs/manufacturing_kpis.xlsx"

    # خواندن داده‌ها
    df = pd.read_excel(input_path, sheet_name="RawData")
    df = convert_numeric(df)

    # محاسبه KPIها
    kpi_df = calculate_kpis(df)

    # ذخیره raw data و KPIها
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="RawData", index=False)
        kpi_df.to_excel(writer, sheet_name="KPIs", index=False)

    # تنظیم خودکار عرض ستون‌ها
    from openpyxl import load_workbook
    wb = load_workbook(output_path)
    for ws in wb.worksheets:
        for col in ws.columns:
            max_length = max(len(str(cell.value)) if cell.value else 0 for cell in col)
            ws.column_dimensions[col[0].column_letter].width = max_length + 2
    wb.save(output_path)

    # ایجاد داشبورد با نمودارها
    build_dashboard(output_path, kpi_df)

    # ایجاد PDF
    create_pdf_report(kpi_df, output_pdf="outputs/manufacturing_kpis_report.pdf")

    print("✅ KPI Excel with Dashboard and PDF report created successfully!")


if __name__ == "__main__":
    main()
