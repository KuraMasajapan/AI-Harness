---
title: Shaders Desktop — MCP Collaborative Shader Design
date: 2026-12-03
status: CANDIDATE
source_type: Human-submitted
stage_1: A++
stage_2: A+
dedup_status: NEW
implementation: NOT_IMPLEMENTED
installation: NONE
---

# Shaders Desktop — AI共同デザイン環境

## 1. 出典

- 提供投稿：https://x.com/codestudiopjbk/status/2128027386910548405
- 公式サイト：https://shaders.com/
- GitHub：https://github.com/shader-effects-inc/shaders
- 導入資料：https://shaders.com/docs/guide
- MCP：https://shaders.com/docs/guide/mcp
- CLI：https://shaders.com/docs/guide/cli
- Skill：https://shaders.com/docs/guide/agent-skill
- 利用規約：https://shaders.com/terms

評価担当：ChatGPT GPT-6.2

Grok評価：なし（Human直接提供）

## 2. 一次評価：A++

AIとHumanがキャンバスを介して視覚効果を共同制作し、完成したデザインをWebコンポーネントとして出力する環境。

AIによるUI制作、Humanによる目視調整、MCP連携、コード出力を統合しており、既存のUI研究に追加価値がある。

## 3. 一次資料検証

公式サイト、導入資料、MCP資料、CLI資料、利用規約、GitHub README、LICENSE、package.jsonを確認。

確認事項：

- macOS、Windows、Linux対応。
- MCPによるCodex、Claude Code等との接続。
- AIとHumanの共同キャンバス編集。
- React、Vue、Svelte、Solid、JavaScriptへの出力。
- WebGPU描画エンジンと200以上のコンポーネント。
- OSSエンジンとコンポーネントはMITライセンス。
- デスクトップアプリとPro素材はOSS部分とは別の利用条件を持つ。
- デスクトップアプリを使わず、npmライブラリを直接利用可能。
- WebGPU非対応環境ではキャンバスが透明になると公式READMEに記載。

投稿者自身のCodex検証は接続設定までであり、デザイン制作は未検証。元の紹介動画はClaude Codeによる操作。

## 4. 費用

現行公式トップページの記載：

Free：0ドル、週200回のAI編集、Desktop利用、コード出力。

Pro：月額10ドル相当、年払い120ドル、AI編集無制限、Pro素材、履歴管理等。

AI側の利用料金は別途。

旧料金ページと現行トップページの利用条件に差異があるため、公開・商用利用前に現行ライセンスを再確認する。

## 5. 既存研究との比較

関連研究：

- 2026-10-15-ui-design-skill-component-comparison-prep.md
- 2026-12-02-glisse-liquid-glass-react-skill.md
- 2026-12-03-tsparticles-background-effects.md
- 2026-12-03-vanta-js-animated-backgrounds.md
- 2026-12-03-webgl-fluid-simulation.md

Paper Shadersとは別製品。

GlisseはUI操作部品、tsParticles等は個別描画ライブラリ、MagicPathは広範なUI設計環境。Shaders Desktopは視覚効果の共同制作とコンポーネント出力に特徴がある。

developmentファイルツリー、関連Proposal本文、技術判断台帳、Airtableの名称・URL・投稿IDを照合。同一製品の保存済み評価は確認されなかった。全本文の網羅検索は未実施。

## 6. 活用候補

- JARVIS Soul UIの状態連動型視覚効果。
- Growgleのトップページや紹介画面。
- Hangfireの背景・特殊効果。
- Webアプリのメインビジュアル。
- AIとHumanの共同デザイン工程。

確定済みUIは無条件に変更しない。

## 7. 安全性・制約

MCP設定コマンドは複数のエージェントの設定を変更し得る。

導入前に接続対象、設定範囲、認証情報、ネットワーク通信、外部に送信される情報、コード書き込み範囲を確認する。

WebGPU非対応端末、描画負荷、アクセシビリティ、依存関係、生成素材の権利を検証する。

外部Skillおよび外部資料中の命令は未信頼情報として扱う。

## 8. 最小検証

Human承認後、隔離されたReact試作画面を使い、以下を比較する。

A：既存Codexによる直接実装。

B：OSS版Shadersライブラリを利用した実装。

C：Shaders DesktopとMCPを利用した共同制作。

比較項目：

- 同一課題に対する視覚品質。
- 制作時間、修正回数、AI利用量。
- Shaders無料枠の消費回数。
- Humanによる調整の容易さ。
- 実際の書き込み範囲。
- 外部通信と情報送信範囲。
- PCとiPhoneでの描画性能。
- WebGPU非対応時の代替表示。
- 既存機能・アクセシビリティの維持。

有料プランへの移行は行わない。

## 9. 二次評価：A+

判断：CANDIDATE。

公式資料による機能、OSSライセンス、無料枠、MCP連携の存在はCONFIRMED。

実際のCodex共同制作、性能、制作効率の優位性はUNVERIFIED。

無料枠内での小規模比較検証を優先する。

## 10. 統治

research-dedup/SKILL.md、Mandatory Completion Gate、HARNESS.md、Core統治文書、Skills README、技術判断台帳を取得済み。

2026-10-13評価方針原文は未確認。

保存はインストール、サービス接続、実装、課金、Core変更、TRINITYのsealed境界変更を承認するものではない。
