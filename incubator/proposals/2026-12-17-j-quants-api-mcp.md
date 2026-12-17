# J-Quants API / MCP — 日本株の履歴・決算分析

評価日：2026-12-17
Source: Human-submitted
一次評価：A++（投稿全体）
二次評価：A+（投稿全体）
個別評価：A++
Evidence: CONFIRMED（公式資料で主要機能を確認、API接続は未検証）
Dedup: UNCONFIRMED
Decision: CANDIDATE

元投稿：https://x.com/syakkin3/status/2133156808277819613
詳細投稿：https://x.com/syakkin3/status/2133157371384078411

公式：https://jpx-jquants.com/ja/
MCP：https://mcp.jquants.com/mcp

JPXの株価・決算データを用いて、過去の条件を再現し分析する候補。公式リモートMCPを利用すると、対応クライアントから契約範囲のデータを取得できる。

評価時の月額はFree 0円（直近12週間を除く2年分）、Light 1,650円（5年）、Standard 3,300円（10年）、Premium 16,500円（最長20年）。Freeの遅延を考慮し、履歴検証に使う。利用先での接続可否、データの再配布条件は導入時に確認する。

最小検証：無料枠の対象期間で株式分割を含む1銘柄を選び、調整前後の株価と決算公表日を原資料と照合する。分析時点で未公表の情報を除外する。

Recall: J-Quants, JPX, MCP, 日本株, 株式分割, バックテスト
Implementation: NOT_IMPLEMENTED
Installation: NONE
