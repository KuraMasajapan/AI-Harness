# OpenMausBot — チーム設定の移植設計
評価日: 2026-12-21 JST｜Grok Observer / recpVfG0qgFrH2Y8g｜観測: 12-18 17:42 JST
一次（Grok）: HIGH / CONFIRMED / EXPERIMENT。ローカル優先のマルチエージェント運用と承認を評価。
二次: A / CONFIRMED（公開資料の機能） / CANDIDATE（設計参照のみ）。導入・実行なし。
公式: https://github.com/milind-soni/OpenMausBot
MCP: https://github.com/milind-soni/OpenMausBot/blob/main/docs/mcp-server.md

READMEでWindows x64ホスト、エージェント別端末、承認カード、秘密情報を除いたMarkdown/YAML移植を確認。ローカルMCPはstdio。連携数はREADME上Composio 500+、Grokの1,700+は未確認。OSS本体のApache-2.0はモデル・クラウド端末・接続サービスの無償運用を保証しない。PC停止中の常駐や既存Museの起動は未確認。
Orca/T3の管理、Hermesの個別エージェント運用と部分重複。developmentの提案・調査Markdown 202件と台帳に同一記録なし。TRINITYで持ち帰りたい差分は、秘密情報なしで移植し、取り込み直後は接続・定期処理をオフにする設計。必要になれば既存Markdownの手動移植と、架空チームの設定だけを静的に比較する。既存環境の置き換えは提案しない。
