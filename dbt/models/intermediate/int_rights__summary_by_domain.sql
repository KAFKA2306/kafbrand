select
    domain,
    count(*) as total_assets,
    sum(case when entry_status = 'approved' then 1 else 0 end) as approved_assets,
    sum(case when entry_status = 'draft' then 1 else 0 end) as draft_assets,
    sum(case when commercial_allowed = true then 1 else 0 end) as commercial_ok_assets,
    sum(case when commercial_allowed = false then 1 else 0 end) as commercial_hold_assets,
    sum(case when commercial_allowed is null then 1 else 0 end) as commercial_unknown_assets
from {{ ref('stg_rights__assets') }}
group by domain
