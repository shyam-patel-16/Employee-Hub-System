import frappe
from frappe.model.document import Document
from frappe.utils import date_diff, getdate, now_datetime


class LeaveRequest(Document):

    def validate(self):
        self.calculate_total_days()
        self.validate_dates()
        self.validate_leave_balance()
        self.validate_overlap()

    def calculate_total_days(self):
        self.total_days = date_diff(self.to_date, self.from_date) + 1

    def validate_dates(self):

        if getdate(self.to_date) < getdate(self.from_date):
            frappe.throw("To Date cannot be before From Date")

        if getdate(self.from_date) < getdate():
            frappe.throw("Past leave requests are not allowed")

    def validate_leave_balance(self):

        balance = frappe.db.get_value(
            "Employee",
            self.employee,
            "annual_leave_balance"
        ) or 0

        if self.total_days > balance:
            frappe.throw(
                f"Leave balance insufficient. Available: {balance}"
            )

    def validate_overlap(self):

        overlap = frappe.db.exists(
            "Leave Request",
            {
                "employee": self.employee,
                "approval_status": "Approved",
                "docstatus": 1,
                "name": ["!=", self.name],
                "from_date": ["<=", self.to_date],
                "to_date": [">=", self.from_date]
            }
        )

        if overlap:
            frappe.throw(
                f"Employee already has approved leave ({overlap}) in this period."
            )

    def on_submit(self):

        self.db_set("approval_status", "Approved")
        self.db_set("approved_by", frappe.session.user)
        self.db_set("approval_date", now_datetime())

        balance = frappe.db.get_value(
            "Employee",
            self.employee,
            "annual_leave_balance"
        ) or 0

        frappe.db.set_value(
            "Employee",
            self.employee,
            "annual_leave_balance",
            balance - self.total_days
        )

    def on_cancel(self):

        if self.rejection_reason:
            self.db_set("approval_status", "Rejected")

        balance = frappe.db.get_value(
            "Employee",
            self.employee,
            "annual_leave_balance"
        ) or 0

        frappe.db.set_value(
            "Employee",
            self.employee,
            "annual_leave_balance",
            balance + self.total_days
        )

        frappe.db.set_value(
            "Employee",
            self.employee,
            "employee_status",
            "Active"
        )