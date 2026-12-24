# Hindsight — Hermes / コトハの根拠付き永続記憶

評価日：2026-12-24 JST
Source: Grok Observer recfH1kZm0TZBEBTF（12/21 17:42 JST）
Stage 1: HIGH / MULTIPLE REPORTS・CONFIRMED existence / EXPERIMENT（Grok原評価、複数記憶エンジンの成熟）
Stage 2: A+ / CANDIDATE（Hindsightに限定）
Evidence: CONFIRMED（MIT、検索/保持/統合機能、Hermes連携の公開資料）／UNVERIFIED（独自ベンチの追試、実機、他クライアントの動作）
Dedup: UNCONFIRMED（development 812パス、提案・調査Markdownを205/217取得・ID/URL照合、台帳・governed-memory提案本文確認、12件取得失敗。完全一致なし）

事実、経験、統合観察、メンタルモデルをbankに保存。retain/recall/reflect API・MCP、意味・BM25・グラフ・時間の複合検索、出典・観察更新が公式文書で確認できる。Windows/Linux/Mac、埋込みPostgreSQLや外部DB、Ollama/llama.cpp等の局所モデル構成。MIT本体は無償、モデル・機材・常駐ホスト費は別。Hostedは初回$5クレジット、従量課金。開発者の性能主張は独立検証なし。Hermesに外部記憶プラグインとして対応。ただしクラウドや外部構成は毎ターンの会話・記憶や短縮されたツール引数を送る設計であり、データ転送範囲に注意。既定のローカルサーバー認証なし、秘密検出はbankごと任意で万能ではない。MCPがあるだけではDot/Museが直接接続可能とはいえない。

コトハの会話省略（例えば直前の『ある？』）はセッション文脈の問題も含むため、外部記憶だけで解決しない。現行のGitHub台帳・Hermes標準記憶・統治型長期記憶設計は維持し、Hindsightは補助検索の検証候補。最小：架空の事実20件・訂正・削除・アクセス拒否、2セッションで表現違いの再質問、根拠・誤想起・遅延・トークン・漏洩を既存Markdown/SQLiteと比較。外部送信禁止の隔離構成。PCでの処理負荷とクラウド常駐費を先に確認。Basic Memory・Cognee等は今回は個別再評価していない。導入・認証・試作なし。

Sources: https://github.com/hindsightai/hindsight ; https://github.com/hindsightai/hindsight/blob/main/LICENSE ; https://hindsight.ai/pricing ; https://hindsight.ai/oss/blog/2026/07/17/hermes-hindsight-open-stack ; https://github.com/NousResearch/hermes-agent/blob/main/plugin-catalog/hindsight.yaml ; https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/memory.md