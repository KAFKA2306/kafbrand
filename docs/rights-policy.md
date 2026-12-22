# Rights Policy

更新: 2026-12-23

## 基本方針

1. **台帳がなければ使わない** — 音声、画像、3D素材、フォント、BGM、既存キャラクター、声優の声は、`rights/ledger` に権利者・出典・許諾範囲・証跡が登録されるまで学習・公開に使わない。
2. **既存の声・声優は二層に分ける**
   - `style_reference_only`: 雰囲気・話速・年齢感などの方向性説明にだけ参照。声質の模倣・クローン・本人と誤認される再現はしない。
   - `licensed_derivative`: 権利者本人の書面/電子的許諾があり、利用媒体・期間・商用可否・クレジット・改変・再配布・削除条件が明記されている場合のみ。
3. **個人データは公開しない** — 生の声、顔写真、同意書、未公開素材、`local_only` データは非公開ストレージで管理し、public repo には承認済みの派生・メタデータだけを置く。
4. **生成AIの来歴** — 生成物はモデル/版、seed、prompt、LoRA/ControlNet、workflow版、人手修正、商用利用可否、透かしの有無を記録する。
5. **公開時の表示** — クレジット、AI生成/合成音声であることの開示、商標・著作権・肖像権の確認を `brand.yaml` と台帳の指示に従って行う。
6. **既製 Live2D/VRM キットの扱い** — 市販の既製モデルは商用可でも「再配布禁止・AI学習禁止または未記載」が一般的。正本素材や学習元には使わず、購入して使う既製アバター・比較/参考用に限定する。正本から派生する本体は自社素材または改変・再配布が明示許諾された素材だけを使い、購入時は注文日・URL・規約スナップショット・注文ID・クレジット要件を台帳に残す。

## Ledger 必須項目

`asset_id, domain, source_url, rights_holder, license_type, allowed_uses, prohibited_uses, derivative_allowed, commercial_allowed, credit_text, consent_evidence_ref, valid_from, valid_until, status, notes`

- `consent_evidence_ref` は非公開側の証跡ID（公開 repo に同意書そのものを置かない）。
- 期限切れ・失効・用途外は自動的に `blocked` として扱う。
