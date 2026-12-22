# chibi-voice 配布同梱セット案 v0

更新: 2026-12-23 / 状態: 案（公開・配布前の承認待ち）

本書は、ローカル導入済みの chibi 音声スタック（TTS/ASR/yomi/runtime）と固定文言 WAV を配布物に同梱する場合の同梱物一覧、Apache-2.0 義務チェックリスト、上流ライセンス・NOTICE・モデルカード確認結果をまとめる。モデル重み・WAV などのバイナリ自体は public repo にコミットせず、配布パッケージ側で管理する（AGENTS.md の公開/非公開分離・`*.wav`/`*.safetensors` の `.gitignore` に従う）。

## 1. 同梱物一覧（案）

| 区分 | 同梱物 | ローカル確認元 | 版 / ソース | ライセンス | 同梱する表示物 |
|---|---|---|---|---|---|
| TTSモデル | `chibi-tts-torano`（voice: torano、24 kHz、単独話者） | `C:\Users\100ca\.local\chibi-voice\ToraSpeech\models\tts\chibi-tts-torano\` | version 0.1.0 / step 113000 / config source commit `862e58717ac5bc9373e6dd9b2f7b6172d6d095bf` / HF repo sha `1e79e7cfd78126bb22f2d6375e65f4ef5cbd86d0` | Apache-2.0 | `licenses/Apache-2.0.txt`, `NOTICE.md`, `model-cards/chibi-tts-torano.md`, `CREDITS.md` |
| TTSモデル | `chibi-tts`（voices: yamato, mio） | `...\ToraSpeech\models\tts\chibi-tts\` | version 0.1.0 / step 110000 / config source commit `47ea0989af8c150f4d9bbac10f695aba43556ead` / HF repo sha `f1d97065f3bd87586e2af41aef24e9acc8569c95` | Apache-2.0 | `licenses/Apache-2.0.txt`, `NOTICE.md`, `CREDITS.md` |
| 読みモデル | `chibi-yomi`（`words.tsv` 含む） | `...\ToraSpeech\models\chibi-yomi\` | version 0.1.0 / step 9000 / config source commit `339d72e56eb32a6aafcf0d055e4b6f154f87c360` / HF repo sha `d76d99c3c193db5bdd3086cb1723e80fb70749fd` | Apache-2.0 | `licenses/Apache-2.0.txt`, `NOTICE.md`, `CREDITS.md` |
| ASRモデル | `chibi-asr`（float32 Python） | `...\ToraSpeech\models\chibi-asr\` | version 0.1.0 / config source commit `dc7c40d7f9cf8944f592e74a3b016e8479cb682c` / HF repo sha `bee9f64dd4298ae1edae0ddcab22ff058512387f` | Apache-2.0 | `licenses/Apache-2.0.txt`, `NOTICE.md`, `CREDITS.md` |
| ブラウザASR | `chibi-asr-int8.gguf` / `chibi-asr-int4.gguf` | `...\web\chibi-asr\`（README 記載） | chibi-asr モデル配布物 | Apache-2.0 | 同上 |
| ブラウザ実行環境 | npm `chibi-runtime` 0.4.0 | `...\web\node_modules\chibi-runtime\` | version 0.4.0 / npm latest 0.4.0 / GitHub tag v0.4.0 commit `8dd576cbc6286e5c2081a7323db77f2ed1bf1cd6` / main commit `bb96ae281328cd475a12f19dbeff5b04fd86e46e` | Apache-2.0（code）。モデル重みは各モデルリポジトリのライセンス | `licenses/Apache-2.0.txt`, `NOTICE.md`, `CREDITS.md` |
| デスクトップアプリ | ToraSpeech（任意。同梱する場合） | `...\ToraSpeech\`（.git 除く） | main commit `0da909e4e908215d016e9a59d1ab8e42f0f38a28`（ローカル HEAD と一致） | Apache-2.0（上流 LICENSE は文言改変版のため注意） | 上流 `ToraSpeech/LICENSE` 原文 + `ToraSpeech/NOTICE` 原文 + 本書/CREDITS |
| 生成音声 | `cue_1..5.wav`（固定文言5本） | `%TEMP%\opencode\chibi-tts-min\`（リポジトリ外・非コミット） | chibi-tts-torano / torano / seed 42 / 2026-12-23 / 24 kHz mono PCM_16 | モデル出力（Apache-2.0 モデル系。開示・来歴を付与） | `provenance-example.yaml` の各レコード、`CREDITS.md`、`NOTICE.md`、`watermark-check-v0.md` |
| 来歴テンプレート | 生成WAV用テンプレート/スキーマ | 本リポジトリ | v0.1 | 本リポジトリ | `templates/distribution/generated-audio-provenance.template.yaml`, `schemas/generated-audio-provenance.schema.json` |

### ライセンス・来歴ドキュメント（本リポジトリ内）

- `docs/licenses/chibi-voice/BUNDLE-v0.md`（本書）
- `docs/licenses/chibi-voice/CREDITS.md`
- `docs/licenses/chibi-voice/NOTICE.md`
- `docs/licenses/chibi-voice/licenses/Apache-2.0.txt`（上流 chibi-tts LICENSE と同一、sha256 `36dbd4235ba07efde1f88e70f553403b04a0d964892d21afbcdb28f41bcd3bd8`）
- `docs/licenses/chibi-voice/model-cards/chibi-tts-torano.md`
- `docs/licenses/chibi-voice/provenance-example.yaml`
- `docs/licenses/chibi-voice/watermark-check-v0.md`
- `templates/distribution/generated-audio-provenance.template.yaml`
- `schemas/generated-audio-provenance.schema.json`

## 2. Apache-2.0 義務チェックリスト

| # | 義務（Apache-2.0 第4条ほか） | 対応案 | v0 状態 |
|---|---|---|---|
| 1 | ライセンス全文の同梱 | `licenses/Apache-2.0.txt` に正規全文を同梱 | 済（案） |
| 2 | 著作権表示・許諾表示の保持 | `NOTICE.md` に上流の Copyright / License 表記を記載。改変したファイルには変更明記 | 案作成済。配布パッケージ確定時に実ファイルへ反映 |
| 3 | 上流 NOTICE の同梱 | chibi 4リポジトリは NOTICE なし（404）。ToraSpeech は `NOTICE` あり → 原文全文を `NOTICE.md` に収録。ToraSpeech 同梱時は上流ファイルも同梱 | 済（案）。ToraSpeech 同梱時は原文コピーを追加 |
| 4 | 変更の明記 | 現時点でモデル重み・コードの改変なし。量子化/変換（GGUF等）やラッパー CLI を同梱する場合は変更内容と日付を CREDITS/NOTICE に追記 | 未（配布物確定時） |
| 5 | 追加の帰属表示（モデル・学習データ） | `NOTICE.md` に `config.json` の `data` 要約（Irodori-TTS v4.1-Small MIT、Semantic-DACVAE、Haqumei、huBERT、torchfcpe、Qwen3-ASR、corpus CC0、ReazonSpeech、Common Voice、Wikipedia 等）を記載 | 済（案） |
| 6 | モデルカードの同梱 | `model-cards/chibi-tts-torano.md` を同梱。chibi-tts/yomi/asr も配布時は各 HF model card の同梱を推奨 | torano 済。他は未 |
| 7 | 商標の不使用 | 上流名・ロゴは帰属表示の範囲でのみ使用し、商品名として暗示しない | 方針のみ |
| 8 | AI生成音声の開示・来歴 | `provenance-example.yaml` の `disclosure_text` を製品表示に使用。WAV ごとに来歴レコードを保持 | 例作成済。公開前に確定値化 |
| 9 | 権利台帳・アセットマニフェスト登録 | モデル・WAV・同梱物を `rights/ledger` と manifests に登録（未登録は公開・学習に使わない） | 未（次工程） |
| 10 | 透かしの正確な記載 | SilentCipher デコーダ不在のため未検証と明記。検証済みと書かない | 済（`watermark-check-v0.md`） |

## 3. 上流確認結果（取得日: 2026-12-23）

GitHub raw / Hugging Face raw / GitHub API / Hugging Face API / npm registry を 2026-12-23 に取得。

| 対象 | URL | 結果 | 取得内容 | NOTICE |
|---|---|---|---|---|
| chibi-tts repo | https://github.com/simulacra-inc/chibi-tts | main HEAD `3434ee5d6ce0ce844a524ae7e73387c321b34867`（2026-12-22）、default main、license Apache-2.0 | raw `https://raw.githubusercontent.com/simulacra-inc/chibi-tts/main/LICENSE` 200 / 11341 bytes / sha256 `36dbd423...`（正規 Apache-2.0 全文、末尾 Copyright 2026 Sakasegawa）。README 200、code+weights Apache-2.0、teacher の公式出力に SilentCipher の記述 | なし（`.../main/NOTICE` 404） |
| chibi-asr repo | https://github.com/simulacra-inc/chibi-asr | main HEAD `ffea6f060baf21cece69856dc71b097e37b2c7b0`（2026-12-22） | LICENSE 200 / 11341 bytes / 同 sha256。README 200、code+weights Apache-2.0 | なし（404） |
| chibi-yomi repo | https://github.com/simulacra-inc/chibi-yomi | main HEAD `ed5ebba7e4efe26f8cc51f1da48443aa7d1a0b49`（2026-12-22） | LICENSE 200 / 11341 bytes / 同 sha256。README 200、code+weights Apache-2.0 | なし（404） |
| chibi-runtime repo | https://github.com/simulacra-inc/chibi-runtime | main HEAD `bb96ae281328cd475a12f19dbeff5b04fd86e46e`（2026-12-21）、tag v0.4.0 `8dd576cbc6286e5c2081a7323db77f2ed1bf1cd6`、npm latest 0.4.0 / Apache-2.0 | LICENSE 200 / 11341 bytes / 同 sha256。README 200、code Apache-2.0、各モデル重みは各リポジトリのライセンス | なし（404） |
| ToraSpeech repo | https://github.com/tlano-z/ToraSpeech | main HEAD `0da909e4e908215d016e9a59d1ab8e42f0f38a28`（2026-12-22）、ローカル HEAD と一致 | `LICENSE` 200 / 9991 bytes（正規 Apache-2.0 全文と異なる改変版、175行、付録なし。ローカルと改行除き一致）。`docs/torano_model_card.md` 200 / 1639 bytes / sha256 `46d3d8035604493f...`（ローカルと一致） | あり（`NOTICE` 200 / 1599 bytes / sha256 `287cb4a67c96abdc...`、ローカルと改行除き一致） |
| HF chibi-tts-torano | https://huggingface.co/tlano/chibi-tts-torano | repo sha `1e79e7cfd78126bb22f2d6375e65f4ef5cbd86d0`（lastModified 2026-12-22）、license:apache-2.0 | README/model card 200、config.json 200（ローカル `models/tts/chibi-tts-torano/config.json` とバイト一致 sha256 `ad157f1bb3e469e5...`） | HF は単一 README、NOTICE なし |
| HF simulacra-inc/chibi-tts | https://huggingface.co/simulacra-inc/chibi-tts | repo sha `f1d97065f3bd87586e2af41aef24e9acc8569c95`（lastModified 2026-12-20） | README 200、config.json 200（ローカルとバイト一致 sha256 `e45b8c853a4b15a7...`） | HF は単一 README、NOTICE なし |
| HF simulacra-inc/chibi-asr | https://huggingface.co/simulacra-inc/chibi-asr | repo sha `bee9f64dd4298ae1edae0ddcab22ff058512387f`（lastModified 2026-12-19） | README 200、weights+code Apache-2.0 | NOTICE なし |
| HF simulacra-inc/chibi-yomi | https://huggingface.co/simulacra-inc/chibi-yomi | repo sha `d76d99c3c193db5bdd3086cb1723e80fb70749fd`（lastModified 2026-12-19） | README 200、weights+code+`words.tsv` Apache-2.0 | NOTICE なし |

### 確認で分かった差分・注意点

1. **ToraSpeech `LICENSE` は正規 Apache-2.0 全文ではない**: 表示は Apache-2.0 だが、本文が 175 行・9991 bytes の言い換え/短縮版で、正規全文（202行・11341 bytes、chibi 系 4 repo と同一）にない文言変更がある（例: 4(b) の NOTICE 配置 "readable copy"、付録・Copyright 行なし）。本同梱案は正規全文を `licenses/Apache-2.0.txt` に採用し、ToraSpeech 同梱時は上流ファイルもそのまま同梱して差異を記録する。
2. **chibi 系 4 repo に NOTICE ファイルは無い**（raw 404）。帰属は README の Acknowledgements / License と各 `config.json` の `data` から作成した。
3. **上流 main HEAD とモデル `config.json` の source commit は異なる**: モデル重みは各 config の source commit（例: chibi-tts `47ea098...`、torano `862e587...`）時点のコードで学習・出力されている。モデルカード/README の記述確認は 2026-12-23 時点の main HEAD で行った。
4. **chibi-yomi `config.json` に `license: "not published"` の学習データ項目がある**: `synthetic readings`（source `not public`、LLM が書いた読みの fine-tuning 用）。モデル重み自体は上流 README / config で Apache-2.0 とされているが、公開前に上流へ確認・権利台帳に注意記録を残す。
5. **chibi-asr の学習データに条件未記載・非再配布の項目がある**: ReazonSpeech v2 は著作権法第30条の4利用で音声・データを再配布しない、`japanese-asr/whisper_transcriptions.reazonspeech.all` はデータセットカードに条件記載なし（キャプション選択のみ）。音声データ自体は同梱しない。
6. **SilentCipher の記述は teacher のもの**: chibi-tts README / HF model card / config.json は「Irodori-TTS v4.1-Small の公式出力に SilentCipher watermark」と述べるのみで、chibi-tts / chibi-tts-torano の出力WAVへの透かし記載はない。ローカル環境にデコーダが無く残存透かしは未検証（`watermark-check-v0.md`）。
7. **HF torano model card とローカル model card の差**: 内容はほぼ同一で、Python 利用節と ToraSpeech 利用節の順序が異なる。両方とも透かしへの言及はない。

## 4. 公開前の残作業

1. 同梱範囲（ToraSpeech を含むか、GGUF/WASM を含むか、WAV を同梱するか）を `canon/distribution.yaml` で確定する。
2. `rights/ledger` と manifests にモデル・WAV・同梱物を登録し、sha256・license_tag・credit_text を確定する。
3. WAV の `provenance-example.yaml` を確定版に移し、必要なら TTS 入力原文・seed ログを生成時に保存する仕組みを CLI に追加する。
4. SilentCipher デコーダを隔離環境で用意して残存透かしを検証し、`watermark_checked` を更新する（検証できない間は未検証のまま記載）。
5. パッケージ作成後に `package_files[{name,sha256}]` と同梱ドキュメントの版を照合する。
