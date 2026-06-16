{{ config(materialized='view') }}

with source_data as (
    select * from {{ source('raw_uk_data', 'hospital_wait_times') }}
)

select
    id as fact_id,
    initcap(hospital_name) as hospital_name,
    initcap(region) as region_name,
    lower(department) as department_group,
    waiting_time as waiting_time_minutes,
    record_date,
    -- Add our data lineage tracking timestamp
    current_timestamp as dbt_processed_at
from source_data