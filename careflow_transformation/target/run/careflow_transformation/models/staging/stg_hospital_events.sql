

  create or replace view `careflow-project-511015`.`careflow_dataset_staging`.`stg_hospital_events`
  OPTIONS()
  as WITH raw_data AS (
    SELECT
        SPLIT(string_field_0, ',') AS fields
    FROM `careflow-project-511015`.`careflow_dataset`.`raw_ehr_events`
),

cleaned AS (
    SELECT
        TRIM(fields[SAFE_OFFSET(0)]) AS case_id,
        TRIM(fields[SAFE_OFFSET(1)]) AS activity_name,
        SAFE.PARSE_DATETIME('%Y-%m-%d %H:%M:%S', TRIM(fields[SAFE_OFFSET(2)])) AS event_timestamp,
        CAST(NULL AS STRING) AS assigned_resource,
        CAST(NULL AS STRING) AS department_name
    FROM raw_data
    WHERE fields[SAFE_OFFSET(0)] IS NOT NULL AND fields[SAFE_OFFSET(0)] != 'Case_ID'
)

SELECT * FROM cleaned;

