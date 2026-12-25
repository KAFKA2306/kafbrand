select
    asset_id,
    source_file,
    domain,
    entry_status,
    commercial_allowed,
    license_type,
    rights_holder,
    confirmed_date,
    source_url,
    notes
from {{ ref('stg_rights__assets') }}
