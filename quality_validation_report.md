 1. Project Overview

CareFlow is a hospital operations analytics project designed to understand patient journeys, identify waiting-time delays, analyse repeated activities and identify operational bottlenecks.

Power BI dashboards are used to visualize patient flow and hospital operational performance.

 2. Completed Work

1. Connected Power BI with Google BigQuery.
2. Created the KPI Summary dashboard.
3. Developed KPI cards.
4. Added Date, Activity and Case ID slicers.
5. Created Patient Activity Count chart.
6. Created Rework Analysis chart.
7. Created Bottleneck Analysis chart.
8. Checked columns across project tables.
9. Created the DimPatient helper table.
10. Established two patient-level relationships.
11. Created a new Case ID slicer using DimPatient.
12. Tested patient-level filtering.

 3. Data Model Relationships

| One-side table | Many-side table |
|---|---|
| DimPatient | int_event_transitions |
| DimPatient | parsed_ehr_logs |

**Relationship settings:**
- Cardinality: One-to-many
- Cross-filter direction: Single
- Status: Active

 4. Dashboard Components

- KPI Summary
- Total Transition Count
- Total Rework Count
- Average Waiting Time
- Average Length of Stay
- Top Bottleneck Analysis
- Patient Activity Count
- Rework Analysis
- Bottleneck Analysis
- Process Flow Matrix

5. Data Quality Findings

A timestamp mismatch was identified for patient P0023.

- Registration: 11:33 PM
- Triage: 11:41 PM
- Expected difference: 8 minutes
- Transition table showed an unusually large duration.

The root cause and impact on other patient records require validation.

 6. Known Limitations

- Date slicer currently filters parsed EHR logs only.
- Total Transition Count filtering requires verification.
- Average Waiting Time requires timestamp validation.
- KPI values require comparison with BigQuery.

7. Quality Validation

The following areas were checked:

- BigQuery connectivity.
- Power BI relationships.
- Patient-level filtering.
- KPI calculations.
- Patient activity analysis.
- Rework analysis.
- Bottleneck analysis.
- Dashboard visual consistency.

 8. Conclusion

The CareFlow BI dashboard development and initial patient-level data modelling have been completed. The dashboard provides insights into patient activities, rework and operational bottlenecks.

Further validation should be completed for any remaining data-quality issues before final submission.

