# Shader Atlas 初期棚卸し v0.1

**新規X検索の前に既存の資産を掘り起こした。** シェーダー直結候補7件、周辺の再利用候補13件、手元実証2系列。特にPaper Shadersは単独Proposalではなく10/15のUI設計10リポジトリ統合評価に入っていた。

## 1. まず移植候補として追う7件
既存二次評価（今回の新規採点ではない）、当時の権利・版、正本。ソース実行・再配布はまだ行わない。

|候補|用途|権利・版（既存記録）|既存判断／検証|正本|公式|
|---|---|---|---|---|---|
|Water Shader Lab|水面／反射・屈折・波・泡|MIT、固定 bf1067c|A／候補・未実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-25-water-shader-lab.md)|[公式](https://github.com/dxu/water-shader-lab)|
|One Square Metre|植生／草の風・しなり・透過光|MIT表示、配信コードを保存|A／関連原理のみ部分実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-22-one-square-metre-vegetation.md)|[公式](https://one-square-metre.lazypers.chatgpt.site/)|
|ProcThreeTree / TreeGen Studio|植生／骨格・風・局所接触|MIT v2.24.0|A+／候補・未実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-26-treegen-studio-procedural-vegetation.md)|[公式](https://github.com/SamG-Coder/ProcThreeTree/tree/v2.24.0)|
|Paper Shaders|2D/UI／表面模様・背景|Apache-2.0（当時README）|A／条件付き・未実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-10-15-ui-design-skill-component-comparison-prep.md)|[公式](https://github.com/paper-design/shaders)|
|WebGL Fluid Simulation|2D/UI／インク・煙の流体|MIT|A／候補・未実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-03-webgl-fluid-simulation.md)|[公式](https://github.com/PavelDoGreat/WebGL-Fluid-Simulation)|
|Vanta.js|背景／波・雲・霧|MIT v0.5.24|A／候補・未実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-03-vanta-js-animated-backgrounds.md)|[公式](https://github.com/tengbao/vanta)|
|Shaders Desktop OSS engine|WebGPU／視覚効果部品|MIT（OSS部分）|A+／候補・未実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-03-shaders-desktop-mcp-design.md)|[公式](https://github.com/shader-effects-inc/shaders)|

- **Water Shader Lab**：11効果を個別比較。宵の泊地の小水盤に最優先。WebGL2・浮動小数点、環境素材111MiB注意。
- **One Square Metre**：元の全機能は未再現。針葉・毛の根幹はモミ実証へ。
- **ProcThreeTree / TreeGen Studio**：枝の骨格、葉先の頂点変形。Three r187系、現作品r180互換未確認。
- **Paper Shaders**：10/15のUI統合評価に埋もれていた。個別効果・現行LICENSE確認を次に行う。
- **WebGL Fluid Simulation**：水面反射とは異なる。解像度と負荷注意。
- **Vanta.js**：Three/p5.js依存・保守・個別シェーダー由来を再確認。
- **Shaders Desktop OSS engine**：Paper Shadersと別。Desktop/Proは別条件、WebGPU非対応時注意。

## 2. すでに自分たちで動かした実証資産（品質の根幹）
**Lightwell（Poly Haven）**：[実証REPORT](https://github.com/KuraMasajapan/AI-Harness/blob/development/experiments/quality-root-prototype/3d/2026-12-26-poly-haven-miniature-room/REPORT.md)。評価と相互リンク済み。原本ZIP SHA-256 9fb5b9bef0671fde05b5a49d7d31cc202313645ff4dff88ff4157aec1df36c9e を再計算一致。実コード src/room.js:24-45でMeshStandardMaterial + onBeforeCompileのGLSL（脚や壁からの距離で間接光・接触影の減衰）、PCF影、HDRI PMREM、ACES Filmic。src/room.js:139-141は比較キャッシュ表示用ShaderMaterial。同視点の材質A/B/C検証済み。固定位置用減衰で、物理光輸送・動く家具への一般化・実GPU/iPhone未検証。ディスプレイスメントなし。**最初の候補は接触影・材質・照明の再利用モジュール。**

**モミの木・枝先**：[実証REPORT](https://github.com/KuraMasajapan/AI-Harness/blob/development/experiments/quality-root-prototype/3d/2026-12-22-fir-needle-rendering/REPORT.md)、[元技術評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-22-one-square-metre-vegetation.md)。v10で12万針葉の描画と四方向比較を実証。v11投影座標の揺れはBOSS実機評価で不合格。v12枝先のローカル原本SPRIG-STUDY.mdとsrc/sprig.ts、sprig-input.tsを確認。216針葉×8分割、葉の軸と力による円弧・接線、反射/透過を再計算、根元誤差0、900ms復元、51テストとの報告。枝先の個別反応のみ部分合格、木部固定・枝の連動・木全体とiPhone実機は未確認。v12はローカル証拠、GitHubの既存REPORTはv11判定訂正まで。Skyport比較版にはsky.ts（空・薄雲・雲海）、stars.ts（星）、optics.ts（縮小・合成）、shade.ts（影調整）、patterns.ts・atelier.ts・town.ts・residents.ts（材質）、vegetation.tsなどのShaderMaterial/onBeforeCompileが存在。今回は所在のみ確認し、個別効果とライセンス・性能・単体再利用は未確認。次回ここから再利用候補を選別。

## 3. シェーダーを補完する13件（本体コードと混同しない）
|候補|内容・権利|既存判断／検証|正本|公式|
|---|---|---|---|---|
|Poly Haven|CC0／PBR・HDRI実素材|A+／箱庭実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-26-poly-haven-pbr-assets.md)|[公式](https://polyhaven.com/)|
|PBR Surface Library|MIT/NOTICE、CC0 HDRI／v2.0.1|A／橋床ビルド確認、実WebGL差未確認|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-22-pbr-surface-library.md)|[公式](https://github.com/corysimmons/pbr)|
|Matsynth|MPL-2.0／材質生成|A+／未実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-26-matsynth-procedural-materials.md)|[公式](https://github.com/xirtus/Matsynth)|
|Vercel vgpu|MIT v0.7.1／WGSL・Three TSL検証|A+／未実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-26-vgpu-agent-render-verification.md)|[公式](https://github.com/vercel-labs/vgpu)|
|NVIDIA SimReady|CC BY 4.0（個別）／USD素材|A+／2点GLB描画、物理未達|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-26-nvidia-simready-assets.md)|[公式](https://huggingface.co/datasets/nvidia/simready-assets)|
|Free Game 3D Assets|CC0表示／AI生成PBR・MatCap・Skybox|A+／API確認のみ|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-25-free-game-3d-assets.md)|[公式](https://3d.freegameui.net/)|
|tsParticles|MIT v4.6.0／粒子|A+／未実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-03-tsparticles-background-effects.md)|[公式](https://github.com/tsparticles/tsparticles)|
|TsubuNova|MIT v4.4.0（個別素材別）／3D VFX|A++／未実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-19-tsubunova.md)|[公式](https://github.com/HarukiExplorer/tsubunova)|
|pixelfx|MIT（フォント別）／2D素材・描画|A+／未実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-11-18-pixelfx-hangfire-pixel-vfx.md)|[公式](https://github.com/patch-gg/pixelfx)|
|Glisse|MIT v1.0.2／Liquid Glass UI|A+／未実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-02-glisse-liquid-glass-react-skill.md)|[公式](https://github.com/0kzh/glisse)|
|Papercraft|MIT v0.8.1／紙の材質・折り構造・影|A／未実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-22-papercraft.md)|[公式](https://github.com/xikhar/papercraft)|
|yomotsu/vegetation|MIT（当時）／木・草の生成器|関連候補／未実証|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-22-one-square-metre-vegetation.md)|[公式](https://github.com/yomotsu/vegetation)|
|Granim.js|MIT v2.0.0／グラデーション|B／HOLD、CSS代替|[評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/research/TECHNOLOGY_DECISIONS.md)|[公式](https://github.com/sarcadass/granim.js)|

## 4. 参考・除外の線引き
- Canvas UI、React Bits、Animate UI：MIT＋Commons Clause。プレーンMIT扱い不可。Hyperiux EffectsはCLI/MCPのMITとは別の権利。[10/15統合評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-10-15-ui-design-skill-component-comparison-prep.md)、[UI演出6候補](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-21-frontend-ui-motion-toolkit.md)。個別効果の許諾を確認するまでコード収録保留。
- [Topography](https://github.com/KuraMasajapan/AI-Harness/blob/development/research/TECHNOLOGY_DECISIONS.md)・[Tinyplanet](https://github.com/KuraMasajapan/AI-Harness/blob/development/research/TECHNOLOGY_DECISIONS.md)：地形・大気・雲の参考。原ソース/許諾の未確認、Tinyplanetライセンスなし。コード移植・再配布保留。地形生成の代替THREE.Terrain/heightmap-level-generatorはMITとの既存記録。
- [Astra 3D Studio](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-21-astra-3d-studio.md)：同じカメラ・時刻で比較する手順（コード再利用許諾未確認）。[nano-code2video](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-24-nvidia-nano-code2video.md)：再利用・少ない読み込みで同品質を保つ設計の参考（Apache-2.0、独立測定未実施）。[animaJS](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-19-animajs.md)：動物歩行のライブラリ、MIT（モデル帰属表示別）。Bob/Blender/Splineは造形基盤。これらは本体効果数に含めない。

## 5. 専用リポジトリ案（まだ作成しない）
`catalog.json` に固定ID、用途、GLSL/WGSL/TSL・依存版、作者/原URL/固定コミット/ライセンス、AI-Harness評価リンク、検証状態、テスト環境、失敗例、実測/未計測トークン、デモ所在を保存。1技術1エントリ、評価・実証を相互リンクし候補一覧と実証済みを分離。後に `effects/<category>/<slug>/` に公開許諾・採用承認済みの最小コード、README、NOTICE、デモ、比較証拠を置く。大容量素材は複製せず出典リンク。優先順位：①既存Lightwellの接触影（固定位置限定を改善）②Water Shader Labの一効果（小水盤の反射・屈折）③植生枝先の根元固定・曲げ（毛に応用するなら静止時の輪郭も比較）。UI背景はPaper Shadersの個別効果を候補化。

## 照合範囲と次回
歴史的索引案322件（44ブランチ調査からの案）のタイトルを全件スキャン。関連する31独立パスと今回の追加6ファイル、合計37パスの保存本文を取得・照合。development 7e81210e50af1fad254bfab423c3d7a7dea0de8b 固定、旧mainの研究資料1件を含む。判断台帳・提案・実証報告、ローカル実装、原本ハッシュ確認。Harness Inbox210件の名称/URLをシェーダー・関連語で検索して一致なし（要約全文の意味検索・全ブランチ全文・全プロジェクトコード未網羅、既出を否定しない）。仮番号は未承認の索引案のため新IDとして採用しない。上流の現行ライセンス・固定版は移植前に再照合。今回新規X検索0、クレジット消費0、GitHub書込み0、インストール/新規実装/課金なし。次は残る研究本文と他プロジェクトの保存済み描画技術を掘り起こし、優先カテゴリを絞ってX/GitHubの新規探索へ。