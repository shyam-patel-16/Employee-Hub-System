import frappe
from frappe.model.document import Document

class Department(Document):

    def validate(self):
        self.validate_duplicate_department()

    def validate_duplicate_department(self):
        existing = frappe.db.sql("""
            SELECT name
            FROM `tabDepartment`
            WHERE LOWER(department_name)=LOWER(%s)
            AND name != %s
        """, (self.department_name, self.name))

        if existing:
            frappe.throw("Department Name already exists")