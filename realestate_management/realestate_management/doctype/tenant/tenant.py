# Copyright (c) 2025, parvej and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class Tenant(Document):
    def before_save(self):
        # Ensure email is lowercase
        if self.email:
            self.email = self.email.lower()
