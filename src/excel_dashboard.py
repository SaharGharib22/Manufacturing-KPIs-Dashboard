from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference, Series
from openpyxl.styles import PatternFill
from openpyxl.formatting.rule import CellIsRule

def build_dashboard(output_path):
    wb = load_workbook(output_path)

    # ====== داشبورد summary ======
    if "Dashboard" in wb.sheetnames:
        del wb["Dashboard"]
    summary_ws = wb.create_sheet("Dashboard", 0)
    summary_ws["A1"] = "Manufacturing KPI Dashboard"

    dashboard_kpis = [
        ("OEE", "Productivity_KPIs"),
        ("Defect Rate", "Quality_KPIs"),
        ("MTBF", "Maintenance_KPIs"),
        ("Inventory Turnover", "SupplyChain_KPIs"),
        ("Energy Per Unit", "Safety_KPIs"),
        ("Automation Rate", "Automation_KPIs")
    ]

    row = 2
    for kpi_name, sheet_name in dashboard_kpis:
        ws = wb[sheet_name]
        headers = [c.value for c in ws[1]]
        if kpi_name not in headers:
            continue
        col_idx = headers.index(kpi_name) + 1
        values = [ws.cell(r, col_idx).value for r in range(2, ws.max_row+1) if isinstance(ws.cell(r, col_idx).value, (int, float))]
        avg_value = sum(values)/len(values) if values else 0
        summary_ws[f"A{row}"] = kpi_name
        summary_ws[f"B{row}"] = avg_value
        row += 1

    # Conditional formatting برای summary
    green = PatternFill(start_color="C6EFCE", fill_type="solid")
    yellow = PatternFill(start_color="FFEB9C", fill_type="solid")
    red = PatternFill(start_color="FFC7CE", fill_type="solid")

    summary_ws.conditional_formatting.add(
        f"B2:B{row-1}",
        CellIsRule(operator="greaterThan", formula=["0.85"], fill=green)
    )
    summary_ws.conditional_formatting.add(
        f"B2:B{row-1}",
        CellIsRule(operator="between", formula=["0.6", "0.85"], fill=yellow)
    )
    summary_ws.conditional_formatting.add(
        f"B2:B{row-1}",
        CellIsRule(operator="lessThan", formula=["0.6"], fill=red)
    )

    summary_ws.column_dimensions["A"].width = 30
    summary_ws.column_dimensions["B"].width = 15

    # ====== نمودارها برای هر شیت KPI ======
    for sheet_name in wb.sheetnames:
        if sheet_name in ["Dashboard", "RawData", "Executive_Summary"]:
            continue
        ws = wb[sheet_name]

        chart = BarChart()
        chart.title = f"{sheet_name} Bar Chart"
        chart.y_axis.title = "Value"
        chart.x_axis.title = "KPI"
        chart.style = 10

        data = Reference(ws, min_col=2, min_row=1, max_col=ws.max_column, max_row=ws.max_row)
        chart.add_data(data, titles_from_data=True)

        categories = Reference(ws, min_col=1, min_row=2, max_row=ws.max_row)
        chart.set_categories(categories)

        # رنگ هر Bar بر اساس مقدار
        for i, row in enumerate(range(2, ws.max_row+1)):
            for col in range(2, ws.max_column+1):
                cell = ws.cell(row=row, column=col)
                if isinstance(cell.value, (int, float)):
                    if cell.value >= 0.85:
                        cell.fill = green
                    elif cell.value >= 0.6:
                        cell.fill = yellow
                    else:
                        cell.fill = red

        ws.add_chart(chart, "H2")

    wb.save(output_path)
    print("✅ Dashboard with colored KPIs and charts created successfully!")
