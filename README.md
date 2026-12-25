# kafbrand

声・キャラクター・ブランド・3Dモデル・Live2Dのための**共通正本（Single Source of Truth）**です。
このリポジトリには公開可能な正本・仕様・テンプレート・検証ルールだけを置きます（個人の生録音・顔写真・同意書・`local_only` データは置きません）。

## いま確認する場所（最短導線）

| 知りたいこと | 開く場所 |
| --- | --- |
| 全体状況・権利/音声の最新集計 | [docs/generated-summary.md](docs/generated-summary.md)（dbt/DuckDB 自動生成） |
| 全体の目次（OKF v0.3） | [index.md](index.md) |
| 看板キャラ・ブランド・体験設計 | [docs/brand/README.md](docs/brand/README.md) |
| 現在の仮の声（yt3 が参照する正本） | [canon/voice.yaml](canon/voice.yaml) |
| 権利台帳（音声・ComfyUI基盤・キャラ） | [rights/](rights/) |
| 発音の評価結果 | [evals/pronunciation-regression-eval-v0.tsv](evals/pronunciation-regression-eval-v0.tsv) |

## 検証とビルド

```sh
# JSON/YAML・スキーマ・権利台帳・ComfyUIテンプレートの検証
uv run --with jsonschema --with pyyaml python scripts/validate_repo.py

# dbt (DuckDB) 正本ビルドとサマリー出力
uv run --with pyyaml --with duckdb --with dbt-duckdb python dbt/build_and_export.py
```

PR では `.github/workflows/validate.yml` で `scripts/validate_repo.py` を自動実行します。

## フォルダの役割

```text
canon/        公開正本（voice.yaml。yt3 参照契約のため変更注意）
rights/       権利台帳の実体（chibi-voice / comfyui-base-models / haruka / kit-proposals）
dbt/          DuckDB 正本（build_and_export.py で seeds -> staging -> intermediate -> marts）
docs/         方針・ブランド設計（brand/）・色（color-system.md）・ライセンス束（licenses/）・自動生成サマリー
evals/        固定評価セット（発音回帰評価）
schemas/      JSON Schema
templates/    正本・権利・来歴・ComfyUI のテンプレート
scripts/      検証スクリプト（validate_repo.py が全体ゲート）
adapters/     接続定義
datasets/     公開データセット配置ルール（生データは置かない）
fixtures/     検証用固定入力
```

## 基本ルール

1. **One source of truth** — 名前・口調・発音・色・モチーフ・権利は `canon/` と `rights/` を正本にし、集計と確認表は `dbt/` から生成する。
2. **Rights first** — 利用範囲と証跡を権利台帳に記録できない素材は使わない。`ae.safetensors` のように商用可否が未解消のものは保留にする。
3. **Provenance** — 生成AI素材はモデル/版・seed・prompt・LoRA・workflow版・人手修正・利用可否を記録する。
4. **Public / private split** — public repo には公開可能なものだけ。個人音声・生データ・同意書・`local_only` は置かない。
