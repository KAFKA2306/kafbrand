# ブランド一式（第一増分・draft）

更新: 2026-12-25 / 状態: **draft**（オーナー承認前。正本ではない）

この領域は kafbrand の最初のブランド増分です。`canon/` と `rights/` の正本には触れていません。確定値は、オーナーの承認後に `canon/brand.yaml` と `canon/visual.yaml`（テンプレートは `templates/canon/`）へ転記します。

## 文書

| 文書 | 内容 |
| --- | --- |
| [brand-guide.md](brand-guide.md) | 色、キャラクター、声・文体、音楽、チャネル別の変えない核、開示と境界 |
| [experience-design.md](experience-design.md) | 中心の体験（自分の手で選び、次の変化が楽しみになる）と、その設計 |
| [comfyui-asset-spec.md](comfyui-asset-spec.md) | ComfyUI で作る素材の仕様（低 VRAM 方針、第一バッチ、来歴、権利、検証） |

## この増分で決めたこと・決めていないこと

- 採った案: 「選ぶ → 変わる → 次が楽しみ」の3拍を核にした、手帳（仮称）型の体験。詳細は [experience-design.md](experience-design.md)。
- 決めていない項目は、各文書の「未確認」に列挙しています。推測で値を埋めていません。
- 既存の記録と衝突した点: [identity-persona-draft §5-6](../canon-draft/identity-persona-draft.md) の (d)「普段は静かで、発見時だけ口が大きく開く」は、オーナーの「超明るく大きい口」と衝突するため、この増分では採っていません（口差分の検証条件は残しています）。

## 守ること

- 音声の正本（`canon/voice.yaml`、`pronunciation.tsv`）と、yt3 が使う音声の挙動は変えない。
- バイナリ（画像・音・モデル）はこの増分では追加しない。生成物は承認後に、manifest と rights ledger の登録を伴って扱う（`AGENTS.md`）。
- 既存の文書は書き換えない。この領域の文書だけを追加する。
