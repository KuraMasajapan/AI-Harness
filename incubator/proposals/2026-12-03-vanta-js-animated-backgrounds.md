# Vanta.js — Animated 3D Backgrounds

- 評価日：2026-12-03
- 一次評価：A+
- 二次評価：A
- 判断：CANDIDATE
- 証拠：CONFIRMED（公開仕様・ライセンス）
- 重複判定：NEW（関連検索範囲内）
- 実装：未承認

## 出典

Human提供のt.design_creative_designer投稿画像。

Grok評価：なし。

公式資料：
- https://github.com/tengbao/vanta
- https://www.vantajs.com/

## 技術概要と検証

Three.jsまたはp5.jsを使用した動的背景ライブラリ。波、霧、雲などの立体表現を提供する。

公式README、LICENSE.md、package.jsonを確認。MITライセンス。package.jsonのバージョンは0.5.24。

マウス・タッチ操作、描画オプション変更、インスタンス破棄に対応。

取得したリポジトリ情報では最終pushは2024-03-03。保守状況に懸念がある。

## 評価

Webサイトのメインビジュアル、ゲーム背景に研究価値がある。

Paper Shaders、Three.jsによる直接実装と比較する。

## 費用・安全性

無料利用可能。Three.jsまたはp5.jsへの依存がある。

依存バージョン、ブラウザ互換性、第三者由来シェーダーの権利、GPU負荷を確認する。

## 最小検証

未確定のWeb画面で静止背景、Vanta.js、Paper Shadersを比較する。

スマートフォンの描画負荷、操作性、画面遷移時のリソース解放、静止背景へのフォールバックを確認する。

性能は未実測。

## 統治

関連Proposal、developmentファイルツリー、技術判断台帳、Airtableを照合。同一評価は未発見。全本文の網羅検索は未実施。

2026-10-13評価方針原文は未確認。

保存は実装、インストール、Core変更の承認を意味しない。
