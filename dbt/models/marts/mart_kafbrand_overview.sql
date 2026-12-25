select 'rights_assets_total' as metric_key, cast(count(*) as varchar) as metric_value
from {{ ref('stg_rights__assets') }}
union all
select 'rights_assets_approved', cast(sum(case when entry_status = 'approved' then 1 else 0 end) as varchar)
from {{ ref('stg_rights__assets') }}
union all
select 'rights_assets_commercial_hold', cast(sum(case when commercial_allowed = false then 1 else 0 end) as varchar)
from {{ ref('stg_rights__assets') }}
union all
select 'pronunciation_eval_cases', cast(count(*) as varchar)
from {{ ref('stg_evals__pronunciation') }}
union all
select 'brand_decisions_total', cast(count(*) as varchar)
from {{ ref('stg_brand__decisions') }}
union all
select 'active_voice_model', max(model || '/' || speaker_id)
from {{ ref('stg_canon__voice') }}
