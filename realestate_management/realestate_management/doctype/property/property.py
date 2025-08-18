# Copyright (c) 2025, parvej and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class Property(Document):
    def before_save(self):
        # Count rows from child table 'units'
        if self.units:
            self.no_of_units = len(self.units)
        else:
            self.no_of_units = 0

    def on_submit(self):
        frappe.msgprint(f"Property {self.property_name} with {self.no_of_units} units has been submitted.")

    def on_cancel(self):
        frappe.msgprint(f"Property {self.property_name} has been cancelled.")


