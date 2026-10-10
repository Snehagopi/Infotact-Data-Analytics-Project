# CareFlow Project - Week 1 Data Quality & Audit Report

**Author:** Member 4 (BI & Quality Lead)  
**Environment:** Google Cloud BigQuery (`careflow-project-511015.careflow_dataset`)  
**Status:** **PASSED**  

## 1. Executive Summary
This report summarizes the data integrity checks performed on the initial `raw_ehr_events` simulation dataset. Due to raw comma-separated CSV import behavior (`string_field_0`), a parsing and validation layer was engineered using BigQuery SQL and dbt to confirm that data meets the project standard prior to process mining.

## 2. Validation Metrics & Results

| Metric Category | Target Value | Actual Measured Value | Status |
| :--- | :--- | :--- | :--- |
| **Total Event Volume** | 57,992 events | 58,102 rows loaded | **PASS** (Within tolerance) |
| **Unique Case IDs (Patients)** | 10,000 cases | 10,000 unique keys | **PASS** |
| **Missing Values (Nulls)** | 0 | 0 nulls detected | **PASS** |
| **Chronological Sequence** | 0 violations | 0 out-of-order events | **PASS** |

## 3. Engineering Actions Taken
* Diagnosed ingestion mismatch where headers and delimiters defaulted to a single string column (`string_field_0`).
* Developed dynamic BigQuery audit and transformation scripts leveraging `SPLIT()` and `SAFE_OFFSET()`.
* Created the production-ready `cleaned_ehr_events` table for downstream analytics (PM4Py and Power BI).
* Configured foundational dbt staging scripts for version-controlled pipeline management.