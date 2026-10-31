

  create or replace view `careflow-project-511015`.`careflow_dataset_staging`.`stg_hospital_events`
  OPTIONS()
  as SELECT
    CAST(Case_ID AS STRING) AS case_id,
    CAST(Activity_Name AS STRING) AS activity_name,
    CAST(Timestamp AS TIMESTAMP) AS event_timestamp,
    CAST(NULL AS STRING) AS assigned_resource,
    CAST(NULL AS STRING) AS department_name
FROM `careflow-project-511015`.`careflow_dataset`.`raw_ehr_events`;

