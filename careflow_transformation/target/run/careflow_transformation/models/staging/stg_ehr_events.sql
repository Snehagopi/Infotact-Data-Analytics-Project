

  create or replace view `careflow-project-511015`.`careflow_dataset_staging`.`stg_ehr_events`
  OPTIONS()
  as with source as (
    select * from `careflow-project-511015`.`careflow_dataset`.`raw_ehr_events`
),

renamed as (
    select
        cast(event_id as string) as event_id,
        cast(patient_id as string) as patient_id,
        cast(timestamp as timestamp) as event_timestamp,
        lower(event_type) as event_type,
        cast(department as string) as department_name,
        cast(details as string) as event_details
    from source
)

select * from renamed;

