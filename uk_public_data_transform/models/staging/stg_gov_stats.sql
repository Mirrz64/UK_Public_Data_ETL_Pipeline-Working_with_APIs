{{ config(materialized='view') }}

with source_data as (
    select * from {{ source('raw_uk_data', 'gov_stats') }}
)

select
    id as fact_id,
    lower(dataset_name) as dataset_name,
    initcap(region) as region_name,
    metric_name,
    metric_value,
    record_date,
    -- Add a data lineage timestamp so we know when dbt processed it
    current_timestamp as dbt_processed_at
from source_data