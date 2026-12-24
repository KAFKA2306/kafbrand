# ComfyUI 素材の仕様（v0.1 draft）

更新: 2026-12-25 / 状態: **draft**（オーナー承認前）

この文書は仕様だけを定める。この増分では、画像の生成・モデルの配布・バイナリの commit は行わない。

出典: [brand-guide.md](brand-guide.md)、[experience-design.md](experience-design.md)、[dataset-design.md §3・§6](../dataset-design.md)、[rights-policy.md](../rights-policy.md)、`schemas/asset-manifest.schema.json`、`schemas/rights-ledger.schema.json`、`AGENTS.md`。

## 1. 基本方針

- **VRAM は最小に抑える**（オーナーの制約）。目標は、低 VRAM の構成で素材が完走すること。
  - 一度に読み込むモデルは1つ。バッチは1。
  - VAE のデコードはタイル処理にする（提案）。
  - 動画モデルは、この増分の対象外。
  - 低 VRAM 向けの起動オプションは、使う ComfyUI の版で実機確認し、その結果を来歴に残す。未確認。
- 量子化（fp8、GGUF など）した重みは、版が変わるため来歴の `version` に含める。ライセンス確認を通すまで使わない。
- VRAM の上限は **10GB 以下**（オーナー指示、依頼記録 item 407）。10GB を超える重みは取得しない。使用 GPU の VRAM 容量は未確認。最小構成の具体値は、実機で測ってから決める。

## 2. 第一バッチの素材（draft）

ID は `manifest` の `id` に使う（`<domain>_<role>_<expression>_<version>` の形式。提案）。

| id（案） | 用途 | 表情キー（`visual.template`） | 出力 | 状態 |
| --- | --- | --- | --- | --- |
| `character_2d_front_joy_v1` | 標準の立ち絵。明るく大きな口 | `joy` | PNG、背景透過、正面 | draft |
| `character_2d_front_neutral_v1` | 真顔。意外さの一箇所に使う | `neutral` | PNG、背景透過、正面 | draft |
| `brand_bg_plain_v1` | 白〜主役色の無地背景。文字なし | なし | PNG、解像度は未確認（提案 1920×1080） | draft |
| `brand_notebook_page_v1` | 手帳の1ページ。空枠と空きマスだけ | なし | PNG、解像度は未確認 | draft |

- 2つの立ち絵（`joy` と `neutral`）は、同じ基準画像から作る。口以外は動かさない。
- 解像度と透過の要否は未確認。立ち絵の提案は 1024×1024（正方形）。

## 3. 生成のルール

- **文字は画像生成に描かせない。** 日本語の文字は、合成の段で入れる。手帳の見出しも同じ。
- 口の差分は、基準画像の口の領域だけをマスクして作る。マスクの外は変えない。
- 人物・既存キャラクター・特定の作家の画風の模倣を指示しない（提案）。
- 採用・却下の理由を残す（[dataset-design §3](../dataset-design.md)）。
- 手修正は内容を書く。なしの場合も「none」と明記する。

## 4. 来歴（素材ごとの必須項目）

`AGENTS.md` の必須項目（model、version、seed、prompt、LoRA hash、workflow version、human edits、allowed uses）に加え、次を記録する。

| 項目 | 記録の仕方 |
| --- | --- |
| `model`、`version` | ベースモデル名と版。量子化した重みは量子化の形式を含める |
| `seed` | 出力ごとの seed |
| `prompt`、negative prompt | 全文 |
| LoRA | 名前と sha256。使わない場合は `none` |
| ControlNet / 参照画像 | 使った場合は名前と出典。使わない場合は `none` |
| `workflow` | ワークフローファイルの名前、版、sha256 |
| `human_edits` | 手修正の内容。なしは `none` |
| 採用・却下 | 理由 |
| `allowed_uses` | 用途（公開、配布、学習の可否） |
| `rights_record_id` | `rights/ledger` の `asset_id`（1件だけ一致すること） |

manifest の `provenance` は、`schemas/asset-manifest.schema.json` の必須9項目（`source_asset, author, tool, model, version, seed, prompt, workflow, human_edits`）を埋める。上の追加項目は `provenance` の中に入れる（スキーマは追加項目を許す）。

## 5. 権利

- ベースモデルのライセンス（商用可否、再配布、出力の扱い）を `rights/ledger`（`domain: character_2d` など）に登録してから使う。
- LoRA を使う場合は、学習データの出典と権利を登録する。学習データに、顔写真、個人の写真、権利が未確認の画像を使わない（`AGENTS.md`）。
- 生成物は、manifest と rights ledger の両方に登録され、`status: approved` になるまで公開・学習に使わない（`rights-policy.md` 基本方針1）。
- 使うベースモデルは未選定。ライセンスは未確認。

## 6. 検証（受け入れ条件、提案）

- 来歴の必須項目が空でない。
- 口の差分: 口の領域の外の画素差が、閾値以下であること。閾値は検証で決める（未確認）。
- 主役色: 面の代表色が `#A8DDF4` から大きく逸れていない。許容差は未確認。
- 真顔と大きな口の判別は、人が目で確認する（自動判定は未確認）。
- 画像に文字がないこと（目視）。
- 権利: rights ledger の `status` が `approved` の素材だけを公開する。

## 7. リポジトリへの置き方

- バイナリ（PNG、PSD など）は、この増分の PR に含めない。
- リポジトリに置くのは、承認後の manifest エントリと rights ledger エントリ（YAML/JSON）だけ。
- 生成物の保管場所（非公開ストレージか外部か）は未確認。
- `.gitignore` は PNG を無視していない。生成物を作り始める時点で、保管方法を決めて `.gitignore` を更新する（ローカル専用の出力を増やす前に）。

## 8. 未確認

- 使用 GPU の VRAM 容量、ComfyUI の版、低 VRAM の起動オプション。
- ベースモデルの選定とそのライセンス。
- 解像度、透過の要否、書き出し形式（PNG 以外の要否）。
- 検証の閾値（口の差分、色の許容差）。
- 生成物の保管場所。
