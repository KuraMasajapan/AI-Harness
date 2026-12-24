# Factory Droid — 個人開発者向けBYOI無料化

- 評価日: 2026-11-26 JST
- Stage 1: A++
- Stage 2: A+
- Decision: CANDIDATE
- Evidence: CONFIRMED（公式無料化発表） / UNVERIFIED（接続・詳細条件）
- Dedup: UNCONFIRMED
- Implementation: HOLD / NOT IMPLEMENTED

## 根拠
- https://x.com/factory/status/2125637084522447202
- https://factory.com/
公式Xの2026-11-25 17:05 UTC投稿は、個人開発者が自前の推論を持ち込む場合にFactoryを無料化し、期間限定でDroid Computerの無料時間も付与すると明記。推論そのものの無償化ではない。公式料金ページの直接取得は失敗。クラウド無料時間数・期限・超過条件は未確認。

## 有用性
Droidは開発エージェントの候補。Codex代替、モデル切替、TRINITY補助、無料APIを利用した開発を検討する。Gemini API、OrcaRouter、OpenRouter、ローカルLLMとの接続は検証候補であり、成功を確認していない。ChatGPTアカウント連携の具体的条件・Codexとの利用枠共有・利用規約も再確認する。Droid Computerは恒久無料常駐環境とみなさない。

## 重複・代替
developmentのファイル一覧を検索し、Factory固有のファイル名は発見せず。全文・Airtable未照合。
関連: 2026-10-12-freellmapi-free-provider-routing.md、2026-10-28-hermit-harness-adapter-evolution.md、2026-11-22-sign-in-with-chatgpt-token-sharing-oss.md、2026-11-23-gemini-api-cli-free-tier-deep-dive.md。
既存Codex/OpenCode等に対する追加価値は無料の開発ハーネスと推論先の選択性。実用性能・保守性・権限・データ送信先は未検証。

## 最小検証
別途承認後、公式料金・規約・認証・データ処理条件を再確認し、無料APIを明示指定した非機密の小規模リポジトリで接続、編集、テスト、消費量を計測。課金への自動切替を防止し、秘密情報を送信しない。既存環境を変更しない。

## Recall triggers
新規開発、Codex利用上限、無料開発エージェント、BYOI、Factory、Droid、Gemini API、OrcaRouter、クラウド開発。
保存は研究記録のみ。導入・認証・実装の承認ではない。

## 2026-12-25 追記 — 実行ハーネス、Workstreams、現行無料プラン

- 評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）
- Dedup: UPDATED（development 814パスと本ファイルを照合し、同一製品を確認。旧評価を維持し今回の確認事項を追記する。）
- Stage 1: A++（2026-11-26の原評価維持） / Stage 2: A+ / CANDIDATE、導入はHOLD。
- Evidence: CONFIRMED（公式ハーネス・SDK・料金・Workstreams仕様） / UNVERIFIED（実環境での接続、節約、権限設定、無料クラウド稼働）。

DroidはFactory自身が実行ハーネスと定義する、モデル非依存のコーディングエージェント。AGENTS.md、Skills、MCP、Hooks、Custom Droids、ツールポリシー、コンテキスト管理、モデル選択、承認、SDKを備える。2026-12-08公開のTypeScript SDK 0.12はアプリから実行・制御できる仕組み。Workstreamsは分担、タスク・PR管理、共有資料、複数マシン実行を統合し、Missionsを置き換える方向。AI-Harnessは横断的な運用規則・評価台帳・TRINITY・Human Authorityの基盤であり、Droidはその手順を実行させる候補。独立評価や封印境界を置き換えるものではない。

公式料金：Freeは月$0のBYOIでChatGPT等の既存アカウント・APIキー・カスタム推論先を接続可能と明記。Pro $20、Plus $100、Max $200/月。Factory無料化はモデル推論費の無料化・既存ChatGPT利用枠の増量を意味しない。BOSSのPlusでの対応モデル・実際の消費枠・Japanでの認証は未検証。公式Environment文書ではFreeアカウントはEnvironmentセッション起動不可。11月の期間限定Droid Computer無料枠が現在も適用されるとは断定しない。Workstreamsは別料金なしでも推論枠・実行環境に依存。追加利用の最低$10前払いを無断で有効化しない。

安全性：標準で会話内容の同期がありローカル実行でもモデル送信は発生し得る。API Workstream起動時はHigh autonomyのため、権限を絞らず主repoを接続しない。Factoryの同モデル比較でGPT-6.1 SolがCodex比12%低コスト、3.5ポイント高いとの報告はベンダー測定で独立再現なし。比較するなら既存Codex/OpenCode等と同一モデル・同一課題・同一承認条件、隔離した非機密repo、追加料金オフで品質・所要時間・消費量・承認拒否を測定。未導入・未認証・未課金。

出典：https://factory.com/news/frontier-harness ; https://factory.com/pricing ; https://docs.factory.com/pricing/individuals ; https://docs.factory.com/sdk ; https://docs.factory.com/workstreams/overview ; https://docs.factory.com/environments/prerequisites ; https://docs.factory.com/enterprise/privacy-and-data-flows ; https://docs.factory.com/api-reference/sessions ; https://docs.factory.com/harness/agents-md ; https://docs.factory.com/harness/skills ; https://docs.factory.com/harness/mcp
