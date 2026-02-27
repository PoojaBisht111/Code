// Copyright (c) 2026, Pooja and contributors
// For license information, please see license.txt

frappe.query_reports["Production_Overview Report"] = {
	"filters": [
		{
			"fieldname" : "production_date",
			"fieldtype" : "Date",
			"label" : "Select Date",
			"width" : 120
		},
		{
			"fieldname" : "company",
			"fieldtype" : "Select",
			"options" : [
				"Buttar Biofuels",
				"ETH Louhka",
				"Karimganj Biofuels",
				"Lakshmiji Sugar",
				"RSL Belwara",
				"RSL Buttar",
				"RSL Louhka",
				"RSL Shahbad",
				"RSLD Karnal",
				"Superior Unn"

			],
			"label" : "Company",
			"width" : 120
		}
	]
};
