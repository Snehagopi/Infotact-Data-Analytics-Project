# CareFlow Dataset - Schema Specification

This document defines the official naming conventions, column structures, and data formats for the CareFlow Electronic Health Record (EHR) event logs. All teammates and downstream tools must adhere strictly to this specification.

## Dataset Volume & Scale
* **Total Patients (`Case_ID`):** 10,000 unique patient cases
* **Total Recorded Events / Rows:** 57,992 event logs
* **File Format:** Comma-Separated Values (`.csv`)
* **File Names:** `raw_ehr_events.csv` / `careflow.csv`

## Column Specifications

| Column Name | Data Type | Format / Example | Description |
| :--- | :--- | :--- | :--- |
| **`Case_ID`** | String / Text | `P0001`, `P0002` | Unique identifier for each patient encounter / case. |
| **`Activity_Name`** | String / Text | `Registration`, `Triage`, `Doctor`, `X-Ray`, `Discharge` | The name of the specific hospital workflow step or event being performed. |
| **`Timestamp`** | DateTime | `2026-01-27 09:53:00` | The exact date and time when the event occurred, formatted as `YYYY-MM-DD HH:MM:SS`. |

## Data Rules & Constraints
1. **Case Sensitivity:** Column names must match the exact casing specified above (`Case_ID`, `Activity_Name`, `Timestamp`).
2. **Missing Values:** No null or missing values are permitted across any of the required columns.
3. **Sorting:** Records should be sorted chronologically by `Case_ID` and `Timestamp`.