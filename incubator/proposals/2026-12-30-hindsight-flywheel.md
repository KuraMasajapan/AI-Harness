# Hindsight Flywheel — 成果指標と実行履歴に基づくエージェントチーム

評価日：2026-12-30 JST。Source: Grok Observer reciD9w5kZMILANjm（12/30 17:42 JST）。基準 research-dedup 2026-12-19.1（2e1f6d664b91）。
一次：HIGH / CONFIRMED / EXPERIMENT（Grok原評価：長期チーム、永続記憶、HITL、既存契約による運用。起動頻度・記憶汚染・承認疲れのリスク）。
二次：A+ / CANDIDATE（設計・隔離環境の比較候補。常時稼働・全面導入は保留）。Evidence：CONFIRMED（公式12/29発表、MIT、公開実装、npm 0.1.1、ドキュメントとテストコード）、UNVERIFIED（テストの実行結果、独立性能・費用、長期品質、実機導入）。

FlywheelはHindsight記憶エンジンそのものではなく、その上で目標指標・計画・タスク・成果物・人の承認・実験レビューを管理する制御層。Postgresで状態を管理し、割り当て・返信・定期処理を契機にagentを起動、結果とレビューを記憶に反映。公式実験テストは承認された機能、測定対象、レビュー日、二重実験の拒否を確認する設計。lookbackテストは参照元を伴うレビュー、記憶サービス停止時の再送、重複防止、他レビューの参照拒否を含む。公開コードがあることと試験合格を区別する。GitHub main fddb5037fd780d1ff3f869725619ec0455545be4、LICENSE bb36ecb0f032、実験テスト7ce66b7a63b2、レビュー7f85aaf22d61。npm最新0.1.1確認、GitHub latest release APIは404。

Node.js 22.19以上、ローカルPostgres・Hindsight（初回数GBダウンロード）とCLI、ブラウザ。Windowsはターミナル常駐（標準のバックグラウンドサービスなし）。既存のChatGPT契約でCodex CLIを使う経路は公式資料に記載されるが、利用枠を免除するわけではない。記憶モデルは別APIキーまたはOllamaが必要。Hindsight Cloudも従量であり、Plusだけで全処理が無料になるとは言えない。CodexのAPIキー課金をunpricedとして予算上0計上する場合があると公式資料に明記され、画面上の予算だけで上限管理しない。

安全：公式のローカル待受、アクセストークン、AES-256-GCMの資格情報保護は文書確認。ただしモデルへツール結果等が送られ、保存先がローカルでも秘密非送信は保証されない。Codex CLI承認は無効、既定workspace-write。Claude・command方式のサンドボックスをFlywheel自身は設定しない。外部接続、期限後自動公開、5回承認後の確認緩和の選択肢を使わず、ネットワーク・OS分離、別個の最低権限、承認の版固定、外部送信禁止、費用上限、停止条件を試験する。バックアップに復号用鍵・.envが含まれるため厳重管理。

既存の12/24 Hindsight-Hermes記憶、9/20 Capability Flywheel/Content Flywheel（概念案）、TRINITY、黒板、RSI-Galaxyとは目的が重なる。今回の差分は成果指標とレビュー根拠をタスク実行・次回判断に接続する実装。BOSSのMUSAN工程の合格条件・改善記録、GROWgleの小規模イベント探索漏れ等を例に、既存の正本・固定制約・承認手順を変えずに試験可能。最小検証（未実施）：合成20課題でA=現行GitHub台帳＋黒板/定型スクリプト、B=同じ承認ポリシー、記憶ありのFlywheelを比較し、再起動後の状態保持、レビュー参照の正確さ、重複処理0、権限違反0、成功率、トークン・時間・運用費を計測。無改善ならA維持。API課金、ログイン、インストール、実装なし。

Dedup UNCONFIRMED（development 202110ced572、872パス非切断・対象413 Markdownで今回の名称/URL/ID検索成功、Hindsight関連3文書と台帳9331595ac7b4、Grok Inbox207件、黒板152件、会話検索を照合。完全同一は確認範囲内なし、他ブランチ・未保存草稿・全実装本文未網羅）。既存評価と相互参照し、保存前再照合。

Sources: https://github.com/hindsightai/flywheel/tree/fddb5037fd780d1ff3f869725619ec0455545be4 ; https://registry.npmjs.org/@hindsightai%2fflywheel/latest ; https://docs.hindsight.ai/flywheel/oss/get-started/install ; https://docs.hindsight.ai/flywheel/oss/concepts/harnesses ; https://docs.hindsight.ai/flywheel/oss/concepts/data-and-privacy ; https://docs.hindsight.ai/flywheel/oss/concepts/approvals ; https://www.globenewswire.com/news-release/2026/12/29/3428160/0/en/hindsight-ai-launches-flywheel-an-open-source-platform-for-outcome-driven-agent-teams.html
