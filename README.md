# 🏡 Real Estate Management App for Frappe

A simple real estate management application built on **Frappe Framework v15**.  
This app helps manage **properties, units, tenants, leases, payments**, and app-level settings.

---

## 📌 Features
- Manage **Properties** (with units as child table)
- Track **Tenants** and their details
- Create **Leases** (submittable, auto sets end date from settings)
- Record **Payments** (submittable)
- Centralized **Real Estate Settings** (default lease duration, reminders, etc.)
- Auto-count property units
- Role-based permissions (Property Manager, Accountant, Tenant)

---

## 🗂 Doctypes
### 1. Property
- Property Name, Code, City, Address
- Manager (Link → User)
- Units (Child Table: Property Unit)
- No. of Units (auto-calculated)

### 2. Property Unit (Child Table)
- Unit Name, Floor, Status, Rent Price

### 3. Tenant
- Name, Phone, Email, Address, Linked User

### 4. Lease (Submittable)
- Tenant, Property, Unit, Start/End Date, Rent, Status

### 5. Payment (Submittable)
- Tenant, Lease, Amount Paid, Mode of Payment, Status

### 6. Real Estate Settings (Single)
- Default Lease Months
- Reminder Days
- Default Manager

---

## ⚙️ Installation
1. Install app into your site:
   ```bash
   bench get-app real_estate_management https://github.com/YOUR_USERNAME/real_estate_management.git
   bench --site YOUR_SITE install-app real_estate_management
