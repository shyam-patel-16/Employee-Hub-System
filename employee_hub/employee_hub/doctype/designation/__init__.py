import frappe
from frappe.model.document import Document

class Designation(Document):

    def validate(self):
        self.validate_duplicate_designation()

    def validate_duplicate_designation(self):
        existing = frappe.db.sql("""
            SELECT name
            FROM `tabDesignation`
            WHERE LOWER(designation_name)=LOWER(%s)
            AND name!=%s
        """, (self.designation_name, self.name))

        if existing:
            frappe.throw("Designation Name already exists")