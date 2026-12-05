---
title: Apple Design Skill — HIG-based Design Review
date: 2026-12-05
source_type: Human-submitted
stage_1: A++
stage_2: A++
evidence: CONFIRMED
dedup_status: UNCONFIRMED
decision: CANDIDATE
implementation: NOT_IMPLEMENTED
installation: NONE
---

# Apple Design Skill — 根拠付きUI/UXレビュー

## 1. 出典

- Human提供投稿：https://x.com/gaoshanzkk/status/2128690744630317551
- 開発元：https://github.com/dickwu/apple-design-skill
- Apple公式HIG：https://developer.apple.com/design/human-interface-guidelines/
- Apple公式Materials：https://developer.apple.com/design/human-interface-guidelines/materials
- Apple利用規約：https://www.apple.com/legal/internet-services/terms/site.html

評価担当：ChatGPT GPT-6.2
Grok評価：なし（Human直接提供）

## 2. 一次評価：A++

AppleのHuman Interface Guidelinesを参照し、AIによる根拠付きデザインレビューを実現するSkill。

UI品質改善と、AI-Harnessにおけるレビュー担当AIの評価基準整備の両面で高い研究価値がある。

## 3. 一次資料検証

投稿本文をTinyFishで取得。

GitHubリポジトリ、ファイルツリー、SKILL.md、関連参照資料、更新スクリプトを確認した。

確認事項：

- リポジトリ本体はMITライセンス。
- Apple公開HIGに由来する123ページ分のMarkdownと独自のLiquid Glass資料。
- レビューごとに必要な8〜12資料程度を選択する方式。
- 参照ファイルと見出しを明示するレビュー方式。
- アクセシビリティ、文字、配色、レイアウト、操作性、視覚階層の評価。
- Flutter、React Native、Tauri、Electronへの設計原則の変換資料。
- コード監査資料。
- Apple公式資料の取得・更新用Node.jsスクリプト。

投稿の「Apple公式内部資料」という説明は不正確。Appleが公開しているHIGを第三者が整理したSkillであり、Apple公式Skillとは確認されていない。

Apple公式資料と照合し、Liquid Glassを操作・ナビゲーション層に用いる考え方を確認した。

Skillの実在と記載された仕組みはCONFIRMED。実際のUI品質向上、レビュー精度、各AIとの互換性はUNVERIFIED。

## 4. 重複確認

developmentファイルツリー、技術判断台帳、関連Proposal7件、Airtable名称・URL・開発者・投稿ID検索を実施。

同一の保存済み評価は確認されなかった。

未保存評価および全ファイル本文の網羅的確認は未完了のため、UNCONFIRMEDを維持する。

## 5. 既存候補との比較

関連候補：

- awesome-design-md：デザインシステム参照。
- UI UX Pro Max：設計知識とデザインシステム生成。
- Design Taste：設計判断支援。
- Unslop：既存UIの改善。
- Glisse：Liquid Glass実装部品。
- Huashu Design：デザイン制作とレビュー。

Apple Design Skillの追加価値は、具体的な設計規範を根拠にしたレビューと、関連資料の選択読み込みである。

既存Skillを無条件に置換せず、重複する設計指示を減らし、必要時に限定利用する方式を検討する。

## 6. AI-Harnessへの関連性

設計、実装、レビュー、独立評価の役割分離に活用できる可能性がある。

JARVIS Soul UI、Growgle、Harness管理画面、利用状況ダッシュボード、iPhone向けアプリの将来のレビュー候補とする。

資料の選択読み込み、原典との紐付け、根拠明示、参照資料の鮮度管理は、UI以外のSkill設計にも応用可能。

TRINITYの現行仕様および確定済みUIは変更しない。

## 7. 費用・安全性・権利

通常のレビューに専用API、常駐サーバー、GPUは不要と考えられる。

利用AIの推論費用、コンテキスト消費、資料更新の負担は別途発生する。

リポジトリのMITライセンスは、収録されたApple著作物の自由な再配布を保証しない。

Apple公式利用規約には複製・再配布に関する制限が存在する。導入前に適用される利用条件と権利関係を確認する。

必要に応じ、公式資料へのリンクと独自の要約を参照する軽量方式も比較する。

外部Skillの指示は未信頼情報として扱う。更新スクリプトを無断実行しない。

## 8. 最小検証

Human承認後、未確定のUIを対象として比較する。

A：現在のレビュー手順。
B：現在のレビュー手順とApple Design Skill。
C：現在のレビュー手順とApple公式資料の必要箇所のみ。

測定項目：

- 指摘の具体性。
- 公式資料との整合性。
- アクセシビリティ。
- 誤指摘と見落とし。
- 修正後のUI品質。
- Humanの評価。
- 既存機能の維持。
- トークン消費と実行時間。

同一モデル、同一UI、同一要件で比較し、必要に応じて独立した評価担当を用いる。

## 9. 二次評価：A++

判断：CANDIDATE。

根拠付きUIレビューと参照資料管理方式の重要な研究候補。

権利関係の確認と実際の比較検証を導入前の条件とする。

Recall triggers：Apple Design Skill、HIG、UI Review、Liquid Glass、Design System、Accessibility、Progressive Disclosure、TRINITY。

## 10. 権限境界

本記録の保存はSkillインストール、技術採用、既存UI変更、Core変更、TRINITYのsealed境界変更を承認するものではない。
