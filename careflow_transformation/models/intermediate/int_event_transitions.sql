WITH ordered_events AS (
    SELECT
        case_id,
        activity_name,
        event_timestamp,
        department_name,
        LAG(activity_name) OVER (PARTITION BY case_id ORDER BY event_timestamp) AS previous_activity,
        LAG(event_timestamp) OVER (PARTITION BY case_id ORDER BY event_timestamp) AS previous_timestamp
    FROM {{ ref('stg_hospital_events') }}
)

SELECT * FROM ordered_events