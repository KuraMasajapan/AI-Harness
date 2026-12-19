# TsubuNova — AI連携対応ゲームVFX制作環境

評価日：2026-12-19
Source: Human-submitted
評価規定：2026-12-19.1
一次評価：A++
二次評価：A++
Evidence: CONFIRMED（公式仕様・配布情報）
Dedup: UNCONFIRMED
Decision: CANDIDATE
License: MIT
確認バージョン：v4.4.0

## 情報源

紹介投稿：
https://x.com/nagi_aiwatch/status/2133856855609025013

引用元・開発者：
https://x.com/HarukiExplorer/status/2133236531192315952

GitHub：
https://github.com/HarukiExplorer/tsubunova

MCP：
https://github.com/HarukiExplorer/tsubunova/blob/main/mcp/README.md

デモ：
https://tsubunova-demo.h72067341.workers.dev/

素材：
https://github.com/HarukiExplorer/tsubunova/releases/latest/download/TsubuNova-Flipbooks.zip

## 概要

パーツ組み合わせ式の3DゲームVFX制作環境。
AI・コード不要で制作可能。
Codex、Claude等からのMCP操作にも対応。

## 主要機能

- 22カテゴリー・240パーツ
- 72種類の組み合わせ作例
- 312種類の編集可能プロジェクト
- 各64フレームの透過PNGシート
- 飛翔体・着弾エフェクト制作
- Unreal Engine 5.8、Unity 6、
  Godot 4.8 .NETへの書き出し
- ローカルMCPによる生成・調整・比較・出力
- 日本語対応

## 既存技術との比較

tsParticles、Vanta.js、WebGL Fluid Simulation、
Shaders Desktop等と部分的に関連。

直接競合はEffekseer。
無料の既存VFX制作環境に対し、
MCP連携、完成素材の一括利用、
ブラウザ体験、編集可能な作例群に
追加価値を認める。

## 適用候補

- ハングファイヤ
- 2Dターン制砲撃ゲーム
- Robloxゲーム開発
- Webゲーム・UI演出
- 機体固有の発射・着弾・回復・防御演出
- AIエージェントによる素材制作工程

## 制約・未確認事項

更新頻度が非常に高く、互換性と
長期安定性は未確認。

Google Playground、Robloxへの直接統合、
MuseおよびChatGPT WorkからのMCP接続、
実機描画性能、各種ゲームエンジンでの
再現性は未検証。

MITの表示義務及び同梱の第三者素材、
効果音等の個別条件を利用前に確認する。

## 最小検証

既存PNGシートを使い2Dゲーム上で
発射・着弾・連鎖爆発を再生する。
透過品質、フレームレート、メモリ消費、
複数同時描画、スマホ負荷を確認する。
その後、MCPによる自動制作を検討する。

## Recall triggers

VFX、パーティクル、爆発、砲撃、着弾、
魔法、シェーダー、スプライトシート、
Flipbook、ゲーム素材、MCP、Effekseer、
ハングファイヤ、Roblox

Implementation: NOT IMPLEMENTED
Installation: NONE

保存はインストール・実装を承認しない。
