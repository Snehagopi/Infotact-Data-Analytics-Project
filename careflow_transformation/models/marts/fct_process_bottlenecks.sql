{{
    config(
        materialized='table',
        partition_by={
            "field": "transition_path",
            "data_type": "string"
        },
        cluster_by=["previous_activity", "current_activity"]
    )
}}

WITH calculated_transitions AS (
    SELECT
        previous_activity,
        current_activity,
        transition_path,
        transition_duration_minutes,
        PERCENTILE_CONT(transition_duration_minutes, 0.5) OVER (PARTITION BY transition_path) AS median_duration_minutes,
        PERCENTILE_CONT(transition_duration_minutes, 0.9) OVER (PARTITION BY transition_path) AS p90_duration_minutes
    FROM {{ ref('int_event_transitions') }}
    WHERE transition_duration_minutes IS NOT NULL
)

SELECT
    previous_activity,
    current_activity,
    transition_path,
    COUNT(*) AS total_transitions,
    ROUND(AVG(transition_duration_minutes), 2) AS avg_duration_minutes,
    ROUND(MAX(median_duration_minutes), 2) AS median_duration_minutes,
    ROUND(MAX(p90_duration_minutes), 2) AS p90_duration_minutes,
    MAX(transition_duration_minutes) AS max_duration_minutes
FROM calculated_transitions
GROUP BY 1, 2, 3