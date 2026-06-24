import frappe
from frappe.model.document import Document
from frappe.utils import getdate, today
from frappe import _

from datetime import datetime
import re


class Employee(Document):

    def before_save(self):
        self.full_name = f"{self.first_name} {self.last_name}"

    def validate(self):
        self.validate_age()
        self.validate_joining_date()
        self.validate_email()
        self.validate_birth_and_joining()

    def validate_age(self):
        dob = getdate(self.date_of_birth)

        today_date = getdate(today())

        age = (
            today_date.year
            - dob.year
            - (
                (today_date.month, today_date.day)
                < (dob.month, dob.day)
            )
        )

        if age < 18:
            frappe.throw(_("Employee must be at least 18 years old"))

    def validate_joining_date(self):
        if getdate(self.date_of_joining) > getdate(today()):
            frappe.throw(_("Date of Joining cannot be in future"))

    def validate_email(self):
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

        if not re.match(pattern, self.employee_email):
            frappe.throw(_("Please enter a valid email address"))

    def validate_birth_and_joining(self):
        if getdate(self.date_of_joining) <= getdate(self.date_of_birth):
            frappe.throw(
                _("Date of Joining must be after Date of Birth")
            )