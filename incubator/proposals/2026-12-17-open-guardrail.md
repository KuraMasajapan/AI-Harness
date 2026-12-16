# OpenGuardrail — 証拠に基づく実行許可

評価日：2026-12-17 JST
観測日：2026-12-16 JST
Source: Grok Observer
Inbox: rec0SAtRHqUWqyXGF
一次評価：HIGH / CONFIRMED / EXPERIMENT（Grok）
二次評価：A++
Evidence: CONFIRMED（公式機能）
Dedup: UNCONFIRMED
Decision: CANDIDATE

## 出典
https://github.com/alibaba/open-guardrail
https://github.com/alibaba/open-guardrail/blob/main/docs/guardrailspec-reference.md
https://github.com/alibaba/open-guardrail/blob/main/integrations/mcp-proxy/README.md
https://github.com/alibaba/open-guardrail/blob/main/docs/access.md

## 評価
Apache-2.0の実行制御基盤。
YAMLで検証条件と必要証拠を定義し、条件を満たす場合のみ実行を許可する。
MCPプロキシでは許可を対象ツール、引数、ポリシー、有効期限に関連付ける。
TRINITYのValidationおよびHuman Authorityを補強する候補。

証拠の構造と充足は検証するが、観測自体の真偽は保証しない。
対象外の操作は通過し、プロキシを経由しない操作も制御できない。
管理APIには標準の管理者認証がなく、ネットワーク隔離が必要。
許可の再利用は操作の一回限りの実行を保証しない。
v1alpha1のプレビューであり、性能と安全性は未実測。

## 最小検証
隔離環境の模擬MCPに対し、正常・証拠不足・引数変更・許可期限切れ・未定義操作・重複実行を比較する。
Human承認は既存機構から分離しない。

## 制約
developmentツリー、技術判断台帳、Airtable名称・URL、利用可能なGitHub検索を照合。全本文・未保存ドラフトおよび2026-10-13評価方針原文は未確認。

Implementation: NOT IMPLEMENTED
Installation: NONE
保存は導入・Core/TRINITY変更を承認しない。
