SELECT
    CAST(case_id AS STRING) AS case_id,
    CAST(activity AS STRING) AS activity_name,
    CAST(timestamp AS TIMESTAMP) AS event_timestamp,
    CAST(resource AS STRING) AS assigned_resource,
    CAST(department AS STRING) AS department_name
FROM {{ source('hospital_raw', 'raw_ehr_events') }}