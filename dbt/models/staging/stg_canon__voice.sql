select
    voice_key,
    status,
    language,
    voice_status,
    engine,
    model,
    model_version,
    speaker_id,
    rights_ledger_asset_id,
    case
        when prohibited_imitations = 'true' then true
        when prohibited_imitations = 'false' then false
        else null
    end as prohibited_imitations,
    case
        when synthetic_voice_notice = 'true' then true
        when synthetic_voice_notice = 'false' then false
        else null
    end as synthetic_voice_notice,
    credit_text
from {{ ref('raw_voice_config') }}
