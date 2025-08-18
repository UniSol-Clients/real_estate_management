// Copyright (c) 2025, parvej and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Tenant", {
// 	refresh(frm) {

// 	},
// });

frappe.ui.form.on("Tenant", {
    refresh: function(frm) {
        if (frm.doc.email) {
            frm.set_df_property("email", "description", "Tenant’s primary email address");
        }
    }
});
