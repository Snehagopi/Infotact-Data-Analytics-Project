
SELECT
    Case_ID,
    Activity_Name,
    Timestamp
FROM `careflow-project-511015.careflow_dataset.stg_ehr_logs`
ORDER BY
    Case_ID ASC,
    Timestamp ASC;
