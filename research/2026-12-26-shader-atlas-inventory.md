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

# 追記 2026-12-27〜28：候補分類・Paper再照合・README案

## 3. Paper Shaders｜既存候補の再照合（新規数には含めない）
[既存評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-10-15-ui-design-skill-component-comparison-prep.md)の二次Aを維持。現在原コード固定 `6a745ab08e96aadab785e52923bab84d41a5f9fe`、[Vanillaパッケージ](https://github.com/paper-design/shaders/blob/6a745ab08e96aadab785e52923bab84d41a5f9fe/packages/shaders/package.json) v0.0.84、直接依存0。パッケージ内に[LICENSE Apache-2.0](https://github.com/paper-design/shaders/blob/6a745ab08e96aadab785e52923bab84d41a5f9fe/packages/shaders/LICENSE) と[NOTICE](https://github.com/paper-design/shaders/blob/6a745ab08e96aadab785e52923bab84d41a5f9fe/packages/shaders/NOTICE)が含まれる。
- [Paper Texture](https://github.com/paper-design/shaders/blob/6a745ab08e96aadab785e52923bab84d41a5f9fe/packages/shaders/src/shaders/paper-texture.ts)：粒、繊維、折り目、シワ等の静的な紙面模様。2D/UI、画面空間、GLSL ES 3.00 フラグメント。黒板や和紙風の資料背景、作品の質感見本に使える。実際の和紙の素材計測ではない。文章の後ろにかけず余白やタイトル部を優先。
- [Fluted Glass](https://github.com/paper-design/shaders/blob/6a745ab08e96aadab785e52923bab84d41a5f9fe/packages/shaders/src/shaders/fluted-glass.ts)：画像を筋状に屈折・変形させるフィルタ。2D/UI、画面空間、GLSL ES 3.00フラグメント。波・ガラス表現の参考。3Dガラスの実際の光輸送ではない。
- まずPaper Textureだけを静止描画で比較。CSS/静止画像で足りるならGPU連続描画は不要。WebGL2対応、DPR上限・非表示停止・動き軽減設定、モバイルの負荷を確認。公開時はLICENSE/NOTICE保持。個別画像の権利は別。
- Evidence: CONFIRMED（上記2ソースと配布ファイル）、UNVERIFIED（実機の表示品質/負荷）。Dedup: EXISTING。別Proposalを作らず初期棚卸しを更新する候補。

## 4. むーさんの毛：既存実証と予定の切り分け
今日のFabric084実証ではBOSS選択の毛足と色を使用し、首・胸の調整を実施済み（黒板「ムーさん｜冬服B 03・首胸微調整とFabric084実証」）。Fabric084はambientCGの素材で、Poly Haven Polar Fleeceとは別。既に選んだ質感を勝手に置き換えない。
- 将来の毛質感の汎用レシピ候補：[Poly Haven Polar Fleece](https://polyhaven.com/a/polar_fleece)の1K Diffuse/Normal GL/Roughness＋[Three r160 MeshPhysicalMaterial](https://github.com/mrdoob/three.js/blob/r160/src/materials/MeshPhysicalMaterial.js)のsheen。[公式GLTFExporter r160](https://github.com/mrdoob/three.js/blob/r160/examples/jsm/exporters/GLTFExporter.js)はKHR_materials_sheenを扱う。当該機能の元コードは12/26確認済み、実際のGLB読み込み先の対応は未確認。
- 汎用の新規レシピについてだけ A=単色/B=実素材/C=実素材＋sheen、同じ丸い形状・視点・光・UV密度、正面と斜光と輪郭、GLB再読込、容量・FPS比較を将来検討。これはむーさんの今回の比較無しの指示と別の検証案。輪郭がふっくら見えない場合だけ立体毛を別途検討。色を変更するときも確認する。

## 5. 将来のREADME：ライセンス早見表案
| ライセンス | 商用 | 改変 | 再配布 | ソース提供義務の目安 |
|---|---|---|---|---|
| [MIT](https://opensource.org/license/mit) | 可 | 可 | 可・著作権/許諾文維持 | 原則なし |
| [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) | 可 | 可 | 可・LICENSE、該当NOTICE、変更表示 | 原則なし、特許許諾等 |
| [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) | 可 | 可 | 可・著作権上の帰属義務なし | なし、商標・特許・第三者権利は別 |
| [CC BY-4.0](https://creativecommons.org/licenses/by/4.0/) | 可 | 可 | 可・帰属、ライセンスリンク、変更表示 | 原則なし |
| [MPL-2.0](https://www.mozilla.org/en-US/MPL/2.0/FAQ/) | 可 | 可 | 可・条件遵守 | 配布時、対象ファイルのソース |
| [GPL-3.0](https://opensource.org/license/gpl-3.0) | 可 | 可 | 可・同条件等 | 対象作品の配布時、対応ソース |
| [ライセンスなし](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) | 個別許諾 | 個別許諾 | 個別許諾 | 公開＝自由利用ではない |

Commons Clause/独自条件、NC/ND等は保留・個別確認。原作者/原URL/固定版/権利/改変情報を記録。ライセンス原文優先、ソフト・画像・テクスチャ・フォント・依存物は別扱い。Atlas独自部分のライセンスと収録物を混同しない。READMEはまだ案で、専用リポジトリは未作成。

## 照合範囲・次回
research-dedup v2026-12-19.1（blob 2e1f6d664b91）、HARNESS主要4文書とskills README、development 79b306e4（847パス、非切り捨て）、既存初期棚卸し正式ファイル、技術判断台帳、候補関連ファイル名と本文、Harness Inbox 212件（名称・URL等の文字列）、黒板102カードの名称・本文検索。過去322件索引案は前回棚卸しの参照範囲を継承するが本日の候補の全本文再照合ではない。既存Paperのみ一致。全ブランチ・過去会話・すべての実装原コードは未網羅、残る新規2件の重複は未確認。今回は無料Web検索＋GitHub一次コード中心、X新規検索0（無料枠を温存）、課金0。新規インストール・実装・GitHub書込み・Codex利用なし。次は既存Skyport実装の効果単位整理、光と影・水の候補、最近の公式技術投稿の探索を優先する。開発トークンと端末性能は未測定。保存・実証は別途承認。

追加候補（未実証・導入未承認）：
- [2026-12-27-three-custom-shader-material](../incubator/proposals/2026-12-27-three-custom-shader-material.md)
- [2026-12-27-webgl-noise](../incubator/proposals/2026-12-27-webgl-noise.md)
- [2026-12-28-glsl-studies](../incubator/proposals/2026-12-28-glsl-studies.md)
- [2026-12-28-fur-shader-playground](../incubator/proposals/2026-12-28-fur-shader-playground.md)
- [2026-12-28-threejs-grass-water-shaders](../incubator/proposals/2026-12-28-threejs-grass-water-shaders.md)

## 重複照合・保存状態
developmentのツリー848パス、正式初期棚卸し文書（cc22b1e9f82c）、関連16 Markdownの本文、技術判断台帳、Harness Inbox 214件の名称・URL等、黒板116カードと12/26・27 Atlasを照合。3候補の同一名/URLは見つからず。未保存資料や全ブランチ全文など残るためDedup=UNCONFIRMED（新規候補扱い）。初期20候補＋12/27の2件から重複コピーはしない。今回候補3、独立実証0、Weir使用0、課金・インストール・外部コード実行・GitHub書込0。固定コミットに対応する原コード/README/ライセンスを確認したのみ。黒板への評価掲載は採用承認ではない。

次回探索空白：霧・雲・ボリューム光、ガラス、ポスト処理。GLSL Studiesは個別権利の確認後に高優先カテゴリのカタログ化候補とし、1,000作品を一括で取り込まない。素材や予想画像を実証済みと扱わない。
