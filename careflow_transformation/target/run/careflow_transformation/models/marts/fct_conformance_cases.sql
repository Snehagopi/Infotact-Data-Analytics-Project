
  
    

    create or replace table `careflow-project-511015`.`careflow_dataset_marts`.`fct_conformance_cases`
      
    
    

    
    OPTIONS()
    as (
      WITH case_paths AS (
    SELECT
        case_id,
        STRING_AGG(activity_name, ' -> ' ORDER BY event_timestamp) AS actual_path,
        COUNT(*) AS total_events,
        MIN(event_timestamp) AS case_start_time,
        LOGICAL_OR(activity_name = 'Pharmacy' AND LAG(activity_name) OVER (PARTITION BY case_id ORDER BY event_timestamp) = 'Registration') AS skipped_triage_or_doctor
    FROM `careflow-project-511015`.`careflow_dataset_staging`.`stg_hospital_events`
    GROUP BY case_id
)
SELECT
    case_id,
    actual_path,
    total_events,
    case_start_time,
    COALESCE(skipped_triage_or_doctor, FALSE) AS has_skipped_steps
FROM case_paths
    );
  