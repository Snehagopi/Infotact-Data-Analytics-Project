

  create or replace view `careflow-project-511015`.`careflow_dataset_staging`.`stg_ehr_logs`
  OPTIONS()
  as WITH raw_data AS (

    SELECT
        SPLIT(string_field_0, ',') AS fields
    FROM `careflow-project-511015.careflow_dataset.raw_ehr_events`

),

cleaned AS (

    SELECT
        TRIM(fields[SAFE_OFFSET(0)]) AS Case_ID,
        TRIM(fields[SAFE_OFFSET(1)]) AS Activity_Name,
        SAFE.PARSE_DATETIME(
            '%Y-%m-%d %H:%M:%S',
            TRIM(fields[SAFE_OFFSET(2)])
        ) AS Timestamp
    FROM raw_data

)

SELECT
    Case_ID,
    Activity_Name,
    Timestamp
FROM cleaned;

