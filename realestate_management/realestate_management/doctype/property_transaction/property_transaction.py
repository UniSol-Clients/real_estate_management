# Copyright (c) 2025, parvej and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class PropertyTransaction(Document):
    def on_submit(self):
        # Jab document submit hoga tab ye chalega
        if self.transaction_type == "Buying":
            frappe.db.set_value("Property", self.property, "status", "Owned")
            frappe.msgprint(f"Property {self.property} marked as Owned ✅")
        
        elif self.transaction_type == "Selling":
            frappe.db.set_value("Property", self.property, {
                "status": "Sold",
                "owner": None   # ownership clear ho jaye
            })
            frappe.msgprint(f"Property {self.property} marked as Sold ✅")
