// Copyright (c) 2025, parvej and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Lease", {
// 	refresh(frm) {

// 	},
// });

frappe.ui.form.on("Lease", {
    start_date: function(frm) {
        if (frm.doc.start_date && frm.doc.end_date && frm.doc.end_date <= frm.doc.start_date) {
            frappe.msgprint("End Date must be after Start Date.");
        }
    }
});
