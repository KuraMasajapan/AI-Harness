# Software Factory — 20リポジトリの実態と安全なAI開発フロー

評価日：2026-12-25 JST
Source: Human-submitted（黒板フォーム）
出典： https://x.com/0xMovez/status/2136121766472827077 （Movez、2026-12-24 15:28 UTC）
関連する作者記事： https://x.com/i/article/2133546164611858432 （Weirで投稿本文・引用記事本文取得、添付動画未視聴）
評価基準：research-dedup 2026-12-19.1／blob 2e1f6d664b91
一次評価：A++（ChatGPT、複数AIと既存ハーネスの運用改善に直結するため最優先）
二次評価：A+（個々の導入ではなく、権限・検査・予算・チケットの統合設計として）
Evidence: CONFIRMED（20リポジトリの存在・公開READMEとメタデータ・主要説明、公式モデル資料）；UNVERIFIED（$10,000/月削減、全体の実行・安全性・費用対効果）
Decision: CANDIDATE（統合の運用設計参考。20件一括導入はHOLD）
Dedup: UNCONFIRMED（確認範囲後述）

## ファクトチェック
- 投稿の20件はすべて実在。GitHub APIのownerを確認した結果、OpenAI組織の管理は10/20件。残る10件はagentsmd、lopopolo、steipete、openclaw、Dimillian等。従って「すべてOpenAIエンジニアがリリースした」という読み方は不正確。所属や個人の職歴までは確認していない。公開日は多くが2025年〜2026年で、今回一斉に公開されたものではない。
- 公式GPT-6.3 Astra（ https://openai.com/index/introducing-gpt-6-3-astra/ ）にPersistent modeあり。GPT-6.2 Solも公式（ https://openai.com/index/introducing-gpt-6-2-astra-sol/ ）。Astraが分担、Solが実装は投稿者の推奨運用であり、公式の固定仕様・最適保証ではない。
- OpenAIのハーネス事例（ https://openai.com/index/harness-engineering/ ）では約5か月・約100万行・約1,500 PRと3名の担当者を報告。成功条件はリポジトリ設計・テスト・介入・レビュー込み。「一晩で同等」「10チームで毎月1万ドル削減」の実測根拠は投稿にない。24hのPersistentは対象APIの設定・評価条件であり、利用枠・タスク完遂保証ではない（ https://developers.openai.com/api/docs/guides/persistent-reasoning ）。
- pluginsの既定marketplace.json（blob ea8a0c4bc453）は配列65件。APIキー経路・プラグイン別の可用性、必要認証・ライセンスは別。Dimillianのreview-swarm/SKILL.md（blob d88413d80e60）に独立4役の読み取り専用レビューを確認。
- 引用記事のAgent37は第三者の有料運用基盤。公式 https://www.agent37.com/docs/agents-api/billing と https://www.agent37.com/pricing ではプリペイドの分単位計算資源・保存領域課金、カード登録後の一度限り$5特典を確認。停止中も保存領域費用は残る。API/AI契約枠と別で、自動化のために無条件で登録・課金すべきではない。モデル費の例：公式 https://developers.openai.com/api/docs/guides/latest-model はAstra入$8/100万・出$40/100万トークン（変動に注意）。長時間×10チーム並列というだけで利益は保証されない。OpenAIシステムカード https://deploymentsafety.openai.com/gpt-6-3-astra/agentreplay も長時間の粘り強さと停止・許可境界のリスクを指摘。

## 20件別評価（一次／二次の順、各根拠は公開README・GitHubメタデータ、実行未検証）
01. AGENTS.md｜A++/A（既存運用の参考） https://github.com/agentsmd/agents.md ／ MIT ／ README 8ce701e74909
  エージェント用規則の公開形式。AI-HarnessのHARNESS/Rules/Workflowと同じ情報を二重に持たず、入口から根拠文書へ案内する。命令ファイル自体は権限を与えない。
02. Harness Engineering｜A++/A+（設計参考） https://github.com/lopopolo/harness-engineering ／ CC-BY-4.0 ／ README c721b31e6a0d
  Ryan Lopopoloの資料集。モデル性能を固定して文脈・道具・検証を改善する思想。既存TRINITYや品質実証の統治に重なる。資料引用は帰属明記。
03. OpenAI Cookbook｜A+/A（参照） https://github.com/openai/openai-cookbook ／ MIT ／ README 11b017c2dfc0
  公式API実装例、構造化出力・テスト等。必要機能単位で選択。API契約・費用は別。
04. OpenAI Plugins｜A+/A+（選択利用） https://github.com/openai/plugins ／ ライセンス未確認（個別確認）／ README e901b40b9d64
  Codex公式プラグイン例65件。iOS等の開発スキルも参考。全部導入せず既存スキル・権限と比較、manifest・MCP接続先を個別確認。
05. Agent Scripts｜A+/A（参考） https://github.com/steipete/agent-scripts ／ MIT ／ README 2c416aa08d57
  共通ルール、スキル、hook、補助スクリプト。作者個人環境向け。個人ルールの丸ごと移植や自動同期は行わない。
06. Symphony｜A++/A+（優先検証） https://github.com/openai/symphony ／ Apache-2.0 ／ README e0f24a048407
  Linearのチケットを監視し、独立実装・証跡・PRに結び付ける。READMEはtrusted環境向けengineering preview。黒板の作業依頼から実装用Jobに変換する発想に最も近い。Linear導入不要な現行黒板と比較し、書込みゲートを残す。
07. Agents SDK Python｜A+/A（候補） https://github.com/openai/openai-agents-python ／ MIT ／ README 0037aed516fe
  handoff、guardrails、tracing、sandbox agent。HermesやTRINITYで未解決の処理のみ検討。traceに個人情報を入れず、API費用別管理。
08. Agents SDK JS/TS｜A+/A（候補） https://github.com/openai/openai-agents-js ／ MIT ／ README 26666e2471fe
  TypeScript用同体系。既存Webアプリに合う場合選択。07との同時採用不要。
09. acpx｜A++/A+（優先検証） https://github.com/openclaw/acpx ／ MIT ／ README b2168bbe70f0
  Agent Client Protocol (ACP) によるCLI間セッション、機械可読出力、権限制御。Codex等を同じ操作形式で扱う候補。各エージェントの認証・権限・対応機能が別。未知スクリプトの実行や接続先認証自動化は未承認。
10. Codex｜A+/A（既存利用） https://github.com/openai/codex ／ Apache-2.0 ／ README 06b02fced7db
  公式のCLI/IDE/Cloud coding agent。新規導入ではなく既存Work/Codex承認と利用枠を踏襲する。
11. codex-universal｜A/A（参考） https://github.com/openai/codex-universal ／ ライセンス未確認／ README 076134e36721
  Codexの環境を参考にしたDockerイメージで、公式はクラウドと同一ではないと記載。Linux amd64/arm64差あり。ローカル再現が必要な時だけ比較し、タグ・digest・依存を確認。
12. Crabbox｜A+/A（候補） https://github.com/openclaw/crabbox ／ MIT ／ README 79a70f33fbe8
  ローカルコンテナ/VMやクラウドで別計算環境を用意、テストやUI確認の分離に有用。Windows/macOS/Linuxの対応はprovider依存、ホスト・認証・料金別。既存DotクラウドやWorkで十分な場合は不要。
13. MCPorter｜A++/A+（優先検証） https://github.com/openclaw/mcporter ／ MIT ／ README 23fdf46781de
  MCPツールをTS・CLI・スクリプトで呼ぶ。決まった作業をコード化してモデルの往復を減らす候補。既存MCP権限境界と比較し、許可済みツールのみ。スクレイピングや外部データの命令化に注意。
14. Dimillian Skills｜A++/A+（優先検証） https://github.com/Dimillian/Skills ／ MIT ／ README c4e96bbddaa7
  review-swarmは4方向（意図・退行、セキュリティ、性能・信頼性、契約・テスト）の読み取り専用レビュー。既存の検証部長・TRINITYと親和性が高い。4役分の利用枠は増えるため大規模差分だけ。
15. Codex Security｜A++/A+（優先検証） https://github.com/openai/codex-security ／ Apache-2.0 ／ README 89602b130836
  脆弱性スキャン・検証・修正支援。機密がレポートに含まれ得ると公式自身が注意。書込みなしで最小検証し、権限・費用・ログの共有先を確認。無許可対象は調べない。
16. Computer Use Sample Apps｜A+/A（参考） https://github.com/openai/openai-cua-sample-app ／ MIT ／ README 3366ac71770d
  PlaywrightのブラウザーとPyAutoGUIデスクトップの動作例。実画面検証に有用だが純粋にサンプル、対応するAPI権限や課金が必要。既存のブラウザー操作/サイトQAで不足するところ限定。
17. Oracle｜A+/A（候補） https://github.com/steipete/oracle ／ MIT ／ README d99b136c42d6
  質問と選択ファイルを束ねて別モデルへレビュー依頼、dry-runで送信前確認。個人情報や非公開repo丸ごとの外部送信を避ける。今の独立検証担当で代替可能。
18. Codex Action｜A+/A（条件付き候補） https://github.com/openai/codex-action ／ Apache-2.0 ／ README 639e7ee9e3fe
  GitHub ActionsからCodexを制限権限で呼ぶ。API/OIDC認証・ランナー・費用に注意。PRの自動マージ・main変更を承認しない。
19. ClawSweeper｜A+/B（HOLD） https://github.com/openclaw/clawsweeper ／ MIT ／ README d53efa465797
  定期レビューと確定的な安全ゲートによる高信頼クローズ提案。ホストは第三者repoの無料レビューサービスではない。個人repoのissue/PR数では自動クローズの実益が未確認。提案だけ参考。
20. CodexBar｜A+/A（参考） https://github.com/steipete/CodexBar ／ MIT ／ README 31bf38efef22
  AI利用枠・残量・リセット表示。公式READMEはmacOS 14+とLinux desktop/CLIを案内。Windowsネイティブ・iPhone動作は未確認。OAuth・APIキー・Cookie・ローカルファイル等の取得経路は個別確認し、既存使用量監視アプリで代替できる範囲を調査。

## 重複と追加価値
developmentツリー819パス（truncated=false、commit 8044ecc8）、技術判断台帳と関連6文書以上、Airtable Harness Inbox 206件の名称・説明・URL等を照合。完全同一のこの20件の統合調査は確認できないが、全本文・未同期草稿まで網羅していないためUNCONFIRMED。AGENTS.mdの信頼境界は research/2026-10-27-agent-instruction-file-trust-boundary.md、Astra本体は incubator/proposals/2026-12-17-chatgpt-codex-astra-update.md、並列運用は 2026-09-20-dynamic-agent-team-composition.md、2026-12-17-orca-multi-agent-runtime.md、2026-12-17-agent-autoloop.md、2026-10-12-openrig-agent-team-orchestration.md、共通思想は research/2026-10-27-agent-harness-industry-convergence.md に既存の関連評価あり。既存プロポーザルの再保存・上書きはしない。新規の価値は個別20件の採用ではなく、これらを「作業依頼→予算・実行→独立検証→人間承認」という同一の工場フローとして整理した比較である。

## BOSS環境への最小実装提案（別承認）
現行の黒板・依頼フォーム・既存スキル・TRINITYを維持。
1. 依頼を成果物／条件／検証コマンド／予算・停止時刻／権限の型付きチケットに統一。実行許可をチケット本文だけで判定しない。
2. 仮フォルダ上で1件、1作業環境、1検証担当。機密・本番接続なし、指定範囲外・繰返し・期限・利用量超過で停止。検証部長は書込み不可。ツール結果と検証ログが通っても最終決裁はBOSS。
3. 既存作業と比較し、同じ完了条件で作業時間、修正回数、API/利用枠、ローカルテストの証跡、失敗時停止を計測。4並列以上は明確な独立性と費用上限を確認してから。実行後の本番反映、外部サービス登録、支払い、Core/TRINITY変更は別承認。
4. 提案はまずSymphonyのチケット設計・Dimillianの独立レビュー手法を参照し、acpx/MCPorter/Codex Securityは必要性が証明された時のみ個別に検証する。すべてのOSSは導入前に該当版のコード・ロックファイル・権限・配布物を確認。費用削減は未計測。

Implementation: NOT_IMPLEMENTED
Installation: NONE
Recall: Movez, Software Factory, GPT-6.3 Astra, GPT-6.2 Sol, AGENTS.md, Harness Engineering, Cookbook, Plugins, Agent Scripts, Symphony, Agents SDK, acpx, Codex, codex-universal, Crabbox, MCPorter, Dimillian, Codex Security, CUA, Oracle, Codex Action, ClawSweeper, CodexBar, Agent37, Persistent mode, budget, review swarm, 黒板, TRINITY