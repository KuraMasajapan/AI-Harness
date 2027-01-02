# Cloudscape — 単一HTMLで空・立体雲・地形・森林

評価日：2027-01-02 JST
Source: Shader Atlas定期探索（Mr.Dots、Grokなし）
一次：A+（雲海から森林まで独立した実ソースを確認可能）
二次：A / CANDIDATE（屋外表現の独立教材として有用、既存Three.jsへの全体導入は推奨しない）
Evidence: CONFIRMED（固定版の原コード、MIT、WebGL2要件、描画設定）／UNVERIFIED（画質、起動時間、端末負荷、抽出移植）。
Dedup: UNCONFIRMED。development a2528a7e473e（899パス、非切断）、台帳4c46d6c5adbb・Atlas既存棚卸し、Three Geospatial、Water Shader Lab、webgl-noise本文、Inbox 225件名/URL・黒板193件を照合。同一名称/URLなし。全本文・全ブランチ・未保存草稿未網羅。

## 効果・根幹
雲・霧・大気・光・地形・植生／3Dワールド空間＋画面空間ポスト処理／GLSL ES 3.00, WebGL2、頂点・フラグメント・複数パス。公式 https://github.com/Fishypants/cloudscape 、固定[3bd765e12016](https://github.com/Fishypants/cloudscape/tree/3bd765e12016e016c66c17efe46278ca639da3a3)（2026-11-18、5コミット表示）。公式デモ https://fishypants.github.io/cloudscape/ は作者提示、描画実行は未実施。
[index.html](https://github.com/Fishypants/cloudscape/blob/3bd765e12016e016c66c17efe46278ca639da3a3/index.html)（blob 1b80ef69294c、107,280 bytes）に描画本体・設定UI・GLSLを収録。原コードではWebGL2とEXT_color_buffer_floatを必須とし、3Dノイズテクスチャの生成、雲の密度サンプリング・レイマーチ、大気散乱、土地と森林のカスケード影、インスタンス描画、低解像度の雲/大気レンダー、時間再投影、合成を実装。設定Low=雲解像度0.35、雲48・光4・大気16 steps、Medium=0.5/80/5/24、High=0.5/120/6/32、Ultra=0.75/150/6/40。影の領域・FBOも使用。GPUタイマーによる動的解像度を持つが60fpsは目標であって保証ではない。[README](https://github.com/Fishypants/cloudscape/blob/3bd765e12016e016c66c17efe46278ca639da3a3/README.md)に具体的GPUでのFPS表なし。小容量HTMLとGPU負荷は別の尺度であり、画像参照を含むリポジトリ全体のサイズでもない。

## 用途・代替・権利
宵の泊地の遠景やSkyportの空中移動で、雲を実際に立体として通過し前後の厚み・影を比較する教材。森林や地形生成も原理の参考だが、そのまま他のエンジンへ読み込む独立GLB素材ではない。既存Three Geospatialのモジュール型（Three.js統合）と比較すると、こちらは生WebGL2の密結合した一枚HTMLなので移植工数・保守・時間再投影の残像が課題。遠景だけならAtmosphere/既存skybox/sky.tsを先に選ぶ。低解像度での3D雲が本当に必要な場合のみ抽出試作候補。スマホのタッチ操作・対応拡張・負荷、データ利用の可否は未検証。
[MIT原文](https://github.com/Fishypants/cloudscape/blob/3bd765e12016e016c66c17efe46278ca639da3a3/LICENSE)（ddf09a67b1fe）。READMEはHillaireの大気散乱・Schneiderの雲に基づく手法を記載。著作権/許諾文を残し、参照した原理とコード/素材固有権利を区別。将来のAtlas収録は外部素材・継承コードの出典・許諾を個別確認後。採用・配布承認ではない。

## 最小実証案（未実施）
別の検証用ページで同一解像度・固定視点・時刻・雲量・露出、平面skyboxをA、低品質Cloudscape相当の雲のみB、影/時間再投影C。雲の厚みが分かる固定画角とカメラ高度移動の3地点、動きの残像、1% low/P95フレーム時間、初回ノイズ生成時間、FBO/VRAM・画面解像度・通信量を比較。低品質で目標未達なら背景方式へ戻す。実機iPhone16・Windows RTX3050未測定、既存作品変更なし、インストール・実行・Codex使用・課金なし。開発トークン未計測。
