# AgentGrade — MCPエージェントの反復A/B信頼性試験

評価日: 2027-01-01 JST
適用基準: research-dedup 2026-12-19.1（2e1f6d664b91）。development d99a411557c7f5589098c575fea8b42a0f877b51、非切断888パス、BBB/privateを除くMarkdown462/462本文をblob一致で取得、技術判断台帳85d53d6df810、Harness Inbox全223件（Grok212件）、過去チャットの名称検索を照合。未保存草稿・他ブランチ・非Markdown全文は未網羅。
Source: Grok Observer / reccoJm5iPMR902Or（11/19 17:43 JST作成）。過去ChatGPTの11月下旬・12/2の暫定評価と同一対象。GitHubの保存記録は確認範囲内になく、今回根拠を確定する。
一次: HIGH / CONFIRMED（repo実在） / EXPERIMENT。コードによる検証、失敗分類、反復比較。fixture準備・カバレッジが課題。
二次: A / CANDIDATE。Evidence CONFIRMED（README、MIT許諾、判定コード）、SINGLE REPORT（著者の実測報告）、UNVERIFIED（実環境への効果）。
Dedup: UNCONFIRMED（同repo保存なし、過去暫定評価に対応）。既存TRINITY・pytest・SkillEvaluatorと重複するが、MCPツール説明1箇所の変更が成否率に与える影響の反復測定に用途がある。

## 公式確認
- https://github.com/Tanishq67m/AgentGrade （README d33771c109a4、LICENSE 044594c1ba81、MIT）。PyPIパッケージ名はagentgrade-mcpで別名agentgradeと混同しない。
- https://github.com/Tanishq67m/AgentGrade/blob/main/src/agentgrade/checks.py （41d99f5f82a5）で数値、文字列、正規表現、指定ツール呼出の決定的チェックを確認。正答数値を含むだけで合格し得るので、回答の意味や処理の完了保証にはoracleが必要。
- YAMLのfixture、読み取り専用allowlist、各実行でコピー、モデル・MCP版・実行トレース、成否と95%信頼区間の報告。Ollamaでローカル実行可能、外部APIは別料金/データ条件、公式例はNode 24+等の依存。READMEは570超の計測と公式MCPサーバー課題を述べるが独立追試なし。初期開発段階。

## 実用判断
現Harnessの手動レビューや固定テストと比べ、再現性確保・小型モデル比較・説明改修前後の差を計測できる。一方、現在のプロジェクトは必ずしも自前MCPを持たず、AgentGradeのテスト記述と運用負担が生じるためA。ツール認可や隔離を置換しない。
最小検証: 承認後、秘密のない読み取り専用ダミーMCPの数値回答/失敗時停止/権限拒否5課題、説明変更前後各10回、固定モデルとfixtureで、正答率・信頼区間・失敗分類・時間・費用を比較。未承認の権限を与えない。トレースは秘密・PIIを消したものだけ。
状態: 保存承認待ち。実機、MCP接続、導入なし。
