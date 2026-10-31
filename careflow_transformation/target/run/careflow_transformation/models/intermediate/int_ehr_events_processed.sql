

  create or replace view `careflow-project-511015`.`careflow_dataset_intermediate`.`int_ehr_events_processed`
  OPTIONS()
  as with staging as (
    select * from `careflow-project-511015`.`careflow_dataset_staging`.`stg_ehr_events`
),

enriched as (
    select
        event_id,
        patient_id,
        event_timestamp,
        date_trunc('day', event_timestamp) as event_date,
        event_type,
        department_name,
        event_details,
        case 
            when lower(event_type) like '%admission%' or lower(event_type) like '%encounter%' then 'clinical_encounter'
            when lower(event_type) like '%lab%' or lower(event_type) like '%test%' then 'diagnostic'
            when lower(event_type) like '%medication%' or lower(event_type) like '%prescription%' then 'pharmacy'
            else 'general_operation'
        end as event_category
    from staging
)

select * from enriched;

