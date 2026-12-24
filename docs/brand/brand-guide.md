# kafbrand ブランドガイド（v0.1 draft）

更新: 2026-12-25 / 状態: **draft**（オーナー承認前。正本ではない）

出典: オーナーの好み（2026-12-25 の回答）、[docs/color-system.md](../color-system.md)、[identity-persona-draft](../canon-draft/identity-persona-draft.md) §5-6、[brand.template.yaml](../../templates/canon/brand.template.yaml)、[visual.template.yaml](../../templates/canon/visual.template.yaml)、[rights-policy.md](../rights-policy.md)。

このガイドは見た目・声・音・境界を定める。中心の体験は [experience-design.md](experience-design.md) に書く。

## 1. 一文の約束

> 自分の手で選ぶと、次の変化が楽しみになる。

この一文に合わない見た目・演出・音は採らない。

## 2. 色

| 役割 | 値 | 状態 |
| --- | --- | --- |
| 主役色 | `#A8DDF4`（ラムネ水色） | オーナー確定（`docs/color-system.md`） |
| 基本の地 | `#FFFFFF`（白） | オーナー指定（白ベース） |
| 文字色 | `#1F2A36`（提案） | 提案。白地とのコントラスト 14.56:1 |
| サブ色（シルバー、淡ラベンダー、淡ラムネ系） | HEX 未確認 | オーナーは系統だけ指定。値は未決 |

コントラストは WCAG の相対輝度式で計算した値（提案の確認用）。

使い方（提案）:

- `#A8DDF4` は面・縁取り・アクセントに使い、**文字色にしない**。白地との対比は 1.47:1 で、文字には足りない。文字は `#1F2A36` を使う。
- 白地の上で `#A8DDF4` だけの輪郭は見えにくい（1.47:1）。輪郭が要る図形は、`#1F2A36` の細線を併用するか、面積で見せる。
- 「明るく爽やか」は白×主役色で作る。主役色より彩度の強い色を増やさない。
- 夜トーンの背景（夜話アーカイブなど）では、正本色を変えず、背景・照明・サムネのコントラストで調整する（[color-system.md](../color-system.md) の適用規則4）。

## 3. キャラクター

- 立ち位置: 画面の中心にいる。超明るく、強く、大きく見せる。
- 口: 大きい口を基本にする（オーナーの好み。`visual.template.yaml` の「明るく強く大きな口」）。
- 標準の表情は `joy`（明るく大きな口）。
- **意外さは一箇所だけ**: 真顔（`neutral`）のまま突拍子もないことが起きる、というギャップ。体験の中の「変わる」の拍で使う（[experience-design.md](experience-design.md) §4）。他の場面で表情を崩す意外さは足さない。
- 口形の差分（口以外を動かさない）の検証条件は、[identity-persona-draft §6.1](../canon-draft/identity-persona-draft.md) を引き継ぐ（改定済み: 基本口と真顔の2種類）。
- 看板キャラは **日向はるか**（オーナーの選定、依頼記録 item 404）。設計の下書きは [haruka-character-design.md](haruka-character-design.md)。既存キャストの色の刷新は、看板とは別に未確認。

## 4. 声と文体（ナレーター）

- 仮の声は `canon/voice.yaml`（torano、`status: provisional`）。この増分では変更しない。
- 声の目標特性（音域、話速、年齢感など）は未確定。`voice.yaml` の `target_traits` は空欄のまま。
- 文体:
  - 説明は具体的な場面から入る（例: 「机に同じ箱が二つ並んでいる」）。抽象的な前置きから入らない。
  - 何と比べているかが一目で分かる図を一枚添える。比較対象の名前を図の中に書く。
  - 演出テンプレ（定型の導入、フック、締めの型）を並べない。演出は [experience-design.md](experience-design.md) の3拍に従う。
- 表記と読みは `pronunciation.tsv` を正本とする（既存のまま）。

## 5. 音楽（BGM）

ナレーターの声とは別の音として扱う。

- テンポ: 120〜160 BPM（オーナーの指定）
- ジャンル: 四つ打ち。ユーロビート／レイヴ系（オーナーの指定）
- 役割: 体験の「変わる」の拍を支える。ナレーションとかぶせる場合は、声を聞き取れる音量にする（具体の音量比は未確認）。
- 権利: 生成・購入・許諾のどれでも、`rights/ledger`（`domain: bgm`）に登録してから使う（[rights-policy.md](../rights-policy.md)）。
- プロンプトや指示に、実在の作家名・曲名・連想タグを入れない（提案。`voice_impersonation_guard` の考え方を音楽にも当てる）。

未確認: 具体的な BPM の目標、曲の長さ、音量比、制作手段（生成・購入・許諾のどれか）。

## 6. チャネル別の変えない核

[brand.template.yaml](../../templates/canon/brand.template.yaml) の `surface_adapters` に合わせる。チャネルごとに「変えない核」と「変えてよい要素」を分ける。

| チャネル | 変えない核（提案） | 変えてよい要素（提案） |
| --- | --- | --- |
| AIアシスタント | 主役色と白地、一文の約束 | 話速、丁寧さ |
| 秒算マネー（投資系の動画） | 主役色と白地、免責・注記の定型（[dataset-design §2](../dataset-design.md)） | 衣装、BGM、テンポ |
| VRChat | 主役色と白地、大きな口の表情要件 | 衣装、近距離での話し方 |
| BOOTH（配布物） | 主役色と白地、クレジット表記、AI学習・再配布の条件 | 配布パッケージの構成 |

## 7. 開示と境界

- AI生成素材・合成音声の開示は、公開前に確定する。既存の文言候補は `docs/licenses/chibi-voice/provenance-example.yaml` の `disclosure_text`。`brand.yaml` の `disclosure_policy` は未確定。
- 実在の声優名・著名人名・連想タグを、公開用プロンプトに入れない（`voice_impersonation_guard`）。
- 個人の顔写真、特定できる人物・店舗を素材に入れない（`AGENTS.md`）。
- 権利が台帳に登録されていない素材は使わない（`rights-policy.md` 基本方針1）。

## 8. 未確認（オーナーに確認する項目）

1. 体験の「選ぶ」のは視聴者か。この増分は視聴者と読んでいる（[experience-design.md](experience-design.md)）。
2. 看板キャラ: 名前と読み、1体か共有キャストか。
3. サブ色の HEX（シルバー、淡ラベンダー、淡ラムネ系）。
4. 書体（見出し・本文）。
5. 「真顔の意外さ」の具体。どんな突拍子もないことが起きるかは未決。
6. 手帳の名称（仮称「ラムネ手帳」）。
7. BGM の BPM 目標値、音量比、制作手段。
8. identity draft §5(d) の改定（明るい大きな口を基本、真顔を一箇所の意外さにする）は、オーナー承認済み（2026-12-25）。改定の文面はオーナーが確認すること。
9. 1億円の収益化目標の経路と数値根拠。（既存の記録にある経路は BOOTH と秒算マネーのみ。数値は未確認）
