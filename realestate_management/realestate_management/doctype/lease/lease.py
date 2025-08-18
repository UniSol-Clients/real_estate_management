# Copyright (c) 2025, parvej and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import add_months

class Lease(Document):
    def before_insert(self):
        settings = frappe.get_single("Real Estate Settings")
        if settings.default_lease and self.start_date and not self.end_date:
            self.end_date = add_months(self.start_date, settings.default_lease)

