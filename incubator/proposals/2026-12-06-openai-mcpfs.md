# OpenAI mcpfs

- 評価日: 2026-12-06 JST
- 出典: Grok Observer / Harness Inbox
- 関連領域: MCP / Agent Runtime
- 対象バッチ: Observer Runs `recE0zCOssDZHPWB5`（2026-12-06 JST、取り込み・書き込み・照合 3/3/3）。先行チャットはmcpfs・Yogurtのみを暫定評価。Paseoの欠落原因は未確認。
- 重複判定: UNCONFIRMED。developmentのファイル一覧・技術判断台帳・関連提案と、Airtableの名称・URLを照合し、同一の保存済み評価は確認できなかった。全本文と未保存ドラフトの網羅照合は未実施。
- 取り込み日: 2026-12-06 JST。Inboxの観測日時は12月5日だが、Observer Runsの記載と同時作成の記録から12月6日取り込み分と確認した。

- Inbox: `recGHctpdRPOxN21A`。Grok: MEDIUM／CONFIRMED／EXPERIMENT。
- ChatGPT一次: A++（先行暫定）。シェル中心の実行環境にMCPの探索・利用経路を増やす価値がある。
- 二次: A+／CANDIDATE。資料上の仕組みは確認、実環境の効果は未検証。[OpenAIのREADME](https://github.com/openai/mcpfs)によると、Linux FUSEまたはvirtio-fsで公開し、ツールは実行可能なBashスクリプトとして見える。開発者向けデモで本番用ではない。読み取り専用なのはファイルシステムで、実行先のMCPツールが状態を変えないという意味ではない。virtio-fsでは実行後に結果のバッファ不足でエラーになる場合もある。
- 最小検証: 隔離したLinux環境で、同じ公開読み取り専用MCPをネイティブ接続と比較。適切なツールの発見率、時間、トークン数を計測する。最初は本番資格情報や書き込み先を接続しない。トークン削減は比較前に主張しない。

- 状態: 研究候補。保存は採用・導入・本番接続・Core/TRINITYの変更を承認しない。
