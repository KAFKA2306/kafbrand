# Identity / Persona 下書き（承認待ち）

> status: draft。オーナー承認後に `canon/identity.yaml` と `canon/persona.md` へ転記する。この文書は正本ではない。
> 出典: `docs/color-system.md`、`docs/dataset-design.md`、`evals/pronunciation-regression-eval-v0.tsv`、`rights/kit-ledger-proposals-v0.yaml` など既存記録。値のうち「既存記録」と書いたもの以外は提案。

## 1. 看板キャラクターの候補（cast）

既存キャストのうち、夜話アーカイブの `月島なお`（yawa `nao`）を看板の第一候補とする。理由は、既に名前・読みが発音評価に入っていること、夜話アーカイブのP0（2D表情・サムネ・声の刷新）で使う計画があること。

| 候補 | 既存記録 | 状態 |
| --- | --- | --- |
| 月島なお（yawa `nao`） | 夜話キャスト名。色はアンバー×フォレストグリーン | 看板の第一候補（未決） |
| 白瀬しずく（`shizuku`） | 夜話キャスト。紺黒×スレートブルー。読み「シラセ」かは要確認 | 補助役の候補（未決） |
| 日向はるか | 夜話キャスト名（読みの記録は発音評価にあり） | 補助役の候補（未決） |

決めること: 看板を1体にするか、少数の共有キャストにするか。既存キャストの色を `#A8DDF4` の体系へ刷新するか（`docs/color-system.md` 5. のとおり対象キャストごとにオーナー確認）。

## 2. identity（`canon/identity.yaml` の転記案）

```yaml
schema_version: "0.1"
status: draft
name: ""                  # 未決。候補: 月島なお（看板を決めた場合）
aliases: []
pronouns:
  first_person: ""        # 未決
  second_person: ""       # 未決
  viewer_address: ""      # 未決
tagline: ""               # 未決
intro:
  short_15s: ""           # 未決
  medium_60s: ""          # 未決
  bio_300: ""             # 未決
official_links: []
notes: "下書き。看板の名前・一人称・キャッチコピーはオーナー決定後に記入。"
```

## 3. persona（`canon/persona.md` の下書き骨子）

核・話し方・境界の項目名はテンプレート（`templates/canon/persona.template.md`）に従う。中身は未決で、次の既存記録のみ反映する。

- **色・見た目の方向**: 主役色はラムネ水色 `#A8DDF4`。白・シルバー・淡ラベンダー・淡ラムネ系を補助に使い、基本は白×主役色で明るく爽やかに寄せる（`docs/color-system.md`）。
- **表情の要件**: 「明るく強く大きな口」（オーナー要件、`visual.template.yaml`）。表情シートは neutral / joy / smile / anger / sad / surprise / shy / thinking / sleepy / troubled（`docs/dataset-design.md` §3）。
- **境界（既存方針）**: 権利・プライバシー上の禁止は、台帳に無い素材・声・名前を公開しないこと（`docs/rights-policy.md`）。合成声であることの開示と、実在声優名の模倣禁止（`disclosure_policy` / `voice_impersonation_guard`）。

未決（オーナー確認）:
- 一言の性格、価値観、長所と弱点
- 一人称・二人称・口調・文末パターン
- 避ける言い方、やってはいけないこと

## 4. オーナー確認項目（順番に）

1. 看板を1体にするか、共有キャストにするか
2. 看板の名前と読み（月島なおのままか）
3. 白瀬の読み（シラセ / シロセ）
4. 既存キャストの色を刷新するか
5. 一言の性格・口調・一人称

確認が取れた項目から、`canon/` へ転記する（1つずつ個別に聞くのではなく、Canon Core ボードにまとめて承認を取る方針。`docs/dataset-design.md` Phase 1）。
