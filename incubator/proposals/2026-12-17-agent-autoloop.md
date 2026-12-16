# Agent Autoloop — 人間の返答待ちを低コスト化する実行基盤

評価日：2026-12-17 JST
観測日：2026-12-12 JST
Source: Grok Observer
Inbox: rec1mOqsou4Tnz65A
一次評価：HIGH / CONFIRMED / EXPERIMENT（Grok）
二次評価：A++
Evidence: CONFIRMED（公式機能）
Dedup: UNCONFIRMED
Decision: CANDIDATE

## 出典
https://github.com/KKKKhazix/agent-autoloop
https://github.com/KKKKhazix/agent-autoloop/blob/main/docs/protocol.md

## 評価
MITライセンス。Windows、macOS、Linux対応。
Node.js 24以上、Git、認証済みCLIエージェント等が必要。
Codex、Claude Code等をイベント駆動で起動し、人間への質問が必要になった時点で処理を終了する。
待機状態を保持し、返答を受信した後に会話を再開する。
待機中のAIプロセスと推論消費を削減するが、軽量な管理基盤は稼働を必要とする。

コトハ、Hermes、Muse連携、TRINITYのHuman-in-the-loop運用への応用価値が高い。
Slack・Discord等のWebhook連携は公式資料に記載されるが、一部は模擬接続による開発元検証のみ。
本体の動作、実際の利用枠消費、認証・権限境界は未検証。
既存契約の利用条件、外部入力の命令化、回答者認証、重複イベント、無承認の自動実行に注意する。

## 最小検証
Windows上のダミープロジェクトで質問・待機・返答・再開を実施し、待機時のプロセス、利用量、再起動復旧、未承認操作の拒否を測定する。

## 制約
developmentツリー、技術判断台帳、Airtable名称・URL、利用可能なGitHub検索を照合。全本文・未保存ドラフトおよび2026-10-13評価方針原文は未確認。

Implementation: NOT IMPLEMENTED
Installation: NONE
保存は導入、認証接続、課金、Core/TRINITY変更を承認しない。
