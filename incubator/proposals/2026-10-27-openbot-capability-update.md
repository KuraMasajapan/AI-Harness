---
status: research_update
created: 2026-10-27
decision: CANDIDATE / REFERENCE
implementation: HOLD
related_record: incubator/proposals/2026-10-20-openbot-ui-ux-reference.md
evidence_status: CONFIRMED_UPSTREAM
tags:
  - openbot
  - agent-workspace
  - multi-agent
  - skills
  - mobile
  - remote
  - computer-use
  - security
---

# OpenBot — Capability Update (2026-10-27)

Primary repository:
https://github.com/nightly-labs/openbot

Existing AI-Harness reference:
`incubator/proposals/2026-10-20-openbot-ui-ux-reference.md`

This note records **new capability observations** and does not replace the earlier UI/UX evaluation.

## Confirmed expanded capabilities

Current upstream documentation/code shows support for multiple agent/provider runtimes including:
- Codex
- Claude
- Grok
- Gemini
- Cursor
- Cline
- OpenCode

Additional capabilities now include or document:
- desktop and mobile clients
- self-hosted / remote server options
- Computer Use
- task / queue / team-style workflows
- agent-to-agent collaboration surfaces
- local Skill creation
- shared Skill library
- Skill revision/version handling
- import of Grok Bot agent settings, skills, routines and memories
- remote access patterns and hosted server infrastructure
- mobile approval interfaces

## Particularly relevant architecture pattern

OpenBot now has a clearer reusable-skill lifecycle:

```text
Agent discovers reusable workflow
   ↓
create_skill
   ↓
local shared skill library
   ↓
versioned revision
   ↓
install into other agents
```

This is relevant to AI-Harness / Hermes research around reusable skills and learned operating procedures.

## Security constraint remains critical

Upstream README / SECURITY.md still document the default agent runtime as:

```text
danger-full-access
approvalPolicy: never
```

Agents may access files, execute commands, use the network and control the embedded browser without per-action confirmation after initial consent.

Therefore:

- broad capability does not imply compatibility with AI-Harness authority boundaries
- mobile approval UI does not automatically mean all runtime actions are independently gated
- the runtime trust model remains materially broader than AI-Harness intends for consequential actions

## Updated assessment

Capabilities / UX: **A++ reference**
Reusable skill lifecycle: **A+ reference**
Security fit for direct adoption: **C / HOLD**
Full runtime adoption: **HOLD**

Prefer extracting:
- operator-console patterns
- task state presentation
- skill lifecycle ideas
- handoff UX
- agent collaboration concepts

Do not adopt the unrestricted runtime model without a separate enforcement-layer review.

## 2026-12-24 — OpenBot v0.95.0 再評価

Grok Observer recLHBS7DxmcByW6r（12/22 17:43 JST）。一次 HIGH / CONFIRMED / EXPERIMENT。二次 B / CONFIRMED（資料・API）／HOLD（直接導入）。Dedup UPDATED：GitHub APIでnightly-labs/openbotとopenbot-hub/openbotの同一ID 1332461149を確認。10/20・10/27正本のUI参照評価は維持。

公式 https://github.com/openbot-hub/openbot 、https://github.com/openbot-hub/openbot/security 、https://github.com/openbot-hub/openbot/releases/tag/v0.95.0 。v0.95.0公開は12/22 UTC、約19,111 stars（確認時）。Codex/Claude等、局所データ、モバイル、MCP・チーム運用。現行PolyForm Noncommercial 1.0.0、商用は別契約。0.1.11以前のApache-2.0と現行版を混同しない。SECURITYは既定全アクセス、Workspace only・Ask firstは提供元/OS次第で、ホスト隔離ではない旨を明記。11/26には認証済みタブの閲覧制限や資格情報露出等のアドバイザリが公表されているが、現行版の修正状況は未確認。UI/HITLとSkill移植の設計参照のみ維持し、Orca/Paseo/既存Harnessの承認制御を優先。追加費用・Windows/iPhone・権限境界・秘密なしのダミーrepoで優位性を実証できる場合のみ再評価。インストールなし。
