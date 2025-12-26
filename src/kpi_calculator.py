
from src.kpi_functions import *
from src.utils import validate_columns


import pandas as pd
from src.kpi_functions import *

KPI_MAP = {
    "OEE": lambda d: oee(d.run_time, d.planned_production_time, d.ideal_cycle_time, d.total_units, d.good_units),
    "Machine Utilization": lambda d: machine_utilization(d.run_time, d.available_time),
    "Throughput": lambda d: throughput(d.total_units, d.time_period_hours),
    "Cycle Time": lambda d: cycle_time(d.total_time, d.total_units),
    "Takt Time": lambda d: takt_time(d.available_time, d.customer_demand),
    "Labor Productivity": lambda d: labor_productivity(d.total_units, d.labor_hours),
    "First Pass Yield": lambda d: first_pass_yield(d.good_units_first_time, d.total_units),
    "Defect Rate": lambda d: defect_rate(d.defective_units, d.total_units),
    "PPM": lambda d: ppm(d.defective_units, d.total_units),
    "Scrap Rate": lambda d: scrap_rate(d.scrap_units, d.total_units),
    "Rework Rate": lambda d: rework_rate(d.rework_units, d.total_units),
    "Cost of Poor Quality": lambda d: cost_of_poor_quality(d.scrap_cost, d.rework_cost, d.warranty_cost, d.return_cost),
    "MTBF": lambda d: mtbf(d.total_operating_time, d.number_of_failures),
    "MTTR": lambda d: mttr(d.total_repair_time, d.number_of_failures),
    "Downtime Percentage": lambda d: downtime_percentage(d.downtime_units, d.planned_production_time),
    "Planned vs Unplanned": lambda d: planned_vs_unplanned(d.planned_maintenance_hours, d.unplanned_maintenance_hours),
    "Manufacturing Cost Per Unit": lambda d: manufacturing_cost_per_unit(d.total_manufacturing_cost, d.total_units),
    "Material Yield Variance": lambda d: material_yield_variance(d.actual_material_used, d.standard_material),
    "Energy Cost Per Unit": lambda d: energy_cost_per_unit(d.energy_cost, d.total_units),
    "Overtime Cost Ratio": lambda d: overtime_cost_ratio(d.overtime_cost, d.total_labor_cost),
    "Inventory Carrying Cost": lambda d: inventory_carrying_cost(d.inventory_value, d.carrying_rate),
    "On Time Delivery": lambda d: on_time_delivery(d.on_time_order, d.total_orders),
    "Inventory Turnover": lambda d: inventory_turnover(d.cost_of_goods_sold, d.average_inventory),
    "Days of Inventory on Hand": lambda d: days_of_inventory_on_head(d.average_inventory, d.cost_of_goods_sold),
    "Stockout Rate": lambda d: stockout_rate(d.stockout_events, d.total_events),
    "Supplier Defect Rate": lambda d: supplier_defect_rate(d.defective_units, d.total_units),
    "LTIFR": lambda d: ltifr(d.lost_time_injuries, d.total_hours_worked),
    "Incident Rate": lambda d: incident_rate(d.total_incidents, d.total_hours_worked),
    "Energy Per Unit": lambda d: energy_per_unit(d.total_energy_consumed, d.total_units),
    "Carbon Emission Per Unit": lambda d: carbon_emissions_per_unit(d.total_emissions, d.total_units),
    "Recycling Rate": lambda d: recycling_rate(d.recycling_rate, d.total_units),
    "Automation Rate": lambda d: automation_rate(d.automated_processes, d.total_processes),
    "Manual Intervention Frequency": lambda d: manual_intervention_frequency(d.manual_interventions, d.total_cycles),
    "Data Availability Rate": lambda d: data_availability_rate(d.available_data_points, d.total_data_points),
    "Model Accuracy": lambda d: model_accuracy(d.correct_predictions, d.total_predictions),
    "Process Stability Index": lambda d: process_stability_index(d.std_dev, d.process_mean)
    }


def calculate_kpis(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate all KPIs for each row of input DataFrame
    """
    kpi_rows = []

    for _, row in df.iterrows():
        kpi_rows.append({
            kpi_name: kpi_func(row)
            for kpi_name, kpi_func in KPI_MAP.items()
        })

    return pd.DataFrame(kpi_rows)




