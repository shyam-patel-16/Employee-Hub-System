frappe.ui.form.on("Leave Request", {

	employee(frm) {

		if (!frm.doc.employee) return;

		frappe.db.get_value(
			"Employee",
			frm.doc.employee,
			"annual_leave_balance"
		).then(r => {

			let balance = r.message.annual_leave_balance || 0;

			frm.set_intro(
				`Remaining Leave Balance : ${balance} days`,
				"blue"
			);
		});
	},

	from_date(frm) {
		calculate_days(frm);
	},

	to_date(frm) {
		calculate_days(frm);
	},

	before_submit(frm) {

		return new Promise((resolve, reject) => {

			frappe.confirm(
				`Employee : ${frm.doc.employee}<br>
				Leave Type : ${frm.doc.leave_type}<br>
				Total Days : ${frm.doc.total_days}`,

				() => resolve(),

				() => reject()
			);
		});
	}
});

function calculate_days(frm) {

	if (frm.doc.from_date && frm.doc.to_date) {

		let days = frappe.datetime.get_day_diff(
			frm.doc.to_date,
			frm.doc.from_date
		) + 1;

		frm.set_value("total_days", days);

		frappe.db.get_single_value(
			"Leave Configuration",
			"max_leave_days_per_request"
		).then(max_days => {

			if (days > max_days) {

				frappe.show_alert({
					message:
						`Warning : Maximum allowed leave days is ${max_days}`,
					indicator: "orange"
				});
			}
		});
	}
}