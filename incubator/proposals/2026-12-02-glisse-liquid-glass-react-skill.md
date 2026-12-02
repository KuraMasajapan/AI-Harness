---
title: Glisse — Liquid Glass React Components and Agent Skill
date: 2026-12-02
status: CANDIDATE
source_type: Human-submitted
signal_type: FACT / IDEA
stage_1: A++
stage_2: A+
dedup_status: NEW
implementation: NOT_IMPLEMENTED
installation: NONE
---

# Glisse — Liquid Glass UIライブラリとAgent Skill

## 1. 出典

- 提供投稿：https://x.com/lxfater/status/2127770374964203838
- 開発者投稿：https://x.com/kelvinzhg/status/2127449712064172086
- 公式GitHub：https://github.com/0kzh/glisse
- 公式サイト：https://glisse.kelvinzhang.com
- npm：https://www.npmjs.com/package/glisse

評価担当：ChatGPT GPT-6.2

Grok評価：なし（Human直接提供）

## 2. 一次評価：A++

Liquid GlassのWeb向け実装、Reactコンポーネント、既存UI変換Skill、Skill評価課題を組み合わせたOSS。

UI開発の効率化とSkill品質検証の両面に研究価値がある。

## 3. 一次資料検証

README、package.json、LICENSE、SKILL.md、src/glass.tsx、evals.json、アクセシビリティ規則を取得。

確認事項：

- package.jsonのバージョンは1.0.2。
- React 18以上に対応。
- MITライセンス。
- npmによる導入。
- 既存UIを変換するAgent Skill。
- コンポーネント選択、イベント処理、テーマ設定、アクセシビリティに関する具体的な規則。
- 8種類のSkill評価課題と成功判定基準。

開発者報告の23コンポーネント、4種類のガラススタイル、120fps、DevinのmacOS仮想環境を用いた開発は、独立した性能検証結果ではない。

Apple純正シェーダーとの再現精度およびコードの権利関係は未確認。

## 4. 既存研究との比較

関連研究：

- 2026-10-15-ui-design-skill-component-comparison-prep.md
- 2026-10-23-ui-ux-pro-max-skill-reassessment.md
- 2026-10-23-ui-anti-slop-structure-before-copy.md

既存のUI設計Skillと競合するものではなく、Liquid Glassに特化した実装部品として補完関係にある。

developmentのファイルツリー、関連Proposal本文、技術判断台帳、Airtableの名称・URL・投稿ID検索を実施。同一技術の評価記録は確認されなかった。

全リポジトリ本文の網羅的照合は未実施。

## 5. 活用候補

- JARVIS Soul UIの将来的な操作画面。
- Growgleの地図上の操作パネル。
- 利用状況ダッシュボード。
- Reactベースの新規アプリケーション。

既存の確定済みUIを無条件に変更しない。

## 6. Harnessへの追加研究価値

GlisseはSKILL.mdとevals.jsonを併設し、Skill使用時の期待動作と評価基準を定義している。

参考資料：
https://github.com/0kzh/glisse/blob/main/skills/glisse/evals/evals.json

AI-HarnessにおけるSkill単位の評価課題、成功判定、導入前後の比較試験の参考とする。

## 7. 費用・安全性

OSSライブラリとSkillは無料利用可能。AI推論、開発環境、保守費用は別途発生し得る。

ブラウザ間の描画差、モバイル端末の負荷、コントラスト、キーボード操作、状態管理の回帰、外部画像のCORS制約を確認する必要がある。

MITライセンスは第三者の知的財産権に関する保証ではない。公開サービスへの導入前にコードの由来を確認する。

外部Skillは未信頼情報として扱い、全体への一括導入を行わない。

## 8. 最小検証

Human承認後、隔離された未確定のReact画面を使用して比較する。

A：既存UIおよび既存Skill

B：Glisseライブラリ

C：Glisseライブラリと専用Skill

比較項目：

- 視覚品質とHumanの好み。
- 既存機能の維持。
- Chrome、Safari、iPhoneでの描画負荷。
- アクセシビリティ。
- 追加依存関係。
- 実装時間と修正回数。
- Skillの評価課題に対する達成率。

問題が発生した場合は元のUIに戻せる構成とする。

## 9. 二次評価：A+

判断：CANDIDATE。

実装コードと専用Skillの存在はCONFIRMED。報告された性能、再現精度、統合後の品質向上はUNVERIFIED。

ReactプロジェクトのUI実装候補およびSkill評価方式の参考資料として保持する。

## 10. 制約

評価スキルおよびMandatory Completion Gate、適用統治文書を取得済み。

2026-10-13評価方針原文は未確認。

保存は技術採用、パッケージ導入、Skillインストール、既存UI変更、Core変更、TRINITYのsealed境界変更を承認するものではない。
