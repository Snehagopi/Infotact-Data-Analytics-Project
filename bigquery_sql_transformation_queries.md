Calculate Transition Waiting Time between consecutive clinical stages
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
