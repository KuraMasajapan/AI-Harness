# pmndrs/postprocessing — Three.js WebGLの画面後処理

評価日：2026-12-29 JST
Source：Human-submitted（10 reposの第7項）
一次評価：A+（ChatGPT、発光・品位向上の共通部品）
二次評価：A+（宵の泊地、箱庭、ネオン、映像表現に再利用可能。描画負荷と版依存に注意）
Evidence：CONFIRMED（README、EffectComposer実装、package.json、Zlib原文）、性能未実測
Decision：CANDIDATE／Dedup：NEW（確認範囲内）
適用基準：research-dedup 2026-12-19.1、blob 2e1f6d664b91。development tree c6606a23b9f5、854パス非省略、proposals/research/skills/UI_dev_Labの256 Markdown本文・判断台帳、Airtable Harness Inbox 217件を照合。同一保存済み評価なし。過去の候補言及・未保存草稿・その他プロジェクト全本文は未網羅。Shader Atlasの既存Shader資料と目的は重なるが、本ライブラリ自体の独立評価は未発見。

公式：https://github.com/pmndrs/postprocessing
README：https://github.com/pmndrs/postprocessing/blob/main/README.md
依存：https://github.com/pmndrs/postprocessing/blob/main/package.json
実装：https://github.com/pmndrs/postprocessing/blob/main/src/core/EffectComposer.js
Zlib：https://github.com/pmndrs/postprocessing/blob/main/LICENSE.md

Three.jsのWebGLレンダー後の画像へEffectComposer/RenderPass/EffectPassでBloom・被写界深度・色補正などを重ねるライブラリ。光源を置き換えたり形状・PBR材質そのものを改善したりするものではない。READMEはEffectPassの結合と1三角形によるフルスクリーン処理、線形色管理・HDRバッファと最後のトーンマッピングを記載。WebGLRenderer向けでありWebGPURenderer/TSLのRenderPipelineとは別。取得したmainの6.39.6はthree >=0.168.0 <0.188.0をpeer指定し、CloudAI-X Three.js Skillsが対象とするr188とは現状そのまま併用できない。版固定が必要。

Zlibは商用・改変・再配布可能だが出所偽装禁止、改変版の明示、ソース配布時の通知維持が必要。由来のThree.js MITコードはその条件も確認する。AI推論・有料APIは不要。既存Three.jsの標準UnrealBloomPassやWebGPU側のTSL効果で十分な場合はそれを使用し、無条件に重ねない。

最小検証案（未実施）：同一照明・カメラ・露出・解像度の小型ネオン箱庭で、無後処理／Three標準Bloom／pmndrs Bloomを比較。発光範囲、色潰れ、p95フレーム時間、GPU負荷、モバイル描画、コード量を測定。Shader Atlasに効果別登録するのは再現性確認後。未インストール、未実行、未課金。保存＝採用承認ではない。
