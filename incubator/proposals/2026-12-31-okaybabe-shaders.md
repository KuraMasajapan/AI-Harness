# OkayBabe Shaders — 低負荷・動きに配慮した背景シェーダーと表示制御

評価日：2026-12-31 JST
Source：Shader Atlas自主発掘（公式GitHub、Grok評価なし）
一次：A+（ChatGPT、モバイル負荷と動きの軽減に直接関連）
二次：A / CANDIDATE（描画制御の方法と個別GLSLを参考にする。全面導入・無修正移植はHOLD）
Evidence：CONFIRMED（原コード、権利、依存）／UNVERIFIED（パッケージサイズ、画質、実機負荷、全シェーダー互換）
適用基準：research-dedup 2026-12-19.1（blob 2e1f6d664b91）。development b980e44def64916090a476a0ef3ebe45517fade7 の非切断885パス、BBB/privateを除いたMarkdown462/462本文（失敗0）、Harness Inbox220件（名称・URL・要約・Harness Notes）、黒板171件の名称・URL・別名を照合し一致なし。未保存草稿、他ブランチ、非Markdown全文は未網羅。Dedup UNCONFIRMED（確認範囲内の新規候補）。

## 公式・分類
UI背景・発光・模様／2D・3D共通（平面背景原理、実3D屈折ではない）／テクスチャ/画面空間、フラグメント／GLSL WebGL、React、任意R3F。
公式：https://github.com/Okay-Babe/okaybabe-shaders
固定版：983ea7726508f40576710a5c4c4ac84ef54be89c、package 1.0.2
LICENSE：https://github.com/Okay-Babe/okaybabe-shaders/blob/983ea7726508f40576710a5c4c4ac84ef54be89c/LICENSE （MIT、c9010801eaa4、著作権・許諾文保存が必要。READMEの帰属不要表記で免除しない）
依存：https://github.com/Okay-Babe/okaybabe-shaders/blob/983ea7726508f40576710a5c4c4ac84ef54be89c/package.json （dc6520f7d325。Node >=24、React/ReactDOM 18.2/19 peer、任意R3F 8/9・Three ^0.150/^0.160/^0.170/^0.184。既存r188系との互換は宣言外。）
描画制御：https://github.com/Okay-Babe/okaybabe-shaders/blob/983ea7726508f40576710a5c4c4ac84ef54be89c/src/lib/ShaderCanvas.tsx （013d44d5604b）
スクロール制御：https://github.com/Okay-Babe/okaybabe-shaders/blob/983ea7726508f40576710a5c4c4ac84ef54be89c/src/lib/useScrollGate.ts （02c84c847399）
動きの低減：https://github.com/Okay-Babe/okaybabe-shaders/blob/983ea7726508f40576710a5c4c4ac84ef54be89c/src/lib/useReducedMotion.ts （2f6421ed2d0f）
Optic：https://github.com/Okay-Babe/okaybabe-shaders/blob/983ea7726508f40576710a5c4c4ac84ef54be89c/src/shaders/optic.frag.glsl （f7c1f69b1d7f）
Halation：https://github.com/Okay-Babe/okaybabe-shaders/blob/983ea7726508f40576710a5c4c4ac84ef54be89c/src/shaders/halation.frag.glsl （7c91eda3d08b）

## 実益と注意点
13種のGLSLとReactラッパーを配布する。Opticは中心角と距離・色別のオフセット・空間ノイズによる光学風画像で、物体背後のテクスチャを屈折させる実3Dガラスではない。Halationは空間FBMと色チャンネルずらしによる発光風の背景で、一般画像のbloomポスト処理ではない。両者はブランド色と図形を内在させているので、同社ロゴや固有のブランド意匠をそのまま採用しない。
通常React版のShaderCanvasはDPR自動設定をmin(0.65×DPR,1.3)とし、非表示・スクロール中・非アクティブタブの描画呼出しを省略する。ただし通常のrequestAnimationFrame自体は継続し、スクロール終了後150msで描画を再開、壁時計で時刻を進める。動きの低減設定では静止一枚を描画して連続ループをやめる（外部時刻モードは例外）。WebGL context喪失時の再作成、CSS fallbackの構造がある。作者が示すバンドル量や電力改善は未実測。R3F側で同じ描画制御をそのまま期待してはいけない。
重要：Opticのsmoothstep(0.65,0.0,...)、Halationのsmoothstep(1.2,0.4,...)は閾値逆順で、GLSL ES仕様上未定義（https://registry.khronos.org/OpenGL/specs/es/3.0/GLSL_ES_Specification_3.00.pdf#page=97）。反転は昇順smoothstepを1から引く方法で等価意図を明示し、異なるGPU間で検証する。手動のガンマ変換があるため、既存Threeの色管理と二重適用しない。コードを無修正採用しない。

## 差分と比較
Paper Shaders、Shaders Desktop、Vanta、既存UIモーションライブラリの模様・背景に重複。独自価値はアニメーションを止める判断・復旧・描画解像度制御の具体的な組合せ。AsuiroPlanetのユニバーサルデザイン本編で装飾動画を増やさず、将来必要な入口/短い表示に限定。通常のCSS静止背景で十分なら優先、減動設定・操作の可読性・コントラストを損ねない。既存MUSANの造形/毛皮と無関係。
最小検証案（別承認・未実施）：単一Opticを同一画面で静止CSS、修正GLSLのDPR別、描画ゲート有無の3条件。可視/非表示、スクロール・タブ復帰、減動設定の切替、context lossの復旧、WindowsとiPhone Safariの結果（色・文字可読性・FPS/p95・draw count・通信・消費電力は取得できる場合のみ）を記録。初めから既存サイトに導入せず、他11原コード・個別素材・依存の権利を確認後に選別。導入・インストール・GLSL実行・GitHub書込みなし。
