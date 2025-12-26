import os
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from src.kpi_calculator import calculate_kpis
from src.utils import convert_numeric
from tkinter import Tk
from tkinter.filedialog import askopenfilename

def create_pdf_report(kpi_df, output_pdf):
    from matplotlib.backends.backend_pdf import PdfPages
    import matplotlib.pyplot as plt
    import os

    os.makedirs("outputs", exist_ok=True)

    KPI_GROUPS = {
        "Productivity": ['OEE', 'Machine Utilization', 'Throughput', 'Cycle Time', 'Takt Time', 'Labor Productivity'],
        "Quality": ['First Pass Yield', 'Defect Rate', 'PPM', 'Scrap Rate', 'Rework Rate', 'Cost of Poor Quality'],
        "Maintenance": ['MTBF', 'MTTR', 'Downtime Percentage', 'Planned vs Unplanned'],
        "Cost": ['Manufacturing Cost Per Unit', 'Material Yield Variance', 'Energy Cost Per Unit',
                 'Overtime Cost Ratio', 'Inventory Carrying Cost'],
        "Supply Chain": ['On Time Delivery', 'Inventory Turnover', 'Days of Inventory on Hand',
                         'Stockout Rate', 'Supplier Defect Rate'],
        "Safety": ['LTIFR', 'Incident Rate', 'Energy Per Unit',
                   'Carbon Emission Per Unit', 'Recycling Rate'],
        "Automation": ['Automation Rate', 'Manual Intervention Frequency',
                       'Data Availability Rate', 'Model Accuracy', 'Process Stability Index']
    }

    with PdfPages(output_pdf) as pdf:
        # صفحه عنوان
        plt.figure(figsize=(8, 6))
        plt.text(0.5, 0.5, "Manufacturing KPI Report", fontsize=24, ha='center')
        plt.axis('off')
        pdf.savefig()
        plt.close()

        for group, cols in KPI_GROUPS.items():
            valid_cols = [c for c in cols if c in kpi_df.columns]
            if not valid_cols:
                continue

            values = kpi_df[valid_cols].mean()
            values = values[values > 0]  # برای Pie

            # Bar chart
            plt.figure(figsize=(10, 6))
            values.plot(kind='bar')
            plt.title(f"{group} KPIs – Average Values")
            plt.ylabel("Value")
            plt.xticks(rotation=45, ha='right')
            plt.tight_layout()
            pdf.savefig()
            plt.close()

            # Pie chart
            if len(values) > 1:
                plt.figure(figsize=(8, 6))
                values.plot(kind='pie', autopct='%1.1f%%', startangle=140)
                plt.title(f"{group} KPI Distribution")
                plt.ylabel("")
                plt.tight_layout()
                pdf.savefig()
                plt.close()

    print(f"✅ PDF report created successfully: {output_pdf}")



