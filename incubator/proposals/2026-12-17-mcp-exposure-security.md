# MCP公開時の自動攻撃リスク

評価日：2026-12-17 JST
観測日：2026-12-14 JST
Source: Grok Observer
Inbox: recBadwugcKsDHXGq
一次評価：HIGH / SINGLE REPORT / EXPERIMENT（Grok）
二次評価：A+
Evidence: SINGLE REPORT（個別事例） / CONFIRMED（AWSの関連観測報告）
Dedup: UNCONFIRMED
Decision: CANDIDATE

投稿：https://x.com/ox0ffff/status/2132177101390229969
AWS：https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence

Weirで投稿本文を取得。公開MCPのツール定義に応じた自動化攻撃の観測報告を確認した。
個別ログや攻撃結果の独立検証はしていない。
AWSの2026-12-03公式報告も公開AI基盤を対象とする攻撃傾向を示しているが、同一事例の裏付けではない。

Obscura、コトハ、Hermes、自前MCPを外部AIやiPhoneから接続する構想に関連する。
認証、最小権限、許可対象の限定、秘密情報の分離、アクセスログ、通信の隔離を優先する。

最小検証：隔離した模擬MCPで未認証アクセス、権限外操作、許可範囲外データの取得が拒否されることを確認する。
実在の第三者環境への攻撃試験は含めない。

制約：developmentツリー、台帳、Airtable名称・URL、利用可能なGitHub検索を照合。全本文・未保存ドラフト、2026-10-13評価方針原文は未確認。

Implementation: NOT IMPLEMENTED
Installation: NONE
