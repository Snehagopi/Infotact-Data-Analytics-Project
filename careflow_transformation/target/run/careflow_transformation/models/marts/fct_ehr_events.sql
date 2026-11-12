
  
    

    create or replace table `careflow-project-511015`.`careflow_dataset_marts`.`fct_ehr_events`
      
    
    

    
    OPTIONS()
    as (
      with processed_events as (
    select * from `careflow-project-511015`.`careflow_dataset_intermediate`.`int_ehr_events_processed`
),

daily_summary as (
    select
        event_date,
        department_name,
        event_category,
        count(distinct patient_id) as total_patients,
        count(event_id) as total_events
    from processed_events
    group by 1, 2, 3
)

select * from daily_summary
    );
  