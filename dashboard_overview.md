# CareFlow – Power BI Dashboard Overview

## 1. Project Introduction

CareFlow is a hospital process-mining project designed to analyze patient journeys and identify delays in hospital operations.

The Power BI dashboard helps visualize patient activities, rework patterns, and bottleneck transitions.

## 2. Dashboard Pages

### KPI Summary
Displays important operational KPIs, including average waiting time, total rework count, and bottleneck information.

### Patient Activity Analysis
Shows patient activities and their distribution across different stages of the hospital process.

### Rework Analysis
Identifies repeated activities in patient journeys to understand unnecessary process repetitions.

### Bottleneck Analysis
Highlights transitions with higher waiting times to identify delays in hospital operations.

## 3. Tools Used

- Power BI
- Google BigQuery
- CSV
- DAX

## 4. My Responsibilities

Role: BI & Quality Lead

- Power BI dashboard development.
- KPI visualization and reporting.
- Patient activity analysis.
- Bottleneck analysis.
- Dashboard documentation.
- Data quality validation.

## 5. Data Sources

### parsed_ehr_logs
- Source: Google BigQuery
- Dataset: careflow_dataset
- Used for patient event and activity analysis.

### transition_waiting_times
- Source: Local CSV file.
- Used for waiting-time and bottleneck analysis.

## 6. Current Project Status

- Power BI dashboard pages created.
- KPI visuals developed.
- parsed_ehr_logs connected to BigQuery.
- transition_waiting_times loaded using CSV.
- Complete BigQuery integration is pending.
- Custom process-mining visual integration is pending.

## 7. Conclusion

The CareFlow Power BI dashboard provides insights into patient flow, repeated activities, and hospital process bottlenecks.

Further improvements will focus on completing BigQuery integration, configuring the required visuals, and validating dashboard KPIs.
