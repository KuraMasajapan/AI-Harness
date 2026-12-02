# WebGL Fluid Simulation — Interactive Fluid Effects

- 評価日：2026-12-03
- 一次評価：A+
- 二次評価：A
- 判断：CANDIDATE
- 証拠：CONFIRMED（公開コードの存在・ライセンス）
- 重複判定：NEW（関連検索範囲内）
- 実装：未承認

## 出典

Human提供のt.design_creative_designer投稿画像。

Grok評価：なし。

公式資料：
- https://github.com/PavelDoGreat/WebGL-Fluid-Simulation
- https://paveldogreat.github.io/WebGL-Fluid-Simulation/

## 技術概要と検証

WebGLによるインタラクティブな流体シミュレーション。色彩や流体の動きを描画する。

公式README、LICENSEを確認。MITライセンス。モバイル対応は開発元の説明に基づく。

取得したリポジトリ情報では最終pushは2024-11-12。

一般的なnpmコンポーネントとしての導入方法は確認できなかった。

## 評価

JARVIS Soul UIの状態表示、インタラクティブアート、ゲーム演出に研究価値がある。

常時表示する一般的なWeb背景としては過剰な描画負荷となる可能性がある。

## 費用・安全性・比較

公開コードは無料利用可能。GPUサーバーは不要だが端末側の描画負荷が発生する。

Paper Shaders、tsParticles、静止画像と比較する。

公式コードとAIによる独自再実装を区別し、採用したコードの出典・ライセンスを保持する。

## 最小検証

隔離された小規模画面で、解像度を制限した流体描画を試験する。

iPhone、低スペックPCでフレームレート、発熱、タッチ操作、停止時のリソース解放を測定する。

WebGLが利用できない場合と視覚効果を停止した場合の代替表示を用意する。

性能は未実測。

## 統治

関連Proposal、developmentファイルツリー、技術判断台帳、Airtableを照合。同一評価は未発見。全本文の網羅検索は未実施。

2026-10-13評価方針原文は未確認。

保存は実装、インストール、Core変更の承認を意味しない。
