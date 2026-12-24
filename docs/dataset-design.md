# Dataset Design

更新: 2026-12-23 / v0.1（公開用スキャフォールド）

## 目的

1つの共通正本から、声（TTS/ASR）、ペルソナ、キャラクター2D、ブランド、3D/VRM、Live2D、音声連携アニメーションを一貫して展開するためのデータセット仕様。

**スコープ: 全用途・全bot** — 単一用途・単一アバターに閉じず、ローカル全botと全用途（個人用アシスタント、VRChat、配信・動画、ブランド、Web/Live2D/VRM/3Dなど）を同じ正本から展開・切替できる共通基盤を対象とする。外部キットは単一キャラ前提のものが多いため、そのまま正本にせず「共通コア＋用途別アダプタ」として評価する。

## 原則

1. **Single Source of Truth** — 名前・呼び方・世界観・口調・声・色・モチーフ・発音・権利は `canon/` を正本とする。
2. **Rights-first** — 既存の声・声優・画像・3D素材・フォント・BGMは、利用範囲と証跡を権利台帳に記録できないものを使わない。声は「方向性の参考（style reference）」と「許諾済み派生（licensed derivative）」を分離する。
3. **Provenance** — 生成AIの素材は、モデル/版、seed、prompt、LoRAハッシュ、workflow版、人手修正、利用可否を残す。
4. **Public / private split** — 生の声・顔写真・同意書・未公開素材・`local_only` は非公開管理。公開 repo には承認済みの正本・派生・メタだけを置く。
5. **Evaluation-first** — 作りながら基準を変えない。固定テストを学習・参照から分離する。
6. **Deterministic gates** — スキーマ検証、ハッシュ、重複、欠損、権利タグ、分割漏れ、発音一致、レンダリングチェックは自動スクリプトで行う。
7. **Shared viseme/expression map** — 音素、口形、VRM BlendShape、Live2D パラメータ、モーションの表情キーを共通語彙で対応付ける。
8. **All uses, all bots** — 共有ブランド・世界観・正本の上に、botごとのプロファイル（`canon/bots/<bot_id>.yaml`）と用途ごとのプロファイル（`canon/uses/<use_id>.yaml`）を置く。特定のランタイム・単一アバターにロックインせず、TTS/ASR・アバター・レンダラー・配信先は交換可能なアダプタにする。1つの正本変更が全bot・全用途へ伝播することを受け入れ条件とする。

## 正本とマニフェスト

```text
canon/
  identity.yaml
  world.yaml
  persona.md
  voice.yaml
  visual.yaml
  brand.yaml
  expression-viseme-map.yaml
  pronunciation.tsv           # 読み正本: 表示テキスト / 読みテキスト / 品詞・メモ
  cast.yaml                   # 看板キャラと共有キャスト、bot/用途への配役
  distribution.yaml           # 配布・出品メタデータ（BOOTH/VRChat/価格/VPM依存/対応表/返金/準拠法）
  bots/<bot_id>.yaml          # 役割・参照する persona/voice/visual・既定アバター・使える用途
  uses/<use_id>.yaml          # 出力先（web/Live2D/VRM/VRChat/Warudo/動画等）・対話形態・遅延目標
rights/
  ledger.yaml
datasets/<domain>/manifest.jsonl
evals/<domain>/
manifests/asset-lineage.jsonl
adapters/                      # ランタイム・レンダラー・配信先の交換可能な接続定義
```

### アセットマニフェスト最小項目

`id, domain, type, path, sha256, license_tag, rights_record_id, privacy, status, split, provenance, created_at, updated_at, notes`

`rights_record_id` は `rights/ledger.yaml` の `entries[].asset_id` を指す単一 ID とする。検証時に参照先がちょうど1件あることを要求し、未登録・重複を失敗にする。`license_tag` は表示用タグであり参照キーには使わない。provenance は全 asset で `source_asset, author, tool, model, version, seed, prompt, workflow, human_edits` を記録し、該当しない値は空欄にせず `none` または `not_applicable` と明記する。これは権利承認を意味しない。

現在の bot/use profile を横断する代表評価例（値の決定ではなく、固定テスト設計案）:

| Profile | Inspectable task | Artifact | Pass criterion |
|---|---|---|---|
| bot | 同一の短い挨拶入力を受け、bot の許可済み action と禁止境界を守って応答する | 入力、選択 action、出力テキスト、profile ID を含む JSONL event | action が `allowed_actions` に含まれ、禁止 action がなく、出力が固定 assertion を満たす |
| use | web 出力対象で同一 utterance を text と音声イベントへ渡す | `UtteranceEvent` JSON と生成物 manifest entry | schema 検証成功、対象が `output_targets` に含まれ、rights/provenance gate が通る |

例は profile の構造が示す役割（bot の action boundary、use の interaction/output target）に沿う。bot/use の owner-only 値はここで確定しない。

最小 fail-closed check は `scripts/validate_manifest_rights.py` で、`fixtures/manifest-validation/complete.json` が通り `incomplete.json` が失敗することを確認する。rights link は一致する rights `asset_id` が厳密に1件であること、provenance 9項目が非空であることを確認する。全体のゲートは `python scripts/validate_repo.py`（PR ごとに `.github/workflows/validate.yml` で実行）が行い、JSON/YAML の parse、`schemas/` への適合、`canon/voice.yaml` と権利台帳・来歴の相互参照、配布スコープの sha256 一致を検査する。

- `privacy`: `public` | `internal` | `local_only`
- `status`: `draft` | `review` | `approved` | `deprecated`
- `provenance`: `source_asset`, `author`, `tool`, `model`, `version`, `seed`, `prompt`, `workflow`, `human_edits`
- 来歴の逆引き（許諾撤回・差し替え用）: `upstream_ids[]` と `revoked_action`（`stop` / `regenerate` / `replace`）を `manifests/asset-lineage.jsonl` の必須項目にし、上流素材がNGになった時の影響範囲を即特定できるようにする。

### 発話イベント（音声・3D・Live2Dの共通形式）

```json
{
  "utterance_id": "utt_0001",
  "text": "こんにちは。",
  "kana": "コンニチワ",
  "phonemes": ["k", "o", "N", "n", "i", "ch", "i", "w", "a"],
  "visemes": [{"viseme": "A", "start_ms": 0, "end_ms": 120}],
  "start_ms": 0,
  "end_ms": 850,
  "emotion": "neutral",
  "intensity": 0.5,
  "motion_cue": null
}
```

## 1. 声（Voice / TTS・ASR）

### 正本（voice.yaml）

- 参考音源・声優・キャラクター名/URLと許諾区分（`style_reference_only` / `licensed_derivative`）
- 目標特性: 音域、話速、年齢感、明るさ/落ち着き、息遣い、語尾、アクセント、感情幅
- 発音辞書（`pronunciation.tsv`）: 固有名詞、ブランド名、単位、英単語、数字の読み
- 表記分離: 「字幕・表示テキスト」と「TTS入力テキスト」を分離し、表記と読みを `pronunciation.tsv` で対応付ける（例: `GO -> ジーオー`、`NAV -> エヌエーヴィー`、`Moderna -> モデルナ`）。固有名詞・英字・数字の誤読は読み辞書と ASR 回帰で守る。
- 禁止: 許諾のない声質模倣、なりすまし、クレジット偽装

### 収録仕様

- mono / 48 kHz 収録（配信用に 24 kHz 派生を保持）/ 16-bit 以上 / -18 dBFS 前後 / 前後 0.3–0.5 秒無音
- 1 文 2–10 秒、長文は 10–20 秒に分割。静かな部屋でマイク距離・ゲインを一定に保つ
- メタデータ: `id, speaker_id, script_id, split, text, kana, phonemes, style, emotion, speed, duration_sec, sample_rate, recorded_at, device, room, license_tag, privacy, sha256`
- train/valid/test は**セッション・話題・文型**で分離し、同一文の言い換えを跨がせない

### 台本ドメイン（段階収集）

| ドメイン | Pilot | v1 目標 |
|---|---|---|
| 音素バランス日本語 | 100 文 | 500–1,000 文 |
| ブランド・技術用語・数字・英字混じり | 30 文 | 100 文 |
| 日常会話・相槌 | 20 文 | 100 文 |
| 感情・演じ分け（neutral / happy / calm / surprised / shy / thinking / apologetic / excited） | 各 5 文 | 各 10–20 文 |
| 長文・早口・ささやき・間 | 各 2 本 | 各 10 本 |
| ASR 用の自然発話（読み上げでない説明・質問） | 20 文 | 100 文 |

### 評価

- TTS: 自然さ、聞き取りやすさ、キャラらしさ、抑揚、発音一致、同一 seed 再現性、長文安定性、失敗率、RTFx、初回/ウォーム時速度
- ASR: CER（strict / flex / kana）、固有名詞正答率、RTFx、ノイズ/マイク条件別
- 読み正本 `pronunciation.tsv` のエントリ: `canonical`（画面表記）/ `reading`（TTS用）/ `reading_alt`（別読み）/ `type`（企業名・ティッカー・指数・用語・数字・単位・略語）/ 数字・記号の読み / 同音異義メモ / 字幕表記。ティッカーは1文字ずつ読むか単語読みかを指定する
- 公開時のクレジット/開示、透かし・来歴方針を `voice.yaml` に記録
- ベースラインの chibi TTS/ASR（Apache-2.0）はモデル重み・生成WAVの同梱可（商用可）。配布時はLICENSE全文・NOTICE・モデルカードを同梱し、改変明記とAI生成音声の開示・来歴を残す

## 2. ペルソナ・ブランド（テキスト）

- 正本: 名前、別名、呼び方、一人称、二人称、口調、文末パターン、価値観、得意/苦手、関係性、世界観、禁止/境界、キャッチコピー、自己紹介（15秒 / 60秒 / 300字）
- データセット:
  - `persona_core` 20–50 本（正本 Q&A）
  - `dialogue_examples` 50–200 本（説明、雑談、励まし、断り、境界対応）
  - `brand_copy`（タグライン、OP/ED、告知、プロフィール、タイトル例）
  - `boundary_examples`（誇張・依存・権利・医療/投資/政治などの禁止と安全な返し）
  - `eval_holdout` 30 本固定（口調らしさ・正確性・キャラ崩れ）
- 品質基準: 正本間の矛盾なし、口調が例文化されている、TTS で正本を読み上げて不自然でない
- キャスト構成（`canon/cast.yaml`）: 看板キャラと補助役を先に確定する。全botが同一人物である必要はないが、**botごとに別オリジナルキャラを必須にしない**。bot/用途は共有キャストを参照し、役割差分（トーン・衣装・話速）で対応する。運用負荷と公開ブランドの分散を避けるため、キャラ数は少数に保つ。
- チャネル別派生規約（Surface Adapter、`brand.yaml` 内）: AIアシスタント（正確性・短応答）、YouTube/秒算マネー（誤認防止・免責・フック）、VRChat（近距離会話・負荷）、BOOTH（商用ライセンス表記）ごとに「変えない核（名前・価値観・NG線・ロゴ余白・HEX）」と「変えてよい要素（衣装・話速・丁寧度・BGM）」を分離する。
- 開示・なりすまし防止: `brand.yaml` と `rights/ledger` に `disclosure_policy`（合成声・AI補助の開示文）と `voice_impersonation_guard`（公開プロンプトでの実在声優名・連想タグ禁止リスト）を持たせ、自動ゲートで検査する。
- 免責・注記（金融・投資系チャネル等）: 「情報提供であり投資助言ではない」「個別銘柄は分析対象で売買推奨ではない」「投資判断は自己責任」「数値・出典は作成時点」を定型文で動画内・概要欄・固定コメント等に毎回表示し、訂正/更新方法とアフィリエイト・スポンサー・利益相反の開示ルールを定める。
- 数値・事実の来歴: 台本・図表の各数値に `source_type`（一次資料/二次資料/自社推定/未確認）、一次資料URL、基準日・取得日時、対象期間・通貨/単位、実績/予想/コンセンサス、調整有無、四捨五入を付ける。未確認・欠損は推測で埋めず「未確認/N/A」と明示するか出さない。ASRは発音・数値の公開ゲートに使わず人確認を必須にする（fail-closed）。

## 3. キャラクター 2D・ビジュアル

- 参照ボード: 正面/横/背面、顔アップ、髪、目、手、衣装、小物、シルエット、カラーパレット（HEX）、線幅/塗り/影、モチーフ
- オーナー公式配色（`docs/color-system.md`）: 主役=ラムネ水色 `#A8DDF4`、好み=パステルカラー、基本=白×主役色で明るく爽やか、サブ=白/シルバー/淡ラベンダー/淡ラムネ系。濃い背景・夜トーンとの折り合いは用途別アダプタで調整し、正本色は変えない
- 表情シート: neutral / joy / smile / anger / sad / surprise / shy / thinking / sleepy / troubled。オーナー要件「明るく強く大きな口」を口形・表情差分の検証項目に含める
- 衣装: 通常、配信用、季節/コラボ用のトグル差分。Layered PSD と 3D で同名規約
- 来歴: checkpoint/LoRA ハッシュ、seed、prompt/negative、ControlNet/参照画像、ComfyUI workflow版、人手修正、採用/却下理由、利用可否

## 4. 3Dモデル / VRM / VRChat

- ターゲット（v0 仮）: Unity 2022.3 系 / VRChat SDK 現行 / VRM 0.x か 1.0 を正本化 / PC優先（Quest対応は別ターゲット）/ ポリゴン・テクスチャ・シェーダ予算を明文化
- 既存アセットの棚卸し: `reuse` / `modify` / `rebuild` をアセット単位で決定
- データ: 参照画像/ターンアラウンド、身長・頭身、base mesh → retopo → UV → texture → rig → blendshape → physics → LOD
- BlendShape: VRM 標準表情、口形 A/I/U/E/O、まばたき/視線/眉。`expression-viseme-map` と一致
- 動作: 待機・配信・VRChatモーション、テストクリップ 10–30 秒、表情キー
- 検証: 4面レンダー、リグ可動域、表情差分、VRChatアップロード前チェック、マテリアル一覧、ライセンス
- メタデータ: `asset_id, stage, source_asset, author, license_tag, polycount, texture_size, blendshapes, bones, checksum, render_paths, status`

## 5. Live2D

- PSD レイヤ規約: `face`, `eye_L/R`, `brow_L/R`, `mouth`, `hair_front/back`, `body`, `arm_L/R`, `outfit`, `accessory`。左右・前後・描画順を統一
- パラメータ: `ParamEyeLOpen/ROpen`, `ParamEyeBallX/Y`, `ParamMouthOpenY`, `ParamMouthForm`, `ParamBrowLY/RY`, `ParamAngleX/Y/Z`, `ParamBodyAngleX/Y/Z`, `ParamBreath`, 髪/衣装物理、表情トグル
- データ: パーツ分けPSD、デフォーマー、パラメータ一覧、モーション/表情ファイル、`*.model3.json`、`*.cmo3`、書き出し（Web/Unity）、検証動画/GIF、Cubism版・ライセンス
- 音声連携: 音素→口形（A/I/U/E/O）、感情→表情プリセット、`UtteranceEvent` とリップシンクのタイムライン

## 6. アニメーション・音声連携

- `UtteranceEvent` を TTS/ASR 出力から生成し、3D（BlendShape）と Live2D（パラメータ）が同じイベントを消費する
- 評価: リップシンクずれ 80 ms 未満を目標、表情切替の破綻なし、長時間発話でドリフトなし
- プラットフォーム別マッピング: `expression-viseme-map` に VRChat viseme名、FXパラメータ/Animator、BlendShape名 + renderer path、Face Emoモード、Live2D Params、VRM BlendShape、SDK版、fallback を持たせる。
- 結合スモーク評価（`evals/integration/`）: 同一の10–15秒シナリオ（挨拶・説明・驚き・お断り）を「テキスト→TTS→音素/口形→Live2D/VRM」まで通す固定評価。声と顔の年齢感ズレ、性格と抑揚ズレ、リップシンク破綻を早期検出する。

## 7. 全用途・全bot 共通基盤（横断）

- **共通コア**: `canon/` 正本、権利台帳、`UtteranceEvent`、TTS/ASRバックエンド、アセットマニフェスト。
- **botプロファイル**: `bot_id`、役割、参照する persona/voice/visual、既定アバター、有効な用途、操作・発言の境界を持つ。全botが同一人物である必要はなく、共有ブランドから派生した複数キャラクター/バリエーションを許容する。
- **用途プロファイル**: 用途ごとに対話形態（常時アシスタント/配信/VRChat/動画/Web埋め込み）、出力先（Web 2D、Live2D、VRM、Warudo、VRChat、音声のみ）、必要な遅延・品質・権利条件を定義する。
- **アダプタ**: ランタイム（AITuberKit / Open-LLM-VTuber等の外部キットを含む）、レンダラー（Live2D/VRM/VRChat/Warudo）、トランスポート（ローカルHTTP/WS、YouTubeコメント、音声入出力）を交換可能にする。外部キットの独自形式を正本にしない。
- **受け入れ**: 1つの正本変更が全bot・全用途のアダプタへ伝播すること、1つのbotプロファイルを複数用途で同時に動かせること、外部キットを外しても正本・データ・評価が残ること。

## 8. 配布・VRChat/BOOTH展開（横断）

- **`canon/distribution.yaml`**: `release_channel, booth_shop_id/product_id, price_jpy, version/changelog, package_files[{name,sha256}], supported_unity, vrc_sdk_version, vpm_dependencies[{id,version,license}], supported_platforms, compat_matrix, setup_steps, support_contact, refund_policy, legal_jurisdiction`。
- 商品同梱の README/TERMS/CREDITS は `rights/ledger` から生成し、BOOTHページと二重管理しない。AI学習可否・改変・再配布・商用・クレジット位置を明記する。
- `rights/ledger` schema（`schemas/rights-ledger.schema.json`）の項目に合わせる。必須: `asset_id, domain, rights_holder, license_type, allowed_uses, derivative_allowed, commercial_allowed, status`。任意: `source_url, prohibited_uses, credit_text, credit_required, credit_placement, consent_evidence_ref, valid_from, valid_until, disclosure_policy, voice_impersonation_guard, notes`。購入前調査用の構造化項目: `purchase_status, confirmed_date, price_jpy, redistribution_allowed, modification_allowed, modification_conditions, ai_training, exclusive, platforms, cubism_version, vrm_version, author_confirmation_items`。未記載・不明は `"unknown"`。`license_name` は `license_type`、商用可否は `commercial_allowed` を使う。`license_version/url, territory, evidence_hash, source_asset_sha256, ai_generated, approval_status` は現schema外のため当面 `notes` / `consent_evidence_ref` に記録し、必要になったらschema拡張する。既製キットの調査例は `rights/kit-ledger-proposals-v0.yaml`。
- 既製 Live2D/VRM キットは再配布禁止・AI学習禁止が一般的なため正本素材にせず、既製アバター/比較用としてのみ台帳管理する。

## 9. 制作フェーズ

- **Phase 0: Inventory & Rights** — 既存アセット、参考声・声優、許諾状況の棚卸し。未登録素材は使わない。共通出力列: `asset_id, repo_or_path, owner_bot, format, license_status, quality_note, decision(reuse|modify|rebuild|drop), blocker`
- **Phase 1: Canon Core** — identity / world / persona / voice direction / visual direction / brand / cast / 権利台帳を**1枚の Canon Core ボード**にまとめてオーナー承認（個別確認を乱発しない）
- **Phase 2: Pilot Dataset（最初の公開パイロット）** — P0: 夜話アーカイブの既存固定キャスト1名（例: 月島なお）の2D表情・サムネと声の正本を刷新し、他2名を対照に既存の日次公開で14〜28日検証する（参照WAV/ビジュアルの権利確認を前提）。並行して秒算マネーのブランド・発音辞書を正本化（低コスト）。P1: KaihenFactory/Siroino向け3D/VRM 1体。P2: Live2Dは2D正本確定後、配信/トラッキングの具体企画が出たら着手。**3D/VRMとLive2Dを同時に作り込まない**。音声100文・2Dラフ・ブランドコピー20本を小さく試し、既存比の再生/保持率/制作時間・ブラインド試聴で判断する（統計的検出力が低い間は1指標で自動却下しない）
- **Phase 3: v1 Production** — 需要シグナル後: 音声500–1,000文、2D正本、3D/VRM 1体、Live2D 1体、表情/モーション、公開用パッケージと評価レポート。全用途・全bot共通基盤は維持しつつ、制作は段階的に展開する

## 10. 自動検証ゲート（0 token 目標）

- `validate_manifest`: 必須項目、重複ID、sha256、split混入、`local_only`の公開混入
- `validate_rights`: 台帳未登録、期限切れ、クレジット必須の混入
- `validate_pronunciation`: `pronunciation.tsv` の用語と正本/評価文の一致
- `validate_split`: 同一セッション/文型の train-test 漏れ
- `validate_viseme_map`: 音素/口形/BlendShape/Live2Dパラメータの対応漏れ
- `validate_disclosure`: 合成声/AI開示文の欠落、`voice_impersonation_guard` に載る実在声優名・連想タグの公開プロンプト混入
- `validate_revocation`: `upstream_ids[]` の逆引きで撤回済み・blocked素材の派生が残っていないか
- `render_check`: 3D 4面・表情差分、Live2Dパラメータ端値、破綻検出
- 1つでも失敗したら学習・公開に進まない
