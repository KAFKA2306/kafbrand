# datasets

公開可能な**データセット定義・マニフェスト・分割ルール**を置く場所です。

- 生の音声、顔写真、PSD、Blend/VRM、動画素材などの大容量・非公開データは、この public repo に置かない。
- データは外部ストレージに置き、`manifest.jsonl` に `id`, `path`, `sha256`, `license_tag`, `privacy`, `split`, `provenance` を記録する。
- `privacy` は `public` / `internal` / `local_only` のいずれか。公開 repo に載せられるのは `public` と、明示承認済みの派生情報だけ。
- train/valid/test はセッション・話題・文型単位で分離し、同一素材のリークを防ぐ。

領域別の仕様は [../docs/dataset-design.md](../docs/dataset-design.md) を参照。
