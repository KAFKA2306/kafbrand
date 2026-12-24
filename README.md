# kafbrand

声・キャラクター・ブランド・3Dモデル・Live2Dのための**共通正本（Single Source of Truth）**。全用途・全botで共有し、用途ごと・botごとに派生できる共通基盤。

このリポジトリには、公開可能な正本・仕様・テンプレート・検証ルールだけを置きます。
個人の声の生録音、顔写真、同意書、未公開素材、`local_only` 指定のデータは**置きません**（非公開ストレージで別管理します）。

## Status

2026-12-23: initial scaffold。ブランド・キャラクターの実値はオーナー承認後に `canon/` へ確定します。
音声は仮の声（`canon/voice.yaml`、`chibi-tts-torano` / `torano`、`status: draft`）を置いています。その他の正本値は未確定です。

## Layout

```text
docs/                  共通方針・データセット設計・権利ポリシー・音声ライセンス束（docs/licenses/chibi-voice/）
templates/canon/       正本テンプレート（identity / world / persona / voice / visual / brand / viseme map / bot・use profile）
templates/rights/      権利・同意台帳テンプレート（ledger.template.yaml）
templates/distribution/ AI生成音声・画像の来歴テンプレート
templates/comfyui/     ComfyUI テンプレート（live2d-costume: 衣装・口形の骨組み。詳細は同ディレクトリの README.md）
schemas/               JSON Schema（データセット manifest / 権利台帳 / 発話イベント / 生成音声・画像の来歴）
canon/                 公開正本（voice.yaml のみ。他は未確定）
rights/                権利台帳の実体（chibi-voice-ledger-v0.yaml、kit-ledger-proposals-v0.yaml、comfyui-base-models-ledger-v0.yaml）
adapters/              ランタイム・レンダラー・配信先の交換可能な接続定義
datasets/              公開データセットの配置ルール（生データは置かない）
evals/                 固定評価セットと受け入れ基準のルール
fixtures/              検証スクリプト用の固定入力
scripts/               検証スクリプト（validate_repo.py が全体ゲート）
```

## 検証

```sh
python scripts/validate_repo.py
```

JSON/YAML の parse、`schemas/` への適合、`canon/voice.yaml` の権利台帳参照、来歴の sha256 と権利台帳の一致、配布スコープの sha256 とファイルの一致を検査する。ComfyUI テンプレートは、ノード定義・リンクの型・プレースホルダのみの入力・基盤モデルの権利台帳への記録を検査する。1つでも失敗したら学習・公開に進まない。PR では `.github/workflows/validate.yml` で同じ検査を実行する。

## Core rules

1. **One source of truth** — 名前・口調・発音・色・モチーフ・権利は `canon/` と `rights/`（テンプレートは `templates/rights/ledger.template.yaml`）を正本にし、各領域はそこから派生させる。
2. **Rights first** — 音源・声優・画像・3D素材・フォント・BGMは、利用範囲と証跡を権利台帳に記録できないものを使わない。既存の声・声優は「方向性の参考」と「許諾済み派生」を分離する。
3. **Provenance** — 生成AIを使った素材はモデル/版・seed・prompt・LoRA・workflow版・人手修正・利用可否を記録する。
4. **Public / private split** — public repo には公開可能なものだけ。個人音声・生データ・同意書・`local_only` は非公開側に置き、公開時は派生・承認済みのみを入れる。
5. **Evaluation first** — 作る前に固定の評価セットと合格条件を決め、テストを学習・参照から分離する。
6. **Shared viseme/expression vocabulary** — 音素・口形・VRM BlendShape・Live2D パラメータ・モーションの表情キーを `expression-viseme-map` で対応付ける。
7. **All uses, all bots** — 共有ブランド・世界観の上に、botプロファイル（`canon/bots/<bot_id>.yaml`）と用途プロファイル（`canon/uses/<use_id>.yaml`）を置く。外部キットは交換可能なアダプタとして扱い、特定ランタイム・単一アバターにロックインしない。

## Dataset design

- [docs/dataset-design.md](docs/dataset-design.md)
- [docs/rights-policy.md](docs/rights-policy.md)
- [schemas/](schemas/)
