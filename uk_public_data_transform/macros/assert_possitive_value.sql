{% test assert_positive_value(model, column_name) %}

with validation_errors as (
    select
        {{ column_name }} as invalid_field
    from {{ model }}
    where {{ column_name }} < 0
)

select *
from validation_errors

{% endtest %}