SELECT
    CAST(Case_ID AS STRING) AS case_id,
    CAST(Activity_Name AS STRING) AS activity_name,
    CAST(Timestamp AS TIMESTAMP) AS event_timestamp,
    CAST(NULL AS STRING) AS assigned_resource,
    CAST(NULL AS STRING) AS department_name
FROM {{ source('careflow', 'raw_ehr_events') }}