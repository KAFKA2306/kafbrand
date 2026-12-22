# adapters

ランタイム・レンダラー・配信先との交換可能な接続定義を置く場所です。

- 正本は `canon/`、共通イベントは `UtteranceEvent`（`schemas/utterance-event.schema.json`）。
- 外部キット（AI VTuberランタイム、Live2D/VRMレンダラー、配信ツール）の独自形式を正本にしない。
- アダプタは「入力（正本/発話イベント/音声）」と「出力先（Web、Live2D、VRM、VRChat、Warudo、音声のみ）」を分離して記述する。
- 外部キットを外しても、正本・データセット・評価・権利台帳が残ること。
- 各アダプタは利用するソフトウェア/モデルのライセンスとバージョンを `rights/ledger` とマニフェストに記録する。
