// Copyright (c) 2025, parvej and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Property", {
// 	refresh(frm) {

// 	},
// });

frappe.ui.form.on("Property", {
    refresh: function(frm) {
        if (frm.doc.status === "Available") {
            frm.add_custom_button("Create Lease", () => {
                frappe.new_doc("Lease", {
                    property: frm.doc.name
                });
            });
        }
    }
});
