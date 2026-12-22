# CREDITS（商品クレジット案 v0）

更新: 2026-12-23

商品ページ・同梱 README・配布物内クレジット用の案。公開前に権利台帳（`rights/ledger`）と配布メタデータ（`canon/distribution.yaml`）の確定値に合わせて更新する。実在の人物・声優の名前は使わない（本スタックは合成音声のみを学習元とする）。

## 短縮版（商品ページ／フッター用）

> 音声合成・音声認識: chibi-tts / chibi-tts-torano / chibi-yomi / chibi-asr（Apache-2.0, simulacra-inc, tlano）、chibi-runtime（Apache-2.0）
> 学習 teacher: Irodori-TTS v4.1-Small（MIT, Aratako）
> 本音声はAI音声合成による合成音声です。実在の人物の声ではありません。

## 詳細版（同梱 README / CREDITS）

```text
Voice stack powered by:
- chibi-tts (Apache-2.0) — https://github.com/simulacra-inc/chibi-tts
  Model weights: https://huggingface.co/simulacra-inc/chibi-tts
- chibi-tts-torano (Apache-2.0) — https://huggingface.co/tlano/chibi-tts-torano
  Fine-tuned from simulacra-inc/chibi-tts; single voice "torano".
- chibi-yomi (Apache-2.0) — https://github.com/simulacra-inc/chibi-yomi
  Model weights: https://huggingface.co/simulacra-inc/chibi-yomi
- chibi-asr (Apache-2.0) — https://github.com/simulacra-inc/chibi-asr
  Model weights: https://huggingface.co/simulacra-inc/chibi-asr
- chibi-runtime 0.4.0 (Apache-2.0) — https://github.com/simulacra-inc/chibi-runtime
- ToraSpeech (Apache-2.0) — https://github.com/tlano-z/ToraSpeech
- Teacher / codec: Irodori-TTS v4.1-Small (MIT, Aratako)
  https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
  https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Other training data/components: chibi-tts corpus (CC0-1.0),
  Haqumei 0.12.4 (Apache-2.0; dictionaries BSD-3-Clause),
  japanese-hubert-base-phoneme-ctc-v4 (Apache-2.0),
  torchfcpe (MIT), Qwen3-ASR-1.7B (Apache-2.0),
  ReazonSpeech v2 / Common Voice 17.0 / Japanese Wikipedia (see NOTICE.md).

AI disclosure:
本音声はAI音声合成（chibi-tts / chibi-tts-torano, voice: torano）で生成した
合成音声です。実在の人物の声ではありません。
```

## 音声ごとのクレジット例（固定文言 cue_1..5）

> 音声: AI合成音声（chibi-tts-torano / voice: torano）
> 生成: kafbrand chibi-voice CLI（2026-12-23）
> モデル: chibi-tts-torano 0.1.0（Apache-2.0, tlano）
> 学習 teacher: Irodori-TTS v4.1-Small（MIT, Aratako）

## 開示文の推奨文面

- 表示用（短い）: 「本音声はAI音声合成による合成音声です。実在の人物の声ではありません。」
- 詳細（来歴つき）: `provenance-example.yaml` の `disclosure_text` と `generated_at` / `model_version_or_commit` / `seed` / `wav_sha256` を併記する。
- クレジット配置: 商品ページ本文、同梱 `CREDITS.md`、配布 README、動画・配信の概要欄またはクレジット欄。
- 透かしについて: 「SilentCipher透かし検証済み」等とは書かない。現状は `watermark-check-v0.md` のとおり未検証（デコーダ不在）。上流の記述は teacher Irodori-TTS の公式出力に関するものであり、chibi-tts-torano 出力に透かしがあるとは宣言されていない。

## ライセンス同梱物

- `licenses/Apache-2.0.txt`（正規 Apache License 2.0 全文、上流 chibi-tts LICENSE と同一）
- `NOTICE.md`（上流帰属表示案。ToraSpeech を同梱する場合は上流 `ToraSpeech/NOTICE` も原文のまま同梱）
- `model-cards/chibi-tts-torano.md`（モデルカード写し）
- `BUNDLE-v0.md`（同梱物一覧・義務チェックリスト・上流確認結果）
- `provenance-example.yaml` と `templates/distribution/generated-audio-provenance.template.yaml`

## 未確定・注意

- ToraSpeech を同梱する場合、上流 `ToraSpeech/LICENSE` は正規 Apache-2.0 全文と文言が異なるため、上流ファイルをそのまま同梱した上で差異を記録する。
- 商品名・ブランド名・ロゴ等の商標や、告知文の最終表現は `canon/brand.yaml` と `canon/distribution.yaml` の確定後に差し替える。
