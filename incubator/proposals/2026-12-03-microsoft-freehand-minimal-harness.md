---
title: Microsoft Freehand — Minimal Agent Harness
date: 2026-12-03
status: CANDIDATE
source_type: Grok Observer
intake_record_id: recgPZcW0Aoqf3XW9
stage_1: A++
stage_2: A++
dedup_status: NEW
implementation: NOT_IMPLEMENTED
---

# Microsoft Freehand — 最小構成Harnessの比較研究

## 出典

- https://github.com/microsoft/FreeHand
- https://arxiv.org/abs/2612.02442
- https://microsoft.github.io/FreeHand/
- 受信日時：2026-12-03 17:42 JST
- Airtable：recgPZcW0Aoqf3XW9

## Grok評価

HIGH / CONFIRMED / EXPERIMENT。

過剰設計されたHarnessの置き換え候補。高性能モデルでの効率改善、低コスト化、可逆性を評価。標準サンドボックスの欠如と低性能モデルへの不適合を懸念する。

## ChatGPT一次評価：A++

Harnessの複雑性とモデル能力の関係を検証する重要な研究。

## 独立検証

公式README、LICENSE、セキュリティ仕様、ベンチマーク仕様、公式研究ページを確認。

約200語の説明、単一Bashツール、モデル主導のコンテキスト管理、費用・時間計測を中心とする。

開発元は5ベンチマーク・11設定で純正Harness比平均5.1ポイントの改善、49%の費用削減を報告。下位モデルでは純正Harnessが優位となる結果も報告されている。

研究論文の書誌・公開要旨は確認したが、arXiv本文の直接取得には失敗。独立追試は未実施。

## 既存研究との関係

- incubator/proposals/2026-10-16-harness-minimalism-counterhypothesis.md
- research/2026-10-27-agent-harness-industry-convergence.md
- incubator/proposals/2026-11-22-sign-in-with-chatgpt-token-sharing-oss.md
- incubator/proposals/2026-10-16-grok-agent-permission-approval-hold.md

既存のMinimalism研究に定量的な反証・比較材料を追加する。Freehand固有の保存済み記録は関連検索範囲内で確認されなかった。全本文の網羅検索は未実施。

## 費用・安全性

MITライセンス。macOS、Linux、WSL2対応。ChatGPT Plus/Pro認証をREADMEで確認したが、実際の利用条件と動作は未確認。モデル費用は別途。

標準サンドボックス・実行承認はない。pre_bashフックによるコマンド拒否機構は存在するが、隔離の代替とはしない。

実運用の認証情報、リポジトリ、個人情報を試験環境から分離する。

## 最小検証

A：現行Harness
B：手順・指示量を削減したHarness
C：Freehand

同一モデル、同一課題、同等の外部安全境界で成功率、費用、時間、権限違反、回帰、Human修正負担を比較する。高性能モデルと下位モデルを分けて評価する。

## ChatGPT二次評価：A++

CANDIDATE。

証拠：CONFIRMED（公開コード・公式研究結果の記載）。性能の独立再現はUNVERIFIED。

Grokは置き換え候補としたが、ChatGPTは既存Harnessの軽量化・適応的な制御深度を検証する比較研究候補とする。

Human Authority、Source of Truth、権限境界、検証機構の撤廃を正当化するものではない。

## 統治

現行research-dedup/SKILL.md、Mandatory Completion Gate、適用統治文書を取得済み。

2026-10-13評価方針原文は未確認。

本記録は実装、インストール、認証、Core変更、TRINITYのsealed境界変更を承認しない。

## 2026-12-24 — Pydantic AI Harness / Freehand 実装追加

Grok Observer recxtwoZ3D8myhCf7（12/23 17:42 JST）。一次 HIGH / CONFIRMED / EXPERIMENT。二次 A+ / CONFIRMED（公式実装仕様）／UNVERIFIED（削減の独立追試）／CANDIDATE。Dedup UPDATED：元研究は上記正本、Pydantic実装は新しい選択肢。元のA++を変更しない。

公式 https://pydantic.dev/docs/ai/harness/freehand/ と https://github.com/pydantic/pydantic-ai を確認。PydanticのFreehandは一つのshell、短い指示、モデル編集可能な会話ファイルと各ターンの使用量・時間・既知費用を表示する。PaxのFreehandプラグインで通常Coder等を切り替え、出力をファイルに退避し、標準では自動圧縮なし。独立したPermissions、SpendLimitsやsandbox workspaceと合成可能。既存Microsoft論文の数値はPydantic単独の実績ではない。MITプロジェクトだがモデル・VM費用は別。ローカルworkspaceのshellはルート外へアクセス可能、既定の会話ファイルはPOSIX所有者のみ、独自パスは権限・git除外が自動保証されず、会話毎に区別が必要。既存ガバナンスを維持し、同じ短い課題で従来/Freehand/必要最小ツールを同モデル、同安全境界、成功率・トークン・逸脱・時間で比較。インストール・認証・実行なし。


