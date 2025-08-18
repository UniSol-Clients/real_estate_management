# Copyright (c) 2025, parvej and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class Payment(Document):
    def validate(self):
        if self.amount_paid <= 0:
            frappe.throw("Payment amount must be greater than zero.")

    def on_submit(self):
        frappe.msgprint(f"Payment of {self.amount_paid} recorded for Tenant {self.tenant}.")
