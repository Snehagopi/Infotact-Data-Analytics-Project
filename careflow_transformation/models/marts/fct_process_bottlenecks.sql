{{
    config(
        materialized='table'
    )
}}

SELECT
    previous_activity,
    current_activity,
    transition_path,
    COUNT(*) AS total_transitions,
    ROUND(AVG(transition_duration_minutes), 2) AS avg_duration_minutes,
    ROUND(PERCENTILE_CONT(transition_duration_minutes, 0.5) OVER (PARTITION BY transition_path), 2) AS median_duration_minutes,
    ROUND(PERCENTILE_CONT(transition_duration_minutes, 0.9) OVER (PARTITION BY transition_path), 2) AS p90_duration_minutes,
    MAX(transition_duration_minutes) AS max_duration_minutes
FROM {{ ref('int_event_transitions') }}
GROUP BY 1, 2, 3