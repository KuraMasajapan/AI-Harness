# GGUFモデル供給網の安全性 — Malspark / GGUF Radar

評価日：2027-01-02 JST
観測日：2026-11-30 JST（一次報告2026-11-27、調査11-26）
Source: Grok Observer / Harness Inbox `recBCvEpFRgC9WCVC`
一次評価：HIGH / CONFIRMED / EXPERIMENT（Grok原評価、変更なし）
二次評価：A+（ローカルモデルの安全な受入れ手順）
Evidence: CONFIRMED（一次研究の公開・公式形式/スキャン仕様・検査ツールの公開仕様）/ SINGLE REPORT（個別事例の研究者による分析）/ UNVERIFIED（実感染数・現時点の全ミラー状況・検査の独立再現）
Dedup: UNCONFIRMED
Decision: CANDIDATE（受入れ手順）/ HOLD（GGUF Radar導入）

出典： https://theinjection.dev/items/malspark-gguf-chat-template-malware/
一次： https://malspark.com/blog/malicious-gguf-models-hugging-face/
工具： https://github.com/Root0ne/gguf-radar
公式形式： https://huggingface.co/docs/hub/gguf
公式スキャン： https://huggingface.co/docs/hub/security-malware

Malsparkは2026-11-26に公開3,273,389リポジトリ（GGUFを含む226,310、静的解析テンプレート572,184）を調査し、手動確認後に悪意ある5リポジトリを報告。2件ではWindows向けマルウェアと改変チャットテンプレート、残り3件ではツール操作の誘導を報告（後段の実体は未回収）。11-27時点の2,428は合計ダウンロード回数であり、感染者数ではない。後発報道にHubの停止や別配布先の残存があるが、全ミラーの現在の安全性は未検証。GGUFはテンソル以外にメタデータを持つ。本事例でモデルを読み込むこと自体が即時感染を意味するわけではなく、誘導されたコマンド等の実行が危険。モデル出力・同梱テンプレートを信頼された実行命令と扱わない。HF公式一般スキャンは2GB未満のファイル対象と説明、正常表示だけで大きなモデルの安全を保証しない。

GGUF Radarは静的検査の公開ツール（コードMIT、文書・YARA等CC BY 4.0）。遠隔の部分検査は未検出でもINCOMPLETEとなる旨を公式文書が明記。検査対象外や未知の手口が残り、検出なしを無害証明にしない。公式配布元・リビジョンとハッシュ固定（真正性ある配布元の値との照合）、信頼できる既知テンプレート、最小権限・ネットワーク隔離・ツール実行前の本人承認を優先する。疑わしい配布物は修復利用せず隔離し、信頼できる配布元から取得し直す。不審なモデル指示を実行した場合にはネットワークを切断し、別の安全な端末から認証情報を保護、専門家確認。現時点でBOSS環境の感染・該当モデル使用は確認していない。

既存 `skills/projects/LocalAI.md` はプライバシーと最小限の構成、`2026-12-17-ollama-kv-cache-quantization.md` は性能、`2026-12-17-mcp-exposure-security.md` はMCP公開・権限制御を対象とする。本件のモデル受入れルールには追加価値。development再帰ツリー898パス・判断台帳にGGUF/Malsparkの直接一致なし、上記3本文を照合。全本文・未保存稿は未網羅。

最小検証（未実施）：承認後、隔離環境で正規モデルまたは無害な合成テストファイルのみを対象に、ハッシュ・テンプレートレビュー・静的検査の結果、所要時間・誤検知・未検査範囲を記録。未知のモデルや実マルウェアの取得・実行はしない。現在のローカルAI導入前にチェックリストを活用する。GGUF Radarそのものの導入は版・依存・コード信頼性と安全な最小検証を別途承認後に判断。

Implementation: NOT IMPLEMENTED
Installation: NONE
