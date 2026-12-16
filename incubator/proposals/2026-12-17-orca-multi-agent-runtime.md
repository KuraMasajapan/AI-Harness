# Orca — 複数AIエージェントの遠隔管理

評価日：2026-12-17 JST
観測日：2026-12-13 JST
Source: Grok Observer
Inbox: recyYrW7fraePC7jk
一次評価：HIGH / CONFIRMED / EXPERIMENT（Grok）
二次評価：A+
Evidence: CONFIRMED（公式機能）
Dedup: UNCONFIRMED
Decision: CANDIDATE

公式：https://github.com/stablyai/orca
権限：https://orca.dev/docs/agents/supported
iOS：https://apps.apple.com/us/app/orca-ide/id6766130217

MITライセンス。
Windows、macOS、Linuxとモバイル連携を公式資料で確認。
Git worktree単位の並列開発、既存CLIエージェント連携、遠隔操縦が可能。
Paseo、公式Codex Remoteと機能重複するが比較研究の価値がある。

公式資料では新規起動時の承認・サンドボックス迂回設定が既定と明記されている。
worktreeはセキュリティ隔離ではない。
検証時はManual権限に変更し、OSの隔離を別途用意すること。
既存契約の利用枠、テレメトリ、接続安全性、MCP Appsのバージョン固有動作は未検証。

最小検証：WindowsとiPhoneでダミーリポジトリの並列作業をPaseoおよび公式Remoteと比較する。権限拒否、再接続、RAM、ディスク消費を測定する。

制約：developmentツリー、台帳、Paseo既存文書、Airtable名称・URL、利用可能なGitHub検索を照合。全本文・未保存ドラフト、2026-10-13評価方針原文は未確認。

Implementation: NOT IMPLEMENTED
Installation: NONE
保存は導入・認証接続・Core/TRINITY変更を承認しない。
