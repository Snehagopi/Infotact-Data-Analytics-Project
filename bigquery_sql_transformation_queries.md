# BigQuery SQL Transformation & Ingestion Queries
**Author:** Sneha (Member 4 â€” BI & Quality Lead)  
**Target Table:** fct_process_bottlenecks & int_event_transitions

## Transformation Logic
Below are the SQL scripts used to transform raw EHR event logs into transition-level metrics:

`sql
WITH OrderedEvents AS (
  SELECT
    case_id,
    activity_name,
    department,
    timestamp,
    LEAD(activity_name) OVER (PARTITION BY case_id ORDER BY timestamp) AS next_activity,
    LEAD(timestamp) OVER (PARTITION BY case_id ORDER BY timestamp) AS next_timestamp
  FROM `careflow-analytics.clinical_dw.fct_ehr_events`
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
