frappe.listview_settings["Employee"] = {

	add_fields: [
		"employee_status",
		"department",
		"designation",
		"date_of_joining"
	],

	get_indicator(doc) {

		if (doc.employee_status === "Active") {
			return ["Active", "green", "employee_status,=,Active"];
		}

		if (doc.employee_status === "On Leave") {
			return ["On Leave", "orange", "employee_status,=,On Leave"];
		}

		if (doc.employee_status === "Inactive") {
			return ["Inactive", "gray", "employee_status,=,Inactive"];
		}

		if (doc.employee_status === "Terminated") {
			return ["Terminated", "red", "employee_status,=,Terminated"];
		}
	}
};