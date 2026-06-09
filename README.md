# 📊 End-to-End Data Engineering Exercise Pipeline

## 📌 Project Overview
A comprehensive Data Engineering solution built to address core pipeline challenges: **Data Ingestion, Data Quality (DQ) validation, Star Schema Modeling, and SQL Business Analysis**. 

## ⚙️ Automated Pipeline Workflow
The pipeline automatically processes raw transactional data through three main programmatic phases:

![Pipeline Terminal Output](pipeline_output.png)

1. **Data Ingestion:** Ingests raw structured transaction records containing intentional anomalies (duplicates, null values, and logical anomalies).
2. **Data Quality Checks (DQ):** Programmatically identifies and isolates data corruption:
   * Detects and removes duplicate `TransactionID` values.
   * Filters out rows with missing critical parameters (`CustomerID` or `Amount`).
   * Eliminates invalid financial entries (negative amounts).
3. **Star Schema Transformation & Loading:** Models the validated data into a clean **Star Schema** within an SQLite database (`enterprise_warehouse.db`), partitioning information into `Fact_Transactions` and `Dim_Customers`.

## 📊 Phase 4: Relational SQL Analysis
The project includes production-ready SQL scripts (`analysis.sql`) to run advanced business intelligence queries on top of the analytical warehouse, evaluating geographic revenues and tracking product sales velocities.
