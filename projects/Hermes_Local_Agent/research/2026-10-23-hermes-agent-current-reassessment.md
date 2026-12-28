---
document_type: project_reassessment
date: 2026-10-23
project: Hermes Local Agent
source_repository: "https://github.com/NousResearch/hermes-agent"
relationship: REINFORCE
decision: CANDIDATE
implementation: HOLD
stage_1_rank: A++
stage_2_rank: A++
evidence_status: "OFFICIAL REPOSITORY / README CONFIRMED; LOCAL DEPLOYMENT UNTESTED"
---

# Hermes Agent — Current Reassessment

## Status

**Stage 1: A++**  
**Stage 2: A++**  
**Relationship: REINFORCE**  
**Implementation: HOLD**

This is not a new candidate.

Hermes Agent is already the subject of the Hermes Local Agent project. This note records that the current upstream project remains strongly aligned with the existing project hypothesis.

## 1. Officially confirmed current scope

Official repository:

- https://github.com/NousResearch/hermes-agent
- MIT license
- active project

Current official README describes:

- terminal UI
- Telegram / Discord / Slack / WhatsApp / Signal / Email gateway paths
- model/provider switching
- agent-curated memory
- periodic memory nudges
- autonomous Skill creation
- Skill improvement during use
- FTS5 session search and summarization
- cron scheduling
- isolated subagents
- local / Docker / SSH / Modal / Daytona / Vercel Sandbox terminal backends
- MCP integration
- command approval and container isolation
- native Windows support
- local-model and custom-endpoint support

## 2. Relationship to existing project

Existing record:

- `projects/Hermes_Local_Agent/research/2026-10-15-hermes-agent-reinforcement.md`

That record already established:

- Phase 0
- staged local-first evaluation
- no immediate implementation
- GPU-free / modest-hardware entry where possible
- gradual Memory / Skills / Shell / File validation
- avoid recreating ChatGPT Work / Codex functionality

The present review **reinforces**, rather than replaces, that direction.

## 3. Why the candidate remains high priority

Hermes directly matches the long-term local-agent goal:

```text
local model / provider
       ↓
Hermes runtime
       ↓
Memory / Skills / Tools / Shell / File
       ↓
Human-gated operation
```

It also now has increasingly direct intersections with other saved candidates such as:

- Unsloth
- MCP
- local model endpoints
- Vercel Sandbox
- future local routing

## 4. Important boundary

Hermes having command approval, memory, Skills and sandbox backends does **not** mean it automatically satisfies AI-Harness governance.

AI-Harness still controls:

- Human authority
- Access boundaries
- project truth
- approval semantics
- evidence requirements
- promotion into durable memory / Core

## 5. Future comparison questions

When Phase 0 ends, compare at minimum:

```text
A: current local runtime / Ollama-style setup
B: Hermes + existing local runtime
C: Hermes + Unsloth local model layer
```

Measure:

- Windows setup
- CPU/RAM/GPU needs
- latency
- memory behavior
- Shell/File safety
- approval behavior
- restart/recovery
- duplication with existing ChatGPT / Codex workflows

## Decision

**REINFORCE EXISTING HERMES PROJECT**

No separate adoption decision is needed now.

Remain **IMPLEMENTATION HOLD / Phase 0** until the Human explicitly advances the project.

## 2026-12-28 追記 — Hermes Agent v1.1.2：完了した作業の定期実行提案

評価日：2026-12-28 JST。Source: Grok Observer recOdKx8u5HykN3xh（実createdTime 12/28 17:43:46 JST、元Date欄はUTCとして17:43表示されるため受付時刻はcreatedTime基準）。
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）。
一次：HIGH / CONFIRMED / EXPERIMENT（Grok原評価、定期化のHuman承認、低コストの無人実行、試験限定を重視）。
二次：A / CANDIDATE（設計参考、導入HOLD）。Dedup UPDATED（本ファイル既存Hermes評価への差分のみ。元のA++は維持）。
Evidence: CONFIRMED（公式リリース・合併PR、作者実測の報告）、UNVERIFIED（独立再現・BOSS環境での利用可否・安全性・費用）。

一次資料：https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.2 （release notes 12/27、公開表示12/28、commit d8778557d325）、https://github.com/NousResearch/hermes-agent/pull/176049 、https://github.com/NousResearch/hermes-agent/pull/176381 、https://github.com/NousResearch/hermes-agent/pull/176407 。

完了後、反復に適した仕事に定期実行案をカード表示し、明示Allowのみで保存。Denyでは保存せず、新規入力で閉じる。1チャット1回。試験は利用統計を共有する新規インストールの半数のみで、既存インストールやメッセージングアプリは対象外。CLI/Desktopの従来cron自体とは別。新規導入やテレメトリ同意を試験参加のために強制しない。Windows/Linuxのインストール・更新等E2Eに失敗しrelease時に免除されたテストがある。PR作者のDeepSeek端末試験では反復30/36件、単発3/36件に誤提案、Claude Sonnetでは8/12件・0/12件。参加制限を有効にする前の測定であり一般性能・費用ではない。#176381で入力文字が誤って承認扱いになったバグ、#176407でチャット再生成後の重複表示を修正したことを確認。独立再現なし。ファイル履歴と比較/復元、記憶レビュー、複数端末のグループチャットも公式資料に記載。包括安全保証ではない。

AI-Harnessとの差分：Dotの既存定期巡回・黒板・Human承認、MUSEやHermesの手動cronで目的達成可能。付加価値は「利用者がスケジュール機能を知らなくても、初回仕事を定期化する選択肢」を自動提示するUX。正常時はLLMゼロにするhypothesis-harnessや単純スクリプトと組み合わせる。提案と承認と実行は別、予定に費用・必要データ・停止条件を表示し、承認カードの偶発操作を防ぐ。MITの既存Hermes本体の採用はPhase 0のまま、推論・ホスト・保守費は別。

最小検証案（未実施）：既存の黒板巡回を例に、無秘密の架空タスク10件についてA手動cron、B定期提案カードを比較し、誤提案・意図しない承認・重複登録・実際のモデル呼出し・時間を測定。既存のHuman Authority・支出・外部送信確認は外さない。透明な試験参加条件とWindows安定版、再起動時の停止・再登録確認が前提。本格更新・接続・インストール・実行なし。

重複確認：development 848パス非省略、既存Hermes Local Agent再評価（blob 3e3e2b221e85）、関連extensions・台帳、黒板114件、Grok受付89件（11/17以降）で今回v1.1.2の保存済み追記は確認できない。全本文・未保存草稿は未網羅。保存前に当該正本の競合確認を行う。
