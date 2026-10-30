WITH case_paths AS (
    SELECT
        case_id,
        STRING_AGG(activity_name, ' -> ' ORDER BY event_timestamp) AS actual_path,
        COUNT(*) AS total_events,
        MIN(event_timestamp) AS case_start_time
    FROM {{ ref('stg_hospital_events') }}
    GROUP BY case_id
)
SELECT
    case_id,
    actual_path,
    total_events,
    case_start_time
FROM case_paths