-- reports layer = relatório final
select
    country,
    count(*) as total_customers
from {{ ref('stg_customers') }}
group by country
order by total_customers desc
