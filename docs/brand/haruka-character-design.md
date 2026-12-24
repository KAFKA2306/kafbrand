# 看板キャラクター「日向はるか」の設計（v0.1 draft）

更新: 2026-12-25 / 状態: **draft**（オーナー承認前。正本ではない）

看板キャラは日向はるかに決まった（オーナーの選定、依頼記録 item 404）。この文書は、その見た目・意外さ・操作の体験・VRAM 上限・権利の下書きを定める。正本（`canon/`）と `rights/` の登録は行わない。登録はオーナー承認の後に行う。

出典: [brand-guide.md](brand-guide.md)、[experience-design.md](experience-design.md)、[color-system.md](../color-system.md)、[identity-persona-draft §5-6](../canon-draft/identity-persona-draft.md)、[comfyui-asset-spec.md](comfyui-asset-spec.md)、[live2d-costume テンプレート](../../templates/comfyui/live2d-costume/README.md)、[rights-policy.md](../rights-policy.md)。

## 1. 既存の記録と不足

リポジトリにある日向はるかの記録は次のだけ。

| 記録 | 出典 | 内容 |
| --- | --- | --- |
| 名前 | [identity-persona-draft §1](../canon-draft/identity-persona-draft.md) | 夜話アーカイブのキャスト名。補助役の候補として挙がっていた |
| 読み | [pronunciation.template.tsv](../../templates/canon/pronunciation.template.tsv)（`ヒナタハルカ`） | 「読みは要確認（characters.json に記載なし）」 |
| 発音評価の文 | [pronunciation-regression-eval-v0.tsv](../../evals/pronunciation-regression-eval-v0.tsv)（`brand_02_yawa_cast`） | 名前が文中に含まれる。読みの正解として使われている |

**不足（推測で埋めていない）:**

- 性格、一人称、口調、年齢感、価値観（identity-persona-draft §3 は未決）。
- 見た目の基準画（素体）、髪、目、シルエット、身長の印象。
- 声の方向。声は torano 固定（§5）。
- 夜話アーカイブの側の設定。`characters.json` はこのリポジトリに無い。
- キャラクターの権利者と、既存素材の所在（§7）。

## 2. 見た目

オーナーの好み（依頼記録 item 404 の記載）と、既存の配色規則を合わせる。

- **色**: 主役色 `#A8DDF4`（ラムネ水色）、基本の地は白 `#FFFFFF`、文字色 `#1F2A36`（提案）。白×主役色で明るく爽やかに寄せる（[color-system](../color-system.md)、[brand-guide §2](brand-guide.md)）。
- **立ち位置**: 画面の中心に立つ。超明るく、強く、大きく見せる（[brand-guide §3](brand-guide.md)）。
- **口**: 大きい口を基本にする（`joy`）。口以外の差分を動かさない（[identity-persona-draft §6.1](../canon-draft/identity-persona-draft.md)）。
- **衣装（正面）**: すっきり。白と主役色を基本にし、柄と装飾は少なくする。
- **衣装（振り向き）**: 裏地がラムネ色に見える。正面と振り向きは、それぞれ別のマスクで差し替える（[live2d-costume テンプレート §3](../../templates/comfyui/live2d-costume/README.md) の表と裏）。
- **表情**: 基本は `joy`（明るく大きな口）。真顔は `neutral`（口は開かない）。他の表情は表情シート（[dataset-design §3](../dataset-design.md)）で後に作る。
- **未確認（決めない）**: 髪型、目の形、身長、シルエット、小物、衣装の数。

## 3. 意外さは一箇所だけ

- 真顔（`neutral`）のまま、突拍子もないことが起きる。ギャップそのものが意外さになる。
- 使う場面は「変わる」の拍の一箇所だけ（[experience-design §4](experience-design.md)）。1回の体験に1回まで。他の場面では表情を崩さない。
- **起きることの中身は未決**（オーナー確認。[brand-guide §8.5](brand-guide.md)）。この文書では内容を決めない。

## 4. 操作の体験（2クリック）

初回と2回目以降で流れが違う。実行時は生成しない（[live2d-costume テンプレート §2](../../templates/comfyui/live2d-costume/README.md)）。

1. **初回だけ**: 素体を一度登録する。登録は正面と振り向きの素体画像、口形の元、口の領域。服の候補はオフラインで作り、人が選んでレイヤーに登録する。
2. **2回目以降**:
   1. アバターを1クリックで選ぶ（素体の種類）。
   2. 服を1クリックで選ぶ（登録済みのレイヤー）。
3. **成功したときだけ着せ替えアニメ**を流す。失敗したらアニメは流さず、直前の表示を保つ。失敗の理由は1行で示す。
4. 生成も再生成もしない。実行時の処理はレイヤーの差し替えと着せ替えアニメだけ（テンプレートの範囲外。実装は別の作業）。

**未確認**: アバターの種類の数、服の数、失敗時の文言、アニメの長さ。

## 5. 声と文体（変えない）

- 声は仮の声 torano（[canon/voice.yaml](../../canon/voice.yaml)、`provisional`）。この文書では変えない。音声（#400 の音声を含む）も壊さない。
- 声の差は `allowed_styles`（`happy`、`excited`、`neutral` など）と、話し方の指示だけで表す。声質を変える調整版は voice.yaml に無く、今回の範囲外。
- 読みは `ヒナタハルカ`（要確認）。読みが確定するまで `pronunciation.tsv` は変えない。
- 実在の声優名・連想タグは公開用のプロンプトに入れない（rights-policy 2）。

## 6. VRAM（上限 10GB）

オーナー指示（依頼記録 item 407）: **VRAM は 10GB 以下を前提にする。10GB を超える重みは取得しない。** ダウンロードはこの作業では行わない。サイズは既存の台帳の notes（HF API の実サイズ。計測値ではない）から転記した。

| 部品 | 版 | サイズ (GB) | 単体で 10GB 以下 | 台帳 |
| --- | --- | --- | --- | --- |
| UNet (Z-Image-Turbo) | bf16 | 12.31 | **不可** | 登録済（`asset_comfy_z_image_turbo_unet_bf16_001`） |
| UNet | int8 | 6.20 | 可 | **未登録** |
| UNet | nvfp4 | 4.51 | 可 | **未登録** |
| テキストエンコーダ (Qwen3-4B) | bf16 | 8.04 | 可 | 登録済（`asset_comfy_qwen3_4b_text_encoder_001`） |
| テキストエンコーダ | fp8 | 5.63 | 可 | **未登録** |
| テキストエンコーダ | fp4 | 3.48 | 可 | **未登録** |
| VAE (`ae.safetensors`) | — | 0.34 | 可 | 登録済（`asset_comfy_flux_ae_vae_001`、商用保留） |

組み合わせ（同時に GPU に載せる場合の合計、重みだけ）:

- UNet nvfp4 + テキストエンコーダ fp4 + VAE = **8.33GB**。10GB 以内。活性化の分は約 1.67GB しか残らず、未計測。
- UNet int8 + テキストエンコーダ fp4 + VAE = 10.02GB。**10GB を超える**。逐次ロードで回避する場合のみ成立し、ピークは未計測。
- bf16 の UNet は、どの組み合わせでも 10GB に収まらない。

**現状の制約:**

- 10GB 以内の候補（nvfp4、int8、fp8、fp4）は、**台帳に未登録**。[comfyui-asset-spec §1](comfyui-asset-spec.md) により、量子化した重みはライセンス確認を通すまで使わない。取得の前に、台帳へ登録する。
- GPU は RTX 3060 12GB。確認時点で別プロセスが 8086MiB を使用中、空きは約 4.2GB（[live2d-costume テンプレート §7](../../templates/comfyui/live2d-costume/README.md)）。空きが 10GB 以下の候補でも足りないため、実行は別プロセスが GPU を解放してから。
- 低精度形式（nvfp4、fp8、fp4）が RTX 3060（Ampere）で動くかは未確認。この世代の GPU での動作と速度は、実機で確認する。
- VRAM のピークは未計測（UNVERIFIED）。

## 7. 権利（要約。台帳は [haruka-character-ledger-v0.yaml](../../rights/haruka-character-ledger-v0.yaml)）

- **設計の権利**: 権利者と帰属は未確定（オーナー確認）。登録は draft のまま。
- **商標・著作の法的登録**: オーナーの作業として残す。この作業では実施しない。
- **生成パイプラインは商用不可のまま**: ベースモデル 3 件（Z-Image-Turbo の UNet、Qwen3-4B のテキストエンコーダ、FLUX の VAE）は `commercial_allowed: false`（[comfyui-base-models-ledger-v0.yaml](../../rights/comfyui-base-models-ledger-v0.yaml)）。Z-Image-Turbo は LICENSE 本文が無く、VAE は商用可否が保留。**この 3 件が解消されるまで、このキャラの生成物を収益化（[brand-guide §8.9](brand-guide.md)）に使わない。**
- **既製キットを base にしない**: 看板は全 bot で使う前提（[dataset-design §7](../dataset-design.md)）。複数 bot 派生を禁止するキットは base にできない（[kit-ledger-proposals-v0.yaml](../../rights/kit-ledger-proposals-v0.yaml)）。
- **夜話キャスト由来の設定**: 既存キャラの設定を使うなら、その権利者と許諾を台帳に登録する（rights-policy 1）。

## 8. 完了条件（この設計の受け入れ条件）

- 基本口（`joy`）と真顔（`neutral`）を並べて、口の違いが1枚で分かる。口以外は動いていない。
- 正面と振り向きで、裏地のラムネ色が見える。
- 操作は「アバター1クリック・服1クリック」で、成功時だけ着せ替えアニメが流れる。
- 声は torano 固定のまま、`canon/voice.yaml` と `pronunciation.tsv` を変えていない。
- 権利は draft のまま、公開・学習・収益化に使っていない。

## 9. 未確認

1. 性格、一人称、口調、年齢感（§1）。
2. 夜話キャストの設定と、既存の素体・立ち絵の所在。
3. 読み「ヒナタハルカ」の確定。
4. 意外さの中身（§3）。
5. 髪、目、シルエット、衣装の数（§2）。
6. 操作の細部（アバターの種類、服の数、失敗時の文言、アニメの長さ）（§4）。
7. 10GB 以内の量子化版のライセンスと、台帳への登録（§6）。
8. VRAM のピーク、RTX 3060 での低精度形式の動作（§6）。
9. Z-Image-Turbo の LICENSE 本文、FLUX VAE の商用可否（§7）。
10. キャラクターの権利者、商標・著作の法的登録（オーナー作業）（§7）。
11. 収益化の経路と数値（[brand-guide §8.9](brand-guide.md)）。
