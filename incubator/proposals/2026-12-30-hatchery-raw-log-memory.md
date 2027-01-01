# Hatchery — SQLite/FTS5によるイベントログの直接検索

評価日：2026-12-30 JST。Source: Grok Observer recmOK7hhyMxSzzxk（12/5 17:43 JST）。基準 research-dedup 2026-12-19.1（2e1f6d664b91）。
一次：HIGH / SINGLE REPORT / EXPERIMENT（Grok原評価：記憶抽出・圧縮を省き、ログ検索で費用低減の可能性）。
二次：A+ / CANDIDATE（設計検証）、Evidence：CONFIRMED（記事・公開コード・公開評価資料の案内）、SINGLE REPORT（著者の数値）、UNVERIFIED（独立追試・日本語検索・運用費）。

セッション単位のSQLite原ログと差分索引にFTS5を組み合わせ、検索・読み取り窓・SQL問い合わせを必要時に利用する。登録時にLLMへ毎回要約させない設計。公開lib/sessions.ts 8193f8a6fcd7に検索・参照・SQL API、返却結果上限、差分索引の定義あり。Bun 1.4+、uv/Python 3.11+、Tardigrade固定コミット、実評価にはモデルと一部外部採点APIを要する。README 95066e7cbbe7、LICENSE取得404、公開閲覧可能でも再利用許諾は確認できず、コードコピー・再配布しない。

著者報告：DolphinBench 600課題、GPT-5.6 Luna highで85.7%・$4.73、Graphon84.0%/$11.84、Mem0 70.7%/$96.21。LongMemEval V1 S94.6%・M92.2%、V2 79.8%は別の原ログ方式81.2%に未達。モデルを強くすると精度も費用も上昇する。記憶方式・モデル・判定・既報値の差を含む比較であり、全タスク1/20コスト・既存モデルの一律削減を保証しない。公開ベンチマークコードと軌跡/採点/費用ログへのリンクは確認、独立再現未実施。継続学習のwiki追記が強いモデルでは有効でなかったとの著者報告も、特定SQL課題の結果に留まる。

既存のHindsight、MemAP、GitHubの正本・記憶とレビュー、12/28の単純なハーネス方針と比較。残る利点は、固定ID・原文・時刻を保持した確定的な検索で要約の情報欠落を減らす可能性。BOSSの「スクリプトでできるルーティンはスクリプト」方針に合う。日本語はFTS5既定tokenizerが単語区切りを適切に処理できない場合があり、日本語固有の検索方式（trigram等）、構造化キー、削除/保持期間、閲覧権限、秘密・外部指示の分離が必要。全会話の無制限保存・無制限SQL・モデルへの一括送信は避ける。最低限の合成ログ30件でA=現行Markdown/メタデータ検索、B=独立実装SQLite/FTS5＋原文窓（日本語比較含む）、訂正・時系列・出典・削除・権限拒否・ノイズ・再起動を固定して精度、検索返却量、トークン、時間、誤想起を測る。追加費用/インストール/実行/実装なし。

Dedup UNCONFIRMED（development 202110ced572・872パス、413対象Markdownで当該ID検索、台帳とファイル名関連語、Grok Inbox207件、黒板152件、会話検索を照合し同一の既存評価未確認。全ファイルの別名・未保存草稿未網羅）。

Sources: https://hatchery.build/blog/the-bitter-lesson-for-agent-memory ; https://github.com/clavia-labs/agent-memory-benchmarks ; https://github.com/clavia-labs/agent-memory-benchmarks/blob/main/lib/sessions.ts ; https://huggingface.co/datasets/clavia-labs/agent-memory-benchmarks
