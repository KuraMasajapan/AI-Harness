# CloudAI-X Three.js Skills — バージョン固定の3D制作知識

評価日：2026-12-29 JST
Source：Human-submitted（10 reposの第2項、URL省略表記から公式リポジトリを特定）
一次評価：A++（ChatGPT、既存3D制作の版違い・読み込み失敗・再試作の削減）
二次評価：A+（AI-Harnessの既存Three.js制作とGLB最適化に直接適用可能）
Evidence：CONFIRMED（公式README・18個のSKILL.mdの存在・個別Skill・MIT原文）、SINGLE REPORT（作者の動作検証結果）
Decision：CANDIDATE／Dedup：NEW（確認範囲内）
適用基準：research-dedup 2026-12-19.1、blob 2e1f6d664b91。development tree c6606a23b9f5、854パス非省略、proposals/research/skills/UI_dev_Labの256 Markdown本文・判断台帳、Airtable Harness Inbox 217件を照合。同一保存済み評価なし。未保存草稿・その他プロジェクト全本文は未網羅。

公式：https://github.com/CloudAI-X/threejs-skills
README：https://github.com/CloudAI-X/threejs-skills/blob/main/README.md
MIT：https://github.com/CloudAI-X/threejs-skills/blob/main/LICENSE

Three.jsの実装を支援する18の文書型Skill。ローダー、GLB圧縮、Geometry、材質、照明、Shader、R3F、WebGPU/TSLなどを対象とする。READMEはthree r188、R3F 9.8.2、drei 10.7.9、gltf-transform CLI 4.5.1で例を検証したと説明するが、独立実証はまだない。実際の[ローダー](https://github.com/CloudAI-X/threejs-skills/blob/main/skills/threejs-loaders/SKILL.md)と[資産圧縮](https://github.com/CloudAI-X/threejs-skills/blob/main/skills/threejs-asset-pipeline/SKILL.md)を確認。Draco/meshopt/KTX2、環境光、キャッシュ・破棄、圧縮前後inspect・必要なdecoderの組合せを扱う。

既存Three.js・Blender Agent Skills・Shader Atlasを置き換えるものではない。追加価値は、最新APIと旧APIの混在を避け、AIに用途別・版別の知識を渡すこと。r188を既存r160等にそのまま適用しない。postprocessing 6.39.6のpeerはthree >=0.168.0 <0.188.0、model-viewer 4.4.0は^0.183.0であり、全て最新版の同時導入は不可。資料は必要Skillだけレビューし、外部コマンドの自動実行を許可しない。MITの著作権・許諾表示を維持、例の外部素材は個別確認。AI利用料・GPU費用は別。

最小検証案（未実施）：同一の自作小型GLBを現行手順と、固定版のloaders/asset-pipeline参照手順で読み込む。エラー、PBR/形状・アニメーション一致、転送サイズ、修正回数、時間、実測可能なトークンを比較。別途承認後、PCとiPhone Safariで検証し、必要章だけHarnessへ導入判断する。未インストール、未実行、未課金。保存＝採用承認ではない。
