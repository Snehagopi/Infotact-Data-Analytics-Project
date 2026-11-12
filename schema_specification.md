# CareFlow Schema Specification

## Purpose
This document describes the columns in the CareFlow hospital event dataset.

## Dataset File
raw_ehr_events.csv

## Column Definitions

| Column Name | Description | Data Type |
|---|---|---|
| Case_ID | Unique identifier for a patient case | String |
| Activity_Name | Name of the hospital activity | String |
| Timestamp | Date and time when the activity occurred | Datetime |

## Activity Examples
- Registration
- Triage
- Doctor
- X-Ray
- Discharge
