{{
    config(
        materialized='table',
        partition_by={
            "field": "case_start_time",
            "data_type": "timestamp",
            "granularity": "day"
        },
        cluster_by=["conformance_status"]
    )
}}

WITH ordered_path AS (
    SELECT
        case_id,
        activity_name,
        event_timestamp,
        LAG(activity_name) OVER (PARTITION BY case_id ORDER BY event_timestamp) AS prev_activity
    FROM {{ ref('stg_hospital_events') }}
),
case_paths AS (
    SELECT
        case_id,
        STRING_AGG(activity_name, ' -> ' ORDER BY event_timestamp) AS actual_path,
        COUNT(*) AS total_events,
        MIN(event_timestamp) AS case_start_time,
        LOGICAL_OR(activity_name = 'Pharmacy' AND prev_activity = 'Registration') AS skipped_triage_or_doctor,
        LOGICAL_OR(activity_name = 'Registration' AND prev_activity = 'Discharge') AS unauthorized_loopback
    FROM ordered_path
    GROUP BY case_id
)
SELECT
    case_id,
    actual_path,
    total_events,
    case_start_time,
    COALESCE(skipped_triage_or_doctor, FALSE) AS has_skipped_steps,
    COALESCE(unauthorized_loopback, FALSE) AS has_loop_backs,
    CASE 
        WHEN COALESCE(skipped_triage_or_doctor, FALSE) OR COALESCE(unauthorized_loopback, FALSE) THEN 'Non-Compliant'
        ELSE 'Compliant'
    END AS conformance_status
FROM case_paths
