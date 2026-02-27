# Copyright (c) 2026, Pooja and contributors
# For license information, please see license.txt

import frappe
from frappe.query_builder import DocType

def execute(filters=None):
    if not filters:
        filters = {}
        return [],[]
    columns = get_columns()
    data = get_data(filters)
    return columns,data
	
def get_columns():
    return[
        {
			"fieldname" : "plant",
			"fieldtype" : "Data",
			"label" : "Plant",
			"width" : 120
		},
		{
			"fieldname" : "production_ethanol",
			"fieldtype" : "Float",
			"label" : "Production Ethanol",
			"width" : 120
		},
		{
			"fieldname" : "production_ena",
			"fieldtype" : "Float",
			"label" : "Production ENA",
			"width" : 120
		},
		{
			"fieldname" : "total_production",
			"fieldtype" : "Float",
			"label" : "Total Production",
			"width" : 120
		},
		{
			"fieldname" : "target_production",
			"fieldtype" : "Float",
			"label" : "Target Production",
			"width" : 120
		},
		{
			"fieldname" : "capacity_achieved",
			"fieldtype" : "Float",
			"label" : "Capacity Achieved",
			"width" : 120
		},
		{
			"fieldname" : "total_capacity_till_date",
			"fieldtype" : "Float",
			"label" : "Total Capacity Month Till Date",
			"width" : 120
		},
		{
			"fieldname" : "total_production_till_date",
			"fieldtype" : "Float",
			"label" : "Total Production Month Till Date",
			"width" : 120
		},
		{
			"fieldname" : "capacity_utilization",
			"fieldtype" : "Float",
			"label" : "Capacity Utilization",
			"width" : 120
		},
		{
			"fieldname" : "loss_in_month",
			"fieldtype" : "Float",
			"label" : "Loss In Month",
			"width" : 120
		},
		{
			"fieldname" : "avg_per_day_loss",
			"fieldtype" : "Float",
			"label" : "Average Per Day Loss In Month",
			"width" : 120
		},
		{
			"fieldname" : "steam_avg_hour",
			"fieldtype" : "Float",
			"label" : "Steam Avg Boiler Load Per Hour",
			"width" : 120
		},
		{
			"fieldname" : "steam_cost_per_bl",
			"fieldtype" : "Float",
			"label" : "Steam Cost Per BL",
			"width" : 120
		},
	]
    
def get_data(filters=None):
    
    Production = DocType("Production_Overview")
    query = (
		frappe.qb.from_(Production)
		.select(
			Production.plant,
      		Production.production_ethanol,
			Production.production_ena,
			Production.total_production,
			Production.target_production,
			Production.capacity_achieved,
			Production.total_capacity_till_date,
			Production.total_production_till_date,
			Production.capacity_utilization,
			Production.loss_in_month,
			Production.avg_per_day_loss,
			Production.steam_avg_hour,
			Production.steam_cost_per_bl
          )
		.where(Production.docstatus < 2)
	)
    
    if filters.get("production_date"):
        query = query.where(Production.production_date == filters.get("production_date"))
        
    if filters.get("company"):
        query = query.where(Production.plant == filters.get("company"))
    
    return query.run(as_dict=True)