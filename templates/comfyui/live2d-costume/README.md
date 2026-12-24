# Live2D 風 衣装・口形テンプレート（ComfyUI、骨組み v0.1）

状態: **draft**（オーナー承認前）。ADR 0048「Live2D 風テンプレート: 最初の一歩（骨組み）」の実装。実行は未実施（§7）。

この増分は、グラフ・入出力の形・来歴とライセンスの行を置く。素体、マスク、生成画像は含まない（非公開アセット。AGENTS.md）。

## 1. 範囲

- 入力: 素体（正面、振り向き）、服のマスク（正面、裏地）、口の領域マスク、口形の元（通常口、発見口）、seed と版。
- 出力: 正面、振り向き（裏地）、口形差分（通常口、発見口）。
- 範囲外: 実行時の生成（オフライン段だけを扱う）、動画、音声、説明図、ショート、面白系。

## 2. 2段構成（ADR 0048 の設計）

- オフライン段（一度だけ）: 素体から衣装候補を生成し、人が選んでレイヤーとして登録する。このテンプレートがこの段を担う。
- 実行時（毎回）: 生成しない。レイヤーの差し替えと着せ替えアニメだけを行う。実行時の実装はこの増分に含まない。

## 3. ノード（`workflow.api.json`、ComfyUI API 形式）

| node | class_type | 役割 |
| --- | --- | --- |
| 1, 2 | LoadImage | 入力: 素体の正面、素体の振り向き |
| 3, 4 | LoadImageMask | 入力: 服のマスク（正面）、裏地のマスク（振り向き）。channel は alpha |
| 5 | LoadImageMask | 入力: 口の領域マスク |
| 6, 7 | LoadImage | 入力: 口形の元（通常口、発見口） |
| 10 | UNETLoader | モデル: Z-Image-Turbo（bf16） |
| 11 | CLIPLoader | テキストエンコーダ: Qwen3-4B（type `lumina2`） |
| 12 | VAELoader | VAE: `ae.safetensors` |
| 20, 21, 22 | CLIPTextEncode | 正面の指示、裏地の指示、負の指示（空） |
| 30–34 | VAEEncode → KSampler → VAEDecode → ImageCompositeMasked → SaveImage | 正面。服のマスクの内側だけを差し替える |
| 40–44 | 同上 | 振り向き。裏地のマスクの内側だけを差し替える |
| 50–53 | ImageCompositeMasked → SaveImage（2組） | 口形差分。正面の出力に対し、口のマスクの内側だけを口形の元で置き換える。生成は使わない |

ADR の列挙からの差分（判断として記録する）:

- VAEEncode を足した。素体を条件にした KSampler（img2img）に必要なため。denoise は 0.5（未検証の初期値）。
- 口形差分は生成せず、マスク合成で作る。口以外の画素を変えないため（ADR の完了条件）。口形の元は kafbrand canon の口形表に従って人が用意する。
- 素体の振り向き（背面）入力を足した。ADR の入力表に無いが、振り向き出力に必要。背面素体の有無は未確認。

## 4. 入力と出力

- 入力の形: `inputs.example.yaml`（ダミー。パスの説明だけ）。キーは workflow の `INPUT <name>` と一致させる。
- 出力: ComfyUI の output の `live2d_costume/` に、front、turn、mouth_normal、mouth_discovery の 4 種。
- 来歴: `templates/distribution/generated-image-provenance.template.yaml`（1出力1 asset。スキーマは `schemas/generated-image-provenance.schema.json`）。音声の来歴テンプレートと同じ形で、画像用。
- 権利: 基盤モデルの台帳は `rights/comfyui-base-models-ledger-v0.yaml`。生成物には、manifest の行と rights ledger の行を両方付ける（AGENTS.md）。

## 5. 検証

`python scripts/validate_repo.py`（CI でも実行）が次を検査する:

- workflow のノード定義、リンクの存在、出力型と入力型の一致、入力ファイル名が `REPLACE_` のプレースホルダであること（実素材を置かない）。
- `inputs.example.yaml` と workflow の入力が一致すること。
- 使うモデルファイル名が、権利台帳の notes に記録されていること。
- 来歴テンプレートがスキーマに適合し、参照する workflow ファイルが存在すること。

検査しないこと: 出力画素の一致（口以外が変わらないこと）、VRAM、ライセンスの承認。これらは実行と人の確認が要る。

## 6. 完了条件（ADR 0048）

| 条件 | 状態 | 根拠 |
| --- | --- | --- |
| 素体1体で、正面・振り向き・口形の3種が出る。口以外は変わらない（マスクの外側が画素一致） | **いいえ（未実施）** | グラフは作成し構造検査は通過。実行していない（§7）。素材の入力もない |
| 各出力に来歴とライセンス行があり、validate が通る | **部分** | 来歴テンプレートと台帳行は作成し、validate は通過。実出力がないため、「各出力」の記録はまだない |
| GPU の空きがある時に1回、実機で動かし、VRAM のピークを記録する | **いいえ（未実施）** | GPU に空きがない（§7） |

## 7. 実行の判断と VRAM

- 確認時点（2026-12-25）: RTX 3060 12GB のうち 8086MiB が別プロセスで使用中、GPU 使用率 100%。空きは約 4.2GB。
- WSL の `~/ComfyUI`（版 0.50.0、commit `934c2c6`）の `models/` の下に、モデルファイルは置かれていない。
- 重みのファイルサイズ（HF API の実サイズ。計測値ではない）:
  - `z_image_turbo_bf16.safetensors` 12.31 GB（int8 版 6.20 GB、nvfp4 版 4.51 GB）
  - `qwen_3_4b.safetensors` 8.04 GB（fp8 版 5.63 GB、fp4 版 3.48 GB）
  - `ae.safetensors` 0.34 GB
- 空きの 4.2GB では、最小の UNet（nvfp4、4.51 GB）ですら単独で載らない。モデルの取得には数十 GB かかる。そのため、実行しなかった。
- 公式 model card（Tongyi-MAI/Z-Image-Turbo、card 本文）の記述: "fits comfortably within 16G VRAM consumer devices"。実測の数値はない。
- **VRAM のピーク: 未計測（UNVERIFIED）。**

## 8. ライセンスの確認状況

確認方法は、検索の要約ではなく、model card のメタデータ、LICENSE 原典、HF API のファイル情報と sha256。詳細は権利台帳の notes。

| 項目 | 確認したこと | 未確認・保留 |
| --- | --- | --- |
| Z-Image-Turbo（上流 Tongyi-MAI） | card のメタデータは apache-2.0 | **LICENSE ファイルが repo に無い**（main で 404、ファイル一覧にも無い）。UNVERIFIED |
| Z-Image-Turbo（再配布 Comfy-Org） | card のメタデータは apache-2.0。ファイルの sha256 を記録 | LICENSE ファイルが無い。上流の重みとの同一性（UNVERIFIED） |
| Qwen3-4B（テキストエンコーダ） | 上流 Qwen/Qwen3-4B の LICENSE は Apache License 2.0 の原典 | 再配布 Comfy-Org 版の重みと上流の同一性（UNVERIFIED） |
| `ae.safetensors`（FLUX の VAE） | 再配布 Comfy-Org 版の card は apache-2.0 | **同じ sha256 が FLUX.1-schnell（apache-2.0）と FLUX.1-dev（flux-1-dev-non-commercial-license）の両方にある**。どちらの条件が適用されるか未確認。両 repo とも gated で LICENSE 本文を取得できなかった。**商用利用は保留（オーナー判断。代替 VAE を含む）** |
| ComfyUI 本体 | WSL の checkout の LICENSE は GPL-3.0（版 0.50.0） | 配布の形態での義務の整理は未了（この増分では配布しない） |
| custom node | 使わない（コアノードのみ） | — |

## 9. その他の未確認（UNVERIFIED）

- 口形の配置（`ImageCompositeMasked` の x, y）。workflow では 0 のまま。実素材の口の位置で決める。
- denoise 0.5、steps 8、cfg 1.0、sampler `euler`、scheduler `simple`。上流 card は diffusers 用の値（9 ステップ、guidance 0.0）で、ComfyUI での値の対応は実行で確認する。
- 公式の ComfyUI 例（`z_image` の例画像）に埋め込まれたワークフローの設定。テキストからは取れなかった。
- 背面素体の有無。
- 入力画像の寸法の制約（VAE の倍数）と透過の要否。
- マスクが顔・口・髪を含まないこと。この検査は自動化していない（人が確認する）。
- 生成物の保管場所（非公開ストレージか外部か）。`.gitignore` は、生成物を置く時点で更新する。
