# Atmosphere — 時刻・天気をパラメータ化するWebGL空描画

評価日：2027-01-02 JST
Source: Shader Atlas定期探索（Mr.Dots、Grok評価なし）
一次：A+（空・雲・天候の再利用性と性能検証資料）
二次：A+ / CANDIDATE（既存の空背景を軽量な単独部品として比較する価値あり）
Evidence: CONFIRMED（固定ソース、MIT、依存定義、品質設定）／SINGLE REPORT（作者ベンチマーク）／UNVERIFIED（BOSSの端末・作品組込み・性能）。
Dedup: UNCONFIRMED。development a2528a7e473e（899パス、非切断）・技術判断台帳4c46d6c5adbb・既存Atlas棚卸し、Three Geospatial、Water Shader Lab、webgl-noise本文・Inbox 225件の名称/URL・黒板193件の名称と本文に同一名称/URLなし。全Proposal本文、全ブランチ、未保存草稿未網羅。既存Three Geospatialとは別作者・別実装。

## 効果・根幹
空・雲・天候・光／2D背景と3D skybox候補（共通タグ、画面空間フラグメント、方向ベース）／GLSL ES 1.00・WebGL1・TypeScript。公式 https://github.com/takustaqu/atmosphere 、[固定版9e4a3d9546a0](https://github.com/takustaqu/atmosphere/tree/9e4a3d9546a09d3917f11ad3ba4d29dddb82fa69)（2026-12-27）。[公式デモ](https://takustaqu.github.io/atmosphere/)は作者の展示であり本調査の実行結果ではない。
[package.json](https://github.com/takustaqu/atmosphere/blob/9e4a3d9546a09d3917f11ad3ba4d29dddb82fa69/package.json)（d87d2709f182）に0.15.2、Node>=18、React任意のpeer（通常の描画コアに実行時依存指定なし）を確認。npm配布実物は未確認。時間、緯度経度、雲量、降水、風等の設定による描画であり実測天気・物理的気象予報ではない。
[src/renderer.ts](https://github.com/takustaqu/atmosphere/blob/9e4a3d9546a09d3917f11ad3ba4d29dddb82fa69/src/renderer.ts)（3578c7a230df）でWebGL1コンテキスト、コンパイル分岐、バッファ、雲の縮小描画、任意キャッシュ、コンテキスト喪失/復帰処理、GPU計測拡張を確認。単一フラグメントの原理を中心としつつ実装は条件により複数パス・テクスチャ/FBOを使うため「必ず1パス」と解釈しない。[sky.ts](https://github.com/takustaqu/atmosphere/blob/9e4a3d9546a09d3917f11ad3ba4d29dddb82fa69/src/shaders/sky.ts)（bafc5072a00f）、[clouds.ts](https://github.com/takustaqu/atmosphere/blob/9e4a3d9546a09d3917f11ad3ba4d29dddb82fa69/src/shaders/clouds.ts)（10a032307f36）に空・月・雲の色・太陽方向の光と影の計算。[quality.ts](https://github.com/takustaqu/atmosphere/blob/9e4a3d9546a09d3917f11ad3ba4d29dddb82fa69/src/quality.ts)は雲解像度 high 1.0、balanced 0.75、low 0.5＋積乱雲の2D方式。半分の縦横は画素数1/4だが全描画時間は1/4と限らない。[cubemap.ts](https://github.com/takustaqu/atmosphere/blob/9e4a3d9546a09d3917f11ad3ba4d29dddb82fa69/src/cubemap.ts)は6方向の空画像生成用で、毎フレームの用途ではない。既存3D物体との正確な遮蔽、照明・反射の自動統合までは保証しない。

## 価値・既存との差・権利
Skyportや宵の泊地の遠景を、晴れ・夕景・夜・霧など数値で揃えられる候補。既存Three Geospatialは地球規模で立体雲と物体の影を統合する一方、Three.js/後処理依存と移行負荷あり。Atmosphereは独立canvasまたは一時的skybox生成に向く。Vanta、既存sky.ts、静止skyboxで十分なら導入不要。実測天気・観光サイトのデータとして使わない。
[MIT原文](https://github.com/takustaqu/atmosphere/blob/9e4a3d9546a09d3917f11ad3ba4d29dddb82fa69/LICENSE)（5f71584ee7a0）著作権・許諾文維持。コードの再利用は条件付きで可能、デモ素材・依存・個別の引用元は収録前に別確認。APIや有料サービス不要の構成を目指せるが端末GPU/電力負荷は別。
[PERFORMANCE.md](https://github.com/takustaqu/atmosphere/blob/9e4a3d9546a09d3917f11ad3ba4d29dddb82fa69/PERFORMANCE.md)の作者測定はM2 Max/Chrome/ANGLE Metal/1280×720、30シーン×3時点、2ラウンド。同一条件で90枚比較、27シーン完全一致、残り最大2/255画素差との記載。一部悪化もあり一律高速化ではない。配布コアgzip 96,878→97,701 bytesで、容量削減ではなく実行時負荷改善。別試験の8シーン平均GPU4.40→3.47msも作者の測定でありWindows/RTX3050・iPhone16での性能ではない。

## 最小実証案（未実施）
既存作品は変更せず空のみ、同一視点、時刻、画角、解像度、色設定、天候を固定。A=既存skybox/sky.ts、B=Atmosphere low、C=balanced、別途静的cubemap。朝夕・雨・夜を比較し、初回描画までの時間、P50/P95フレーム時間、GPUタイマーがあればGPU時間、解像度、容量、メモリ、カメラ変更時の継ぎ目、ロゴ/UIの可読性をWindows/iPhoneで確認。3D世界への統合は別検証。実行時AI不要の構成、開発トークン未測定。インストール・実行・ネット接続・実装なし。
