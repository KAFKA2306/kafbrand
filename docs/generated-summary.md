# kafbrand 自動生成サマリー

このファイルは `dbt/build_and_export.py` が DuckDB (`dbt/kafbrand.duckdb`) の mart から自動生成します。手で編集しないでください。

## 全体状況 (`mart_kafbrand_overview`)

| 指標 | 値 |
| --- | ---: |
| `active_voice_model` | chibi-tts-torano/torano |
| `brand_decisions_total` | 6 |
| `pronunciation_eval_cases` | 19 |
| `rights_assets_approved` | 8 |
| `rights_assets_commercial_hold` | 4 |
| `rights_assets_total` | 12 |

## 権利台帳一覧 (`mart_rights_catalog`)

| アセットID | 分野 | 状態 | 商用可 | ライセンス | 出典ファイル |
| --- | --- | --- | --- | --- | --- |
| `asset_chibi_tts_torano_cue_001` | voice | approved | 可 | project-generated-output (model: Apache- | `chibi-voice-ledger-v0.yaml` |
| `asset_chibi_tts_torano_cue_002` | voice | approved | 可 | project-generated-output (model: Apache- | `chibi-voice-ledger-v0.yaml` |
| `asset_chibi_tts_torano_cue_003` | voice | approved | 可 | project-generated-output (model: Apache- | `chibi-voice-ledger-v0.yaml` |
| `asset_chibi_tts_torano_cue_004` | voice | approved | 可 | project-generated-output (model: Apache- | `chibi-voice-ledger-v0.yaml` |
| `asset_chibi_tts_torano_cue_005` | voice | approved | 可 | project-generated-output (model: Apache- | `chibi-voice-ledger-v0.yaml` |
| `asset_chibi_tts_torano_model_001` | voice | approved | 可 | Apache-2.0 | `chibi-voice-ledger-v0.yaml` |
| `asset_chibi_voice_docs_bundle_001` | other | approved | 可 | project-doc (public repo) | `chibi-voice-ledger-v0.yaml` |
| `asset_chibi_voice_third_party_license_bundle_001` | other | approved | 可 | Apache-2.0 | `chibi-voice-ledger-v0.yaml` |
| `asset_comfy_flux_ae_vae_001` | other | draft | 保留/不可 | UNVERIFIED（同一バイト列が FLUX.1-dev（license_na | `comfyui-base-models-ledger-v0.yaml` |
| `asset_comfy_qwen3_4b_text_encoder_001` | other | draft | 保留/不可 | Apache-2.0（上流 Qwen/Qwen3-4B の LICENSE 原典 | `comfyui-base-models-ledger-v0.yaml` |
| `asset_comfy_z_image_turbo_unet_bf16_001` | other | draft | 保留/不可 | Apache-2.0（model card メタデータのみ。LICENSE ファ | `comfyui-base-models-ledger-v0.yaml` |
| `asset_kafbrand_haruka_character_design_001` | character_2d | draft | 保留/不可 | UNVERIFIED（新規制作の設計。権利の帰属と契約形態は未確認） | `haruka-character-ledger-v0.yaml` |

## 音声発音評価 (`mart_voice_eval_status`)

| カテゴリ | 件数 | カナ一致 | 差分あり |
| --- | ---: | ---: | ---: |
| brand | 5 | 3 | 2 |
| finance | 14 | 7 | 7 |
