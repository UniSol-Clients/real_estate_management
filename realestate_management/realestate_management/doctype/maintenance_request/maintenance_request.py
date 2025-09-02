# realestate_management/realestate_management/doctype/maintenance_request/maintenance_request.py

import frappe
from frappe.model.document import Document
from frappe.desk.form.assign_to import add


class MaintenanceRequest(Document):
    pass


def update_total_cost(doc, method=None):
    # Only when status is Completed
    if doc.status == "Completed" and doc.unit:
        # Calculate total of all completed requests for this unit
        total_cost = frappe.db.sql("""
            SELECT SUM(cost)
            FROM `tabMaintenance Request`
            WHERE unit = %s AND status = 'Completed'
        """, (doc.unit,))[0][0] or 0

        # Update Property Unit field
        frappe.db.set_value("Property Unit", doc.unit, "total_maintenance_cost", total_cost)


def create_todo_on_assignment(doc, method=None):
    """Auto create ToDo for assigned Employee"""
    if doc.assigned_to:
        user_id = frappe.db.get_value("Employee", doc.assigned_to, "user_id")
        if user_id:
            exists = frappe.db.exists("ToDo", {
                "reference_type": doc.doctype,
                "reference_name": doc.name,
                "owner": user_id
            })
            if not exists:
                add({
                    "assign_to": [user_id],
                    "doctype": doc.doctype,
                    "name": doc.name,
                    "description": f"Maintenance Task for {doc.assigned_to}"
                })
