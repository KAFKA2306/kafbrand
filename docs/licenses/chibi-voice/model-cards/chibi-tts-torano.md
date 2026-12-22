---
license: apache-2.0
language:
  - ja
tags:
  - text-to-speech
  - tts
  - chibi-tts
  - japanese
base_model: simulacra-inc/chibi-tts
---

# chibi-tts-torano（同梱用モデルカード写し）

> 出典: ローカル `C:\Users\100ca\.local\chibi-voice\ToraSpeech\docs\torano_model_card.md`（sha256 `46d3d8035604493f...`、2026-12-23 確認）を基にした同梱用写し。上流リポジトリ `tlano-z/ToraSpeech` main commit `0da909e4e908215d016e9a59d1ab8e42f0f38a28` の同名ファイルと一致（改行除く）。Hugging Face `tlano/chibi-tts-torano`（repo sha `1e79e7cfd78126bb22f2d6375e65f4ef5cbd86d0`、2026-12-23 取得）の README は本カードとほぼ同内容で、ToraSpeech 利用節と Python 利用節の順序が異なる。権利・利用条件の一次情報は下記の上流 URL と `config.json` を正とする。

[simulacra-inc/chibi-tts](https://github.com/simulacra-inc/chibi-tts) をベースにファインチューニングし、単独話者 **`torano`** として切り出した軽量日本語 TTS モデルです（24 kHz / 約 17.3 MB / CPU 推論対応）。

## 収録話者

| 話者名 (`voice`) | 説明 |
| :--- | :--- |
| `torano` | [Irodori-TTS v4.1-Small](https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small)（MIT）でテキストキャプションから生成した合成音声を参照音声として追加学習した単独話者モデル |

実在の人物の録音音声は使用しておらず、合成音声を教師データとして学習されています。

## 使い方

### 1. ToraSpeech で使う
ダウンロードしたフォルダを `ToraSpeech` の `models/tts/chibi-tts-torano/` に配置して「モデル更新」を押すと選択できます。

### 2. Python (`chibi-tts`) から直接使う

```python
from chibi_tts.infer import load, speak
from chibi_tts.text import reader

model = load("chibi-tts-torano", device="cpu")
yomi = reader("chibi-yomi", "chibi-yomi/words.tsv", device="cpu")
wave, utterances = speak(model, yomi, "こんにちは！今日はいい天気ですね。", "torano")
```

Hugging Face `tlano/chibi-tts-torano` の README では、ToraSpeech での利用が「2. ToraSpeech で使う」として先に案内されています。

## ライセンス

`simulacra-inc/chibi-tts` に準拠し、**Apache License 2.0** で公開しています。
上流の学習データ・使用モデルの帰属表示は `config.json` の `data` フィールドにも記載しています。

- モデルカード上のライセンス: Apache-2.0（Hugging Face タグ `license: apache-2.0`）
- ローカル `models/tts/chibi-tts-torano/config.json`: `"license": "Apache-2.0"`、`"version": "0.1.0"`、`"step": 113000`、`"source": {"repository": "https://github.com/simulacra-inc/chibi-tts", "commit": "862e58717ac5bc9373e6dd9b2f7b6172d6d095bf"}`。Hugging Face 取得の `config.json`（repo sha `1e79e7cf...`）とバイト一致（sha256 `ad157f1bb3e469e5...`）。
- `config.json` の `data` 要約は `../NOTICE.md` を参照。

## 透かし・AI開示（同梱用の注記）

- 上流モデルカードおよび chibi-tts README / config.json に、chibi-tts-torano の出力 WAV が SilentCipher 透かしを含むという記載はない。SilentCipher の記述は teacher の Irodori-TTS v4.1-Small の公式出力に関するもの。
- 出力音声は AI 合成音声として開示する。文例と来歴項目は `../CREDITS.md`、`../provenance-example.yaml` を参照。
- SilentCipher デコーダによる残存透かしの検証は未実施（`../watermark-check-v0.md`）。
