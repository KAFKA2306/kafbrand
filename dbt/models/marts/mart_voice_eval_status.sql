select
    category,
    count(*) as total_cases,
    sum(case when kana_match_baseline = 'match' then 1 else 0 end) as match_cases,
    sum(case when kana_match_baseline = 'diff' then 1 else 0 end) as diff_cases
from {{ ref('stg_evals__pronunciation') }}
group by category
