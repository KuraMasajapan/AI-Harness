# 主要6社のUIレイアウト・余白設計ガイド
評価日: 2026-12-22 JST
Source: Human-submitted / 一次・二次評価: ChatGPT（Grokなし）
評価基準: research-dedup 2026-12-19.1（2e1f6d664b91）
Decision: CANDIDATE（設計・レビュー用参照資料、未導入）

## 個別評価
| 公式資料 | 一次→二次 | 確認事項・使いどころ |
|---|---|---|
| [Apple HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout) | A+→A+ | 重要度順の配置、揃え、まとまり、段階的表示、size class、Safe Area、文字拡大・多言語・ウィンドウ変化への対応。iPhone/iPad向け画面・ゲームHUDのレビューに最適。既存Apple Design Skill（A++/A++）の原典として参照し、Skill自体は再評価・重複保存しない。 |
| [Google Material 3 Canonical layouts](https://m3.material.io/foundations/layout/canonical-examples/overview) | A+→A+ | feed、list-detail、supporting paneの3構成を画面幅に応じて使い分ける。[Android公式](https://developer.android.com/develop/adaptive-apps/guides/use-window-size-classes)で幅600dp未満、600–839dp、840dp以上の主要区分を確認。より大きい区分もある。dpはWeb CSS pxと同一視しない。みはらし畑や一覧・詳細画面のスマホ／PC両対応に有力。 |
| [Microsoft Fluent 2 Layout](https://fluent2.microsoft.design/layout) | A+→A+ | 4px基準、2/6/10はアイコン等を揃える例外。0〜56の公式トークン、近接と余白による階層、可変グリッド、Web/iOS/Androidで単位を区別。JARVISや管理ツールの余白・整列改善に有力。 |
| [IBM Carbon Spacing](https://www.carbondesignsystem.com/building-blocks/foundations/spacing/overview) | A→A | 2/4/8の倍数を使うspacing tokenと2x Grid。投稿の「2〜64px」は一部に過ぎず、96・160pxもある。数値、表、フォームが密な業務ダッシュボードの情報密度・グルーピング設計に適する。 |
| [Atlassian Spacing](https://atlassian.design/foundations/spacing) | A→A+ | 8pxを基準に0〜80pxの離散値を使う。2/4/6/12px等の端数も定義し、space.100=8px、space.200=16pxという意味付きトークンで管理。複数アプリをエージェントで保守する際の余白ルール共通化に特に有用。 |
| [Ant Design Layout](https://ant.design/docs/spec/layout/) / [Grid](https://ant.design/components/grid/) | A→A | 8を基準とする24分割のレイアウト。Row/Colで比率や列間隔を調整でき、PC業務画面の複数列や狭幅での折り返しに適する。Reactコンポーネント導入は必須でない。一般WebではCSS Gridでも再現可能。 |

## 根拠・重複
Evidence: CONFIRMED（各公式ページ上の仕様・推奨。Materialの直接ページは本文の取得制限があり、公式検索抜粋とAndroid公式の適応レイアウト資料で補完。実際の改善効果はUNVERIFIED）。
Dedup: Appleは関連既存記録あり。他5件はUNCONFIRMED（developmentの803パス、技術判断台帳、関連Proposal・JARVIS資料、Harness Inboxの名称・公式URL検索で同じ個別評価を発見せず。全本文・未保存草稿は未照合）。
- [Apple Design Skill](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-05-apple-design-skill.md)：A++/A++維持。
- [awesome-design-md](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-10-14-voltagent-awesome-design-md-ui-reference.md)：既存のデザイン参照・トークン方式と補完。今回の公式出典は規範、既存の第三者資料は参考例。
- [UI設計候補10件](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-10-15-ui-design-skill-component-comparison-prep.md)、[UI演出6候補](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-21-frontend-ui-motion-toolkit.md)とは役割が異なる。視覚効果ではなく構成・可読性・操作性の基礎を整える。

## 推奨運用（未実装）
同じ製品内で6種類のデザイントークンを混ぜない。個人Webアプリの初期案は4px刻み（8/16/24/32/48/64px中心）、狭幅では1列・適切なタッチ領域、広幅では必要に応じて一覧＋詳細。Appleをモバイルの制約、Materialを画面構成、FluentまたはAtlassianを余白管理、Carbon/Antを業務画面の参考にする。固有プロジェクトのDESIGN.mdに選定理由・例外・見本を記載。AIが原典を再読するのは変更・レビュー時だけ。
初回検証: みはらし畑の圃場一覧・詳細を同じデータと機能でA=現状、B=設計ルール適用の2案比較。320/390/768/1440 CSS px、横向き、文字拡大、キーボード、タッチ、崩れ・可読性・操作手数・修正回数を測る。具体的なブレークポイントは内容から決める。アプリの既存承認・権限は変えない。
公式Web資料の参照は無料、常駐サービス・外部API・追加ライブラリ不要。AIレビュー時の推論費用は別。各社の文章・図・ロゴ・コードの利用条件は別扱いとし、公式リンクと独自要約で保存。導入、Core変更、実アプリの変更は別承認。
