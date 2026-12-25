select
    case_id,
    category,
    original_text,
    spoken_tts,
    expected_kana,
    "asr_text_baseline_2026-12-23" as asr_text_baseline,
    "asr_kana_baseline_2026-12-23" as asr_kana_baseline,
    kana_match_baseline,
    nullif(notes, '') as notes
from {{ ref('raw_pronunciation_eval') }}
