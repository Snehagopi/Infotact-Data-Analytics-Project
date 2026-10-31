

  create or replace view `careflow-project-511015`.`careflow_dataset_intermediate`.`int_event_transitions`
  OPTIONS()
  as WITH ordered_events AS (
    SELECT
        case_id,
        activity_name,
        event_timestamp,
        department_name,
        LAG(activity_name) OVER (PARTITION BY case_id ORDER BY event_timestamp) AS previous_activity,
        LAG(event_timestamp) OVER (PARTITION BY case_id ORDER BY event_timestamp) AS previous_timestamp
    FROM `careflow-project-511015`.`careflow_dataset_staging`.`stg_hospital_events`
)

SELECT * FROM ordered_events

WITH ordered_events AS (
    SELECT
        case_id,
        activity_name AS current_activity,
        event_timestamp AS current_timestamp,
        department_name,
        LAG(activity_name) OVER (PARTITION BY case_id ORDER BY event_timestamp) AS previous_activity,
        LAG(event_timestamp) OVER (PARTITION BY case_id ORDER BY event_timestamp) AS previous_timestamp
    FROM `careflow-project-511015`.`careflow_dataset_staging`.`stg_hospital_events`
)

SELECT
    case_id,
    previous_activity,
    current_activity,
    CONCAT(COALESCE(previous_activity, 'START'), ' -> ', current_activity) AS transition_path,
    previous_timestamp,
    current_timestamp,
    TIMESTAMP_DIFF(current_timestamp, previous_timestamp, MINUTE) AS transition_duration_minutes
FROM ordered_events
WHERE previous_activity IS NOT NULL;

