{{ config(
    materialized='incremental',
    unique_key='metric_hash_id'
) }}

with aggregated_gov_stats as (
    select
        region_name,
        record_date,
        metric_name as gov_metric_name,
        avg(metric_value) as avg_gov_metric_value
    from {{ ref('stg_gov_stats') }}
    
    {% if is_incremental() %}
    -- Only pull data newer than the max date already in our target table
    where record_date >= (select max(record_date) from {{ this }})
    {% endif %}

    group by 1, 2, 3
),

aggregated_wait_times as (
    select
        region_name,
        record_date,
        department_group,
        avg(waiting_time_minutes) as avg_waiting_time_minutes,
        count(distinct hospital_name) as total_hospitals_reporting
    from {{ ref('stg_hospital_wait_times') }}

    {% if is_incremental() %}
    -- Same logical boundary condition applied to hospital data
    where record_date >= (select max(record_date) from {{ this }})
    {% endif %}

    group by 1, 2, 3
)

select
    {{ dbt_utils.generate_surrogate_key(['w.region_name', 'w.record_date', 'w.department_group', 'g.gov_metric_name']) }} as metric_hash_id,
    w.region_name,
    w.record_date,
    w.department_group,
    w.avg_waiting_time_minutes,
    w.total_hospitals_reporting,
    g.gov_metric_name,
    g.avg_gov_metric_value,
    current_timestamp as dbt_transformed_at
from aggregated_wait_times w
inner join aggregated_gov_stats g 
    on w.region_name = g.region_name 
    and w.record_date = g.record_date