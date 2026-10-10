SELECT
    COUNT(*) AS total_rows,
    COUNTIF(Case_ID IS NULL OR TRIM(Case_ID) = '') AS missing_case_id,
    COUNTIF(Activity_Name IS NULL OR TRIM(Activity_Name) = '') AS missing_activity,
    COUNTIF(Timestamp IS NULL) AS missing_timestamp
FROM `careflow-project-511015.careflow_dataset.stg_ehr_logs`;