-- cue_003 の来歴レコードが存在し、approved 状態を保っていることを検証
with cue as (
    select asset_id, entry_status
    from {{ ref('stg_rights__assets') }}
    where asset_id = 'asset_chibi_tts_torano_cue_003'
      and entry_status = 'approved'
)
select 1 as missing_or_invalid
where (select count(*) from cue) != 1
