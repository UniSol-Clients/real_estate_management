// Copyright (c) 2025, parvej and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Payment", {
// 	refresh(frm) {

// 	},
// });

frappe.ui.form.on("Payment", {
    amount_paid: function(frm) {
        if (frm.doc.amount_paid <= 0) {
            frappe.msgprint("Payment amount must be greater than 0.");
        }
    }
});