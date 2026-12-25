select
    decision_id,
    topic,
    decision_value,
    status,
    source_doc,
    nullif(notes, '') as notes
from {{ ref('raw_brand_decisions') }}
