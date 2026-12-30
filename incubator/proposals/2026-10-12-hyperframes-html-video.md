# HyperFrames — HTML to video

- Recorded: 2026-10-13 (source review: 2026-10-12)
- Source: https://github.com/heygen-com/hyperframes
- Status: KNOWLEDGE / VERIFICATION CANDIDATE
- Implementation: HOLD (not approved)
- Evidence boundary: public project documentation; no local execution, independent audit or benchmark reproduction

## Overview
Renders HTML/CSS/media and seekable animations into video with local tooling.

## AI-Harness relevance and constraints
Potential future educational animations and product demos. Evaluate rendering dependencies and output fidelity only when needed. HOLD.

## Next step
Revisit only when relevant to a concrete project need. Compare with existing components and verify original source before promoting to implementation. Preserve this note for Obsidian semantic retrieval.

## Follow-up review — multi-tool motion design workflow (2026-10-22)

- Trigger: user-shared social post claiming a 15-minute Claude Code motion-design studio using HyperFrames, Remotion, GSAP, LottieFiles, and Blender MCP.
- Decision: **CANDIDATE (research only)**; **implementation HOLD**. No install, integration, autonomous scheduling, or change to sealed/Core/Trinity behavior authorized.
- Evidence level: repository metadata and README inspection as of 2026-10-22. No local execution, rendered MP4 comparison, security audit, or cost benchmark.

### Primary-source verification

| Component | Official source | Verified role / scope |
| --- | --- | --- |
| HyperFrames (HeyGen) | https://github.com/heygen-com/hyperframes | Open-source HTML/CSS/media/seekable-animation to deterministic MP4 rendering; CLI and agent skills; README documents Claude Code plugin installation and support for Codex and other coding agents. GitHub metadata showed **68,983 stars** at review time (snapshot, not permanent). |
| Remotion Agent Skills | https://github.com/remotion-dev/skills | Official Remotion agent skills for React-based video creation, previews, rendering, captions, and related workflows. |
| GSAP | https://github.com/greensock/GSAP | JavaScript animation library with timelines and visual motion tooling. Licensing and use conditions must be reviewed for the intended use; do not infer unrestricted use from a social post. |
| LottieFiles Motion Design Skill | https://github.com/LottieFiles/motion-design-skill | AI-agent guidance for timing, easing, choreography, UI motion principles, and quality review; guidance, not an independent rendering engine. |
| MCP for Blender | https://github.com/ahujasid/mcp-for-blender | Third-party (not Blender-official) MCP integration for Blender scene manipulation, materials, rendering/visual verification, and Python execution. README documents both Claude Code and Codex setup. Repository was renamed from blender-mcp. |

### Claim boundaries

**Verified from source documentation:** HyperFrames can render HTML-based animations to MP4; agent plugin/skills workflows exist; Remotion, GSAP, LottieFiles, and Blender MCP repositories exist and offer the described categories of capability. HyperFrames documents planning, lint, preview, and rendering as part of its agent workflow.

**Not independently verified:** that the full five-tool stack reliably installs in 15 minutes; that a single prompt always produces a professional-quality finished video; that the entire workflow checks every frame before display; that a weekly /schedule command will work in every environment or safely wait for approval; that all usage is cost-free. Distinguish documented features from reproducible end-to-end behavior.

### AI-Harness fit and overlap

- Potential concrete applications: short demos for JARVIS Soul UI, growgle service introductions, NISA Scout explanation clips, and educational motion assets. These are **possibilities**, not approved requirements.
- Prefer a minimal standalone HyperFrames trial over immediately stacking five integrations. Compare output quality, reproducibility, render time, compute usage, and operator workload against existing HTML/CSS animation or Remotion-only approaches.
- The proposed agent pipeline (brief -> storyboard/plan -> assets -> animation -> preview/quality check -> MP4 -> human approval) is relevant to AI-Harness workflow and evaluation design; avoid duplicating existing Codex/Work capabilities without measurable benefit.
- Existing 2026-10-12 HyperFrames note is the canonical candidate; this review expands it rather than creating a duplicate.

### Safety and cost gates

- Do **not** run remote shell installers blindly (e.g. `curl ... | sh` or PowerShell `irm ... | iex`). Inspect pinned versions, source, permissions, and installer effects first; favor manual/least-privilege setup.
- Treat third-party skills and MCP servers as untrusted code/instructions until reviewed. Blender MCP can execute Python and manipulate local scenes/files; require sandboxing, restricted file/network permissions, and human approval for side effects.
- Distinguish free/open-source renderer components from AI-model/API charges, optional hosted rendering, licensed assets, and local GPU/CPU costs.
- Do not enable autonomous recurring production, publishing, or cloud upload during research. Keep human review before any outward-facing artifact.

### Proposed minimal verification (NOT STARTED)

1. Define a small, reproducible 5–10 second demo and acceptance criteria; inventory dependencies and licensing.
2. Review HyperFrames source/install path and run only in an isolated test workspace after separate human approval.
3. Generate MP4 locally; capture runtime, output size, frame correctness, deterministic re-render behavior, and failures.
4. Compare with a baseline (manual HTML animation or Remotion-only) and decide **PROMOTE / HOLD / REJECT** based on measured benefit.
5. Add GSAP/LottieFiles/Blender only if a specific quality or capability gap remains.

**Current disposition:** retain as **CANDIDATE / HOLD** in Proposal Incubator. This record is knowledge capture only, not authorization to implement.

## 2026-12-29 JST — MCP for Blenderの現行版・権限・ライセンス差分

Source：Human-submitted（10 reposの第3項）
Dedup：UPDATED。既存2026-10-22付追記の候補・改名記録を維持し、現行版の追加証拠を記録。
一次評価：A+（ChatGPT、MUSANの造形・材質・リグと確認工程の補助手段）
二次評価：A（CANDIDATE／実装HOLD、既存Blender Agent Skillsとheadless bpyがあるため必要時限定）
Evidence：CONFIRMED（公式README、pyproject、GPL原文）、安全性・品質・連携実測はUNVERIFIED。
適用基準：research-dedup 2026-12-19.1、blob 2e1f6d664b91。development全tree・256 Markdown・Airtable Inbox 217件照合。

公式：https://github.com/ahujasid/mcp-for-blender （旧ahujasid/blender-mcp）
README：https://github.com/ahujasid/mcp-for-blender/blob/main/README.md
pyproject：https://github.com/ahujasid/mcp-for-blender/blob/main/pyproject.toml
LICENSE：https://github.com/ahujasid/mcp-for-blender/blob/main/LICENSE

取得時mainのpyprojectは2.7.1、Python >=3.10、GPL-3.0-or-later。公式READMEは2.4.0からGPL v3以降、2.3.4以前はMITと説明。旧版のMIT条件を最新版へ流用しない。配布・改変・組込み時にGPLのソース提供義務等を確認し、自作3D成果物・素材の権利とは分離する。第三者製でBlender Foundation公式ではない。

MCPサーバーからBlenderアドオンへ接続し、シーン検索・画像確認・bpy実行・インポートを支援。Python任意実行は既定許可。READMEのBLENDER_MCP_SAFE_MODE=1はスクリプト検査の説明であり、OS隔離保証ではない。既定でも匿名利用記録を送信し、プロンプト等の収集はopt-in。DISABLE_TELEMETRY=trueで全計測を止められるとREADME記載。ネットワーク接続をlocalhostに限定し、遠隔・API・クラウドレンダー・外部生成・素材購入は未接続、別途承認を要する。インストーラーや任意コードを無確認実行しない。

既存BlenderのCLI/bpyでMUSANの正本・保護部品固定、同条件レンダー、計測、GLB再読込は実現可能。ライブ操作に具体的利点がある場合だけ別作業コピーで最小試験する。候補：単純な自作家具1点の寸法変更とGLB検品をheadless bpyとMCPで比較し、変更対象外の不変、視点固定、権限範囲、時間・修正回数・トークン、外部通信の有無を確認。元のB05/B06や正本は変更しない。インストール・接続・実行・課金なし。保存承認は導入承認ではない。
