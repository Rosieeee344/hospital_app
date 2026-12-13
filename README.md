# Hospital Management System - Database Assignment

**Course:** [Insert Course Name Here]
**Student Name:** Sarkodie Rosemary
**Student ID:** [Insert Student ID Here]
**Date:** [Insert Date Here]

## 📌 Project Overview
This repository contains the complete database implementation for a **Hospital Management System**, created as part of our database course assignment. 

The project demonstrates a deep understanding of SQL by separating the scripts into **DDL (Data Definition Language)**, **DML (Data Manipulation Language)**, and **DCL (Data Control Language)**. 

To go above and beyond the requirements, this repository also includes a **live web application (Frontend + Backend)** built with Python (Flask) that proves the DCL security rules are actively working in real-time.

---

## 📂 Repository Structure

```text
hospital_app/
│
├── ddl/                        # Data Definition Language (Schema)
│   ├── 01_create_tables.sql    # Creates tables, primary keys, and foreign keys
│   └── 02_alter_tables.sql     # Modifies tables, adds indexes, renames columns
│
├── dml/                        # Data Manipulation Language (Data)
│   ├── 01_insert_data.sql      # Populates the tables with sample data
│   ├── 02_update_data.sql      # Updates existing records (e.g., salary raises)
│   └── 03_delete_data.sql      # Deletes cancelled appointments
│
├── dcl/                        # Data Control Language (Security)
│   ├── 01_create_users_roles.sql # Creates Doctor and Receptionist roles
│   ├── 02_grant_privileges.sql   # Grants specific table permissions to roles
│   └── 03_revoke_privileges.sql  # Revokes permissions (e.g., removes receptionist write access)
│
├── drop/                       # Teardown
│   └── 01_drop_database.sql    # Drops tables in the correct FK order
│
├── app.py                      # Python Flask Backend (for DCL Demo)
├── templates/
│   └── index.html              # HTML Frontend (for DCL Demo)
└── README.md                   # This file