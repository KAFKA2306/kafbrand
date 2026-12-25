-- FLUX.1 ae.safetensors の商用保留（ambiguity 未解消）が誤って true に変わっていないことを検証
select asset_id, commercial_allowed
from {{ ref('stg_rights__assets') }}
where asset_id = 'asset_comfy_flux_ae_vae_001'
  and commercial_allowed is distinct from false
