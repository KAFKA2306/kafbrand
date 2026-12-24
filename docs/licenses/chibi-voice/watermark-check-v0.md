# SilentCipher 透かし残存確認 v0

更新: 2026-12-23 / 状態: 未検証（デコーダ不在）・RIFFメタデータのみ確認済み

## 結論

- **SilentCipher デコーダはローカル環境に存在しないため、cue_1..5.wav に SilentCipher 透かしが残存しているかは検証不能（未検証）**。検出・非検出のどちらとも記録しない。
- 5本の WAV は RIFF チャンクが `fmt ` と `data` のみで、LIST/bext/iXML/id3/smpl/cue などのメタデータチャンクや透かし情報の埋め込みは無い。これは**コンテナメタデータの確認であって音声信号内の透かし検出ではない**。
- 上流 chibi-tts / chibi-tts-torano の文書は、SilentCipher 透かしを **teacher の Irodori-TTS v4.1-Small の公式出力**について述べており、chibi-tts や chibi-tts-torano の出力に透かしが入るとは記載していない。したがって「上流が出力透かしを宣言している」とは扱わない。ただし「透かしが無い」ことの証明でもない。

## 対象 WAV の実測（2026-12-23）

対象: `<TEMP>\opencode\chibi-tts-min\cue_1..5.wav`

| ファイル | RIFFチャンク | fmt（audio_format, channels, sample_rate, byte_rate, block_align, bits） | SHA-256 |
|---|---|---|---|
| cue_1.wav | `fmt `(16), `data`(120832) | PCM(1), 1ch, 24000 Hz, 48000 B/s, align 2, 16-bit | `2a4ac97ae67034331c1fe61d3bf4d303c65b699a575372531f94a4d23a465485` |
| cue_2.wav | `fmt `(16), `data`(197632) | PCM(1), 1ch, 24000 Hz, 48000 B/s, align 2, 16-bit | `d8ee763d455b27122919246e800cd8c8cdfb449ded01ddae22be13d460fd8862` |
| cue_3.wav | `fmt `(16), `data`(218624) | PCM(1), 1ch, 24000 Hz, 48000 B/s, align 2, 16-bit | `3d4a7b6120f22b8f024585162fca8fd8e8a69aa8ed447e913e59a380aba5f312` |
| cue_4.wav | `fmt `(16), `data`(184320) | PCM(1), 1ch, 24000 Hz, 48000 B/s, align 2, 16-bit | `881faf8d645c35a431a9b39042d940672780e4862baae3c89536aa839bfe5a12` |
| cue_5.wav | `fmt `(16), `data`(188928) | PCM(1), 1ch, 24000 Hz, 48000 B/s, align 2, 16-bit | `da27e8819418f2852a8efa6dedc6433616672e8033d2d9f87b233a798a2d2b4f` |

確認方法: WAV をバイト列で読み、RIFF ヘッダから `fmt ` / `data` / その他チャンクを走査。追加チャンクは検出されなかった。

## ローカル環境のデコーダ有無

- `<LOCAL_CHIBI_VOICE>\ToraSpeech\.venv\Lib\site-packages` に `silentcipher` / `watermark` / `cipher` を含むディレクトリ・dist-info は無し。`importlib.util.find_spec("silentcipher")` は `None`。
- `chibi_tts` / `chibi_asr` / `chibi_yomi` の site-packages 配布物（.py/.md/.txt）に `silentcipher` / `watermark` の記述なし。
- `<LOCAL_CHIBI_VOICE>\web\node_modules\chibi-runtime` に `silentcipher` / `watermark` の記述なし。
- `<LOCAL_UV_CACHE>`、`<LOCAL_HF_CACHE>` に silentcipher / watermark 関連パッケージは無し（uv cache で一致したのは無関係な `pymupdf_util_watermark.py` のみ）。
- 当該 venv は uv 管理で `pip` モジュールが入っていない（`python -m pip` は `No module named pip`）。

## PyPI `silentcipher` の導入可否（インストールはしていない）

2026-12-23 に PyPI JSON API（`https://pypi.org/pypi/silentcipher/json`）を確認。

- 最新版: `1.0.5`（2024-06-18 公開、`silentcipher-1.0.5-py3-none-any.whl` / sdist）
- ライセンス分類: MIT（classifier `License :: OSI Approved :: MIT License`）
- `requires_python`: `>=3.8`
- `requires_dist`: `librosa>=0.9.0rc0`, `torch<=2.0.0,>=1.8.0`, `numpy>=1.25.2`, `soundfile>=0.12.1`, `scipy>=1.11.4`, `pyaml>=24.4.0`, `Flask>=2.2.5`, `pydub>=0.25.1`, `huggingface-hub>=0.23.4`
- 現行 ToraSpeech venv は `torch 2.16.0+cpu` のため、`torch<=2.0.0` 制約と衝突する。同一 venv には入れられず、別 venv の構築が必要（デコーダ重みの取得元・ライセンスも別途確認が必要）。
- ソース: `https://github.com/sony/silentcipher`（PyPI project_urls）

## 上流記述の事実関係

2026-12-23 取得。

1. chibi-tts GitHub README（`https://raw.githubusercontent.com/simulacra-inc/chibi-tts/main/README.md`, main commit `3434ee5d6ce0ce844a524ae7e73387c321b34867`）Acknowledgements:
   > The teacher's speech comes from [Irodori-TTS v4.1-Small](...) and its codec [Semantic-DACVAE-Japanese-32dim](...) by Aratako (MIT); the official output carries a SilentCipher watermark.

   主語は "The teacher's speech ... the official output"、すなわち teacher である Irodori-TTS v4.1-Small の公式出力。

2. Hugging Face `simulacra-inc/chibi-tts` README（`https://huggingface.co/simulacra-inc/chibi-tts`, repo sha `f1d97065f3bd87586e2af41aef24e9acc8569c95`）Training data:
   > Every training clip is speech of Irodori-TTS v4.1-Small ... The official output of Irodori-TTS carries a SilentCipher watermark.

3. `models/tts/chibi-tts/config.json` と `models/tts/chibi-tts-torano/config.json` の `data[1].use`:
   > the teacher: the voices yamato and mio, designed from text captions, and every training clip (the official output carries a SilentCipher watermark)

4. `ToraSpeech/docs/torano_model_card.md` および Hugging Face `tlano/chibi-tts-torano` README（`https://huggingface.co/tlano/chibi-tts-torano`, repo sha `1e79e7cfd78126bb22f2d6375e65f4ef5cbd86d0`）:
   - torano は Irodori-TTS v4.1-Small（MIT）でテキストキャプションから生成した合成音声を参照音声として追加学習した単独話者モデル。
   - 透かしへの言及は無い。

### 整理

- SilentCipher の記述は **teacher Irodori-TTS v4.1-Small の公式出力**についてのもの。
- **chibi-tts / chibi-tts-torano の出力WAVが SilentCipher 透かしを持つという記載は上流に無い**。
- 学習元クリップに透かしが入っていた可能性や、学習・推論後の音声に透かしが残存・消失するかは上流文書から判断できない。**透かしの有無は未検証**とする。
- `provenance-example.yaml` では `watermark_declared: false`（上流出力への透かし宣言なし）とし、`watermark_checked: metadata_only_decoder_unavailable` と記録している。

## 残作業（v1以降）

1. SilentCipher デコーダを互換 torch の隔離 venv で用意し、公式手順で cue_1..5.wav を検査して `watermark_checked` を `decoder_detected` / `decoder_not_detected` に更新する。
2. デコーダの重み・ライセンス・バージョンを検証記録に残す。
3. 配布前に、上流の最新 README / model card / config.json を再取得して記述差分を確認する。

## 追記 2026-12-25（cue_3 の入力原文確定）

- cue_3 を `chibi-voice tts --model chibi-tts-torano --voice torano --seed 42` で「再診断が必要です。画面の案内に従ってください。」から再生成した。2 回とも既存 `cue_3.wav` と同一バイトで、SHA-256 は `3d4a7b6120f22b8f024585162fca8fd8e8a69aa8ed447e913e59a380aba5f312`、サイズ 218668 bytes、音声長 4.555 s（109312 samples / 24000 Hz）のまま変わらない。
- 上表の cue_3 の行は変更なし。デコーダ不在のため透かし残存は引き続き未検証。
- 同じ WAV を ASR（chibi-asr）で再確認すると「最新段が必要です。」と認識した。再診断と最新段は読みが同じ（サイシンダン）で、ASR は区別できない。耳での確認は未実施。
