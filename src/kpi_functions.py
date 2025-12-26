import numpy as np

# KPIs functions:
# -------------------

def safe_divide(a, b):
    return np.nan if b == 0 else a / b

def machine_utilization(run_time, available_time):
    return safe_divide(run_time, available_time)



# Productivity & Efficiency KPIs:
# ===============================
def availability(run_time, planned_production_time):
    return run_time / planned_production_time

def performance(ideal_cycle_time, total_units, run_time):
    return (ideal_cycle_time * total_units) / run_time

def quality(good_units, total_units):
    return good_units / total_units

def oee(run_time, planned_production_time, ideal_cycle_time, total_units, good_units):
    a = availability(run_time, planned_production_time)
    p = performance(ideal_cycle_time, total_units, run_time)
    q = quality(good_units, total_units)
    return a * p * q

def machine_utilization(run_time, available_time):
    return run_time / available_time

def throughput(total_units, time_period_hours):
    return total_units / time_period_hours

def cycle_time(total_time, total_units):
    return total_time / total_units

def takt_time(available_time, customer_demand):
    return available_time / customer_demand

def labor_productivity(total_units, labor_hours):
    return total_units / labor_hours

# Quality KPIs:
# =============
def first_pass_yield(good_units_first_time, total_units):
    return good_units_first_time / total_units

def defect_rate(defective_units, total_units):
    return defective_units / total_units

def ppm(defective_units, total_units):
    return defective_units / total_units * 1_000_000

def scrap_rate(scrap_units, total_units):
    return scrap_units / total_units

def rework_rate(rework_units, total_units):
    return rework_units / total_units

def cost_of_poor_quality(scrap_cost, rework_cost, warranty_cost, return_cost):
    return scrap_cost + rework_cost + warranty_cost + return_cost


# Maintenance & Reliability KPIs:
# ===============================
def mtbf(total_operating_time, number_of_failures):
    return total_operating_time / number_of_failures

def mttr(total_repair_time, number_of_repairs):
    return total_repair_time / number_of_repairs

def downtime_percentage(downtime, planned_production_time):
    return downtime / planned_production_time

def planned_vs_unplanned(planned_maintenance_hours, unplanned_maintenance_hours):
    return planned_maintenance_hours / (planned_maintenance_hours + unplanned_maintenance_hours)


# Cost & Financial KPIs:
# =======================
def manufacturing_cost_per_unit(total_manufacturing_cost, total_units):
    return total_manufacturing_cost / total_units

def material_yield_variance(actual_material_used, standard_material):
    return actual_material_used - standard_material

def energy_cost_per_unit(energy_cost, total_units):
    return energy_cost / total_units

def overtime_cost_ratio(overtime_cost, total_labor_cost):
    return overtime_cost / total_labor_cost

def inventory_carrying_cost(inventory_value, carrying_rate):
    return inventory_value * carrying_rate


# supply Chain & Inventory KPIs:
# ==============================
def on_time_delivery(on_time_order, total_orders):
    return on_time_order / total_orders

def inventory_turnover(cost_of_goods_sold, average_inventory):
    return cost_of_goods_sold / average_inventory

def days_of_inventory_on_head(average_inventory, cost_of_goods_sold):
    return (average_inventory / cost_of_goods_sold) * 365

def stockout_rate(stockout_events, total_demand_events):
    return stockout_events / total_demand_events

def supplier_defect_rate(defective_supplier_units, total_supplier_units):
    return defective_supplier_units / total_supplier_units


# Safety & Sustainability KPIs:
# =============================
def ltifr(lost_time_injuries, total_hours_worked):
    return (lost_time_injuries * 1_000_000) / total_hours_worked

def incident_rate(total_incidents, total_hours_worked):
    return (total_incidents * 200_000) / total_hours_worked

def energy_per_unit(total_energy_consumed, total_units):
    return total_energy_consumed / total_units

def carbon_emissions_per_unit(total_emissions, total_units):
    return total_emissions / total_units

def recycling_rate(recycle_waste, total_units):
    return recycle_waste / total_units


# Automation & Digital Manufacturing KPIs:
# ========================================
def automation_rate(automated_processes, total_processes):
    return automated_processes / total_processes

def manual_intervention_frequency(manual_interventions, total_cycles):
    return manual_interventions / total_cycles

def data_availability_rate(available_data_points, total_data_points):
    return available_data_points / total_data_points

def model_accuracy(correct_predictions, total_predictions):
    return correct_predictions / total_predictions

def process_stability_index(std_dev, mean):
    return std_dev / mean