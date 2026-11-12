

  create or replace view `careflow-project-511015`.`careflow_dataset_intermediate`.`int_ehr_events_processed`
  OPTIONS()
  as with staging as (
    select * from `careflow-project-511015`.`careflow_dataset_staging`.`stg_ehr_events`
),

enriched as (
    select
        case_id as event_id,
        case_id as patient_id,
        event_timestamp,
        date_trunc(event_timestamp, day) as event_date,
        event_type,
        department_name,
        event_details,
        'encounter' as event_category
    from staging
)

select * from enriched;

