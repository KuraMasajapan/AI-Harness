# eevee-threejs — カスタムGLSLの環境光と表示色

評価日：2026-12-30 JST  
Source: Shader Atlas 自主発掘（GitHub公式）  
一次：A+（ChatGPT、BlenderとWebの見え方の差に直接関連）  
二次：A / CANDIDATE（カスタムシェーダー限定）  
Evidence: CONFIRMED（コード・依存・権利。画質一致と性能は未実証）  
適用基準：research-dedup 2026-12-19.1（blob 2e1f6d664b91）。重複照合：development 202110ced572aebe5097b2153238f38aceae83a7 の全872パス、incubator/research/skills/experiments/projectsのMarkdown463件（取得失敗0）、Harness Inbox218件、黒板154件の名称・URL・旧名を照合し一致なし。未保存の別会話・索引案全文は今回再走査していないため全履歴網羅ではない。Dedup: NEW（確認範囲内）。

公式：https://github.com/tatimblin/eevee-threejs  
固定コミット：9435f817af8af6aa587590b730a2273573c1b9a2  
分類：光・色調／3D・共通（色変換の原理）／物体・ワールド空間、フラグメント／GLSL、Three.js WebGL。  
原コード：https://github.com/tatimblin/eevee-threejs/blob/9435f817af8af6aa587590b730a2273573c1b9a2/src/eevee.js （blob cfa8e42d0c66）  
LICENSE：https://github.com/tatimblin/eevee-threejs/blob/9435f817af8af6aa587590b730a2273573c1b9a2/LICENSE （MIT、blob b0ddd81fbc39、著作権・許諾表示保持）。デモimportmapはThree.js r160、GUIのみlil-gui 0.19.2（別途権利・依存確認）。

## 確認した仕組み
世界座標法線に対する太陽のLambert拡散項と、空の勾配を近似した環境光を合成し、露出、Standard/Filmic/AgX風表示変換、出力色変換を適用する。純粋なカスタムShaderMaterial向けの小規模GLSLチャンクとuniform管理であり、Blender Eevee本体の移植ではない。FilmicはUncharted 2風、AgXはReinhard系の簡易近似と原コードが明記し、Blenderの完全なOCIOやPBR・間接光・影・反射の再現ではない。デモには標準のWebGLRenderer、NoToneMapping、sRGB出力の設定が存在する。適用時は二重トーンマッピング・二重sRGB変換を避ける。法線の非一様スケールやリグ変形への対応もデモから保証できない。

## 比較・実益
Three.js r160標準にもAgXToneMappingとCineon等が存在（https://github.com/mrdoob/three.js/blob/r160/src/renderers/shaders/ShaderChunk/tonemapping_pars_fragment.glsl.js 、blob 89e1b3c6d9c6）。既存GLB/PBRモデルの標準材質ならまず標準の露出・照明・正しい色空間・トーンマッピングを揃える。独自の雲/背景/水のGLSLに限りこのライブラリの環境光・表示変換を分離利用する価値がある。Beverage Stationの色差原因を断定しない。MUSANの毛色を変える前にも色マップと表示変換を切り分ける。宵の泊地で空色と環境光の統一候補。スター0・小規模（2026-12-30取得）で保守・再現証拠は薄い。判断はA+からAへ下げる。

## 最小検証案（未実施・別承認）
同一の無地球・クリーム色スウォッチ・赤いスウォッチ、同一照明・カメラ・露出で、A: Blender Eevee標準、B: Three r160標準材質/標準AgX、C: カスタムGLSL＋eevee-threejsを比較。色差・暗部・白飛び・色空間・描画時間を記録。GPU/ブラウザの計測とiPhone16実機は別条件として明記。Bと同等以下なら導入しない。既存の材質・服・毛並み形状を変更しない。実測・インストール・GitHub保存・採用なし。
