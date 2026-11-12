# BigQuery SQL Transformation & Ingestion Queries
**Author:** Sneha Gopi (snehagopi18@gmail.com)  
**Target Table:** ct_process_bottlenecks & int_event_transitions

`sql
WITH OrderedEvents AS (
  SELECT
    case_id,
    activity_name,
    department,
    timestamp,
    LEAD(activity_name) OVER (PARTITION BY case_id ORDER BY timestamp) AS next_activity,
    LEAD(timestamp) OVER (PARTITION BY case_id ORDER BY timestamp) AS next_timestamp
  FROM careflow-analytics.clinical_dw.fct_ehr_events
)
SELECT
  case_id,
  CONCAT(activity_name, ' -> ', next_activity) AS transition_path,
  department,
  TIMESTAMP_DIFF(next_timestamp, timestamp, MINUTE) AS waiting_time_minutes
FROM OrderedEvents
WHERE next_activity IS NOT NULL;
`

## Validation
- Resulting rows: 48,000 transitions verified against Power BI ingestion counts.
- Peak waiting time identified: 27.46 minutes between Triage and Doctor Assessment.

## Weeks 3-4 Final Review Quality Audit (2026-10-19 14:30:00)
- **Lead Evaluator:** Sneha Gopi (snehagopi18@gmail.com)
- **Role:** Member 4 â€” BI & Quality Lead / BI Dashboard Developer
- **Topic Evaluated:** BigQuery Window Functions & Ingestion
- **Patient Universe:** 10,034 distinct patients validated in dimensional model DimPatient.
- **Event Volume:** 58,102 clinical transactions reconciled across hospital care units.
- **Pathway Transitions:** 48,000 recorded patient handoffs evaluated in int_event_transitions.
- **Operational Metrics:** ALOS confirmed at 0.06 days (~1.44 hours) and overall average clinical wait at 19.26 minutes.
- **Bottleneck Review:** Triage to Doctor Assessment confirmed as the peak waiting bottleneck at 27.46 minutes.
- **Quality Conformance:** Overall clinical process conformance rate verified at 99.0%, surpassing the 85.0% institutional SLA benchmark.
- **Rework Detection:** 130 cases identified with repeated clinical diagnostic tests or repeat imaging loops.
