# tsParticles — Particle Background Effects

- 評価日：2026-12-03
- 一次評価：A+
- 二次評価：A+
- 判断：CANDIDATE
- 証拠：CONFIRMED（公開仕様・ライセンス）
- 重複判定：NEW（関連検索範囲内）
- 実装：未承認

## 出典

Human提供のt.design_creative_designer投稿画像。

Grok評価：なし。

公式資料：
- https://github.com/tsparticles/tsparticles
- https://particles.js.org/docs/

## 技術概要と検証

TypeScript製の粒子描画ライブラリ。React、Vue、通常のJavaScriptなどに対応。

公式README、LICENSE、package.json、設定資料を確認。MITライセンス。リポジトリのルートバージョンは4.6.0。2026-12-02の更新を確認。

粒子数、FPS制限、画面外停止、フォーカス喪失時の停止を設定できる。

## 評価

既存UI研究に対し、粒子表現と状態連動型アニメーションの選択肢を追加する。

JARVIS Soul UI、Hangfire、Webサイトの演出に適する可能性がある。

## 費用・安全性・比較

ライブラリは無料。AI利用料は別途。最小限のバンドルを選択し、依存関係を固定する。

CSSによる単純な粒子表現、Paper Shaders、Canvas UIと比較する。

## 最小検証

隔離された画面で、静止背景と粒子背景を比較する。iPhoneとPCでFPS、CPU/GPU負荷、操作遅延、視認性を確認する。

減速・停止設定、静止背景への切り替え、アクセシビリティを必須とする。

性能の優位性は未実測。

## 統治

関連Proposal、developmentファイルツリー、技術判断台帳、Airtableを照合。同一評価は未発見。全本文の網羅検索は未実施。

2026-10-13評価方針原文は未確認。

保存は実装、インストール、Core変更の承認を意味しない。
