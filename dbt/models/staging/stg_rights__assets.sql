select
    asset_id,
    source_file,
    ledger_status,
    domain,
    rights_holder,
    license_type,
    case
        when commercial_allowed = 'true' then true
        when commercial_allowed = 'false' then false
        else null
    end as commercial_allowed,
    derivative_allowed,
    redistribution_allowed,
    entry_status,
    try_cast(nullif(cast(confirmed_date as varchar), '') as date) as confirmed_date,
    try_cast(nullif(price_jpy, '') as integer) as price_jpy,
    nullif(source_url, '') as source_url,
    credit_required,
    nullif(notes, '') as notes
from {{ ref('raw_rights_assets') }}
