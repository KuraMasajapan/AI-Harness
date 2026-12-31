# Screen-space reflections water plane — 水面反射の比較・検証用Shader Atlas候補

評価日：2026-12-31 JST
Source：Shader Atlas自主発掘（公式GitHub、Grok評価なし）
一次：A++（ChatGPT、低負荷の水面と再現可能な計測）
二次：A+ / CANDIDATE（反射方式選定・評価ハーネスに価値、既存作品への導入は未承認）
Evidence：CONFIRMED（固定版コード、依存、MIT、計測ログの存在）／SINGLE REPORT（作者のGPU計測）／UNVERIFIED（独立実測、端末性能、既存環境互換）
適用基準：research-dedup 2026-12-19.1（blob 2e1f6d664b91）。development b980e44def64916090a476a0ef3ebe45517fade7 の非切断885パス、BBB/privateを除いたMarkdown462/462本文（失敗0）、Harness Inbox220件（名称・URL・要約・Harness Notes）、黒板171件の名称・URL・別名を照合し一致なし。未保存草稿、他ブランチ、非Markdown全文は未網羅。Dedup UNCONFIRMED（確認範囲内の新規候補）。

## 原コードと分類
水・反射・光／3D／画面空間ポスト処理（SSR）、ワールド空間の平面反射／GLSL ES 3.00、WebGL2、Three.js 0.185.1。
公式：https://github.com/m2-md/screen-space-reflections-water-plane
固定版：6c36a6385d34511052692452fd201f26a204fc16（2026-09）
LICENSE：https://github.com/m2-md/screen-space-reflections-water-plane/blob/6c36a6385d34511052692452fd201f26a204fc16/LICENSE （MIT、6658874627ea。著作権・許諾文保持）
依存：https://github.com/m2-md/screen-space-reflections-water-plane/blob/6c36a6385d34511052692452fd201f26a204fc16/package.json （09df5c7e4e07、three 0.185.1、開発用Vite/Vitest/TypeScript）
SSR：https://github.com/m2-md/screen-space-reflections-water-plane/blob/6c36a6385d34511052692452fd201f26a204fc16/src/shaders/ssr.frag.glsl （6b6c9408ce47）
平面反射：https://github.com/m2-md/screen-space-reflections-water-plane/blob/6c36a6385d34511052692452fd201f26a204fc16/src/shaders/planarWater.frag.glsl （4cfab03b3faf）
計測：https://github.com/m2-md/screen-space-reflections-water-plane/blob/6c36a6385d34511052692452fd201f26a204fc16/src/measure.ts （d41c1e6bb96c）
ログ：https://github.com/m2-md/screen-space-reflections-water-plane/blob/6c36a6385d34511052692452fd201f26a204fc16/measurements-2026-08-13.jsonl （17b9788fc25c）
README：https://github.com/m2-md/screen-space-reflections-water-plane/blob/6c36a6385d34511052692452fd201f26a204fc16/README.md （733cc62f84f7）

## 確認した仕組みと計測
現行コードは反射なし、深度・法線・色のG-bufferからの画面空間レイマーチ、鏡映した別カメラによる平面反射の3方式を比較。SSRは透視補正、厚み検査、二分探索で交点を絞り、画面外・不交差・厚み不適合等を分類。平面反射は別視点の描画結果を波法線とFresnelで混合。GLSL本体はCPU側の同型計算・テストと対応している。透明物の屈折・透過や物理的な多重反射を再現するものではない。
作者ログMEASURE.1/2/3/5のApple M2 Pro、960×540、30ウォームアップ＋180フレーム、6物体、同一GPU・WebGL2 timer extensionでは、各実行GPU中央値が反射なし0.3409–0.3866ms、SSR1.2697–1.3170ms、平面反射0.4308–0.5088ms。3方式のフレーム時間中央値はいずれも8.3ms。MEASURE.1の16/32/64/128ステップで交点割合26.642/27.698/28.221/28.466%、画面外6割以上（32ステップ62.586%）。128ステップ＋精密化を参照とする相対RMSであり真値との誤差ではない。描画対象・可視性・GPUに依存し、平面反射優位の一般化は不可。資料は102テストを報告するが独立実行なし。ログのメモリ加算値も計算値で実GPUメモリ実測ではない。
作者は描画コール数比較を明確にするためInstancedMeshとカリングを無効化。既存の箱庭なら、実際のカリング、インスタンス化、物体数、角度や反射面の数で別の結果になり得る。

## 既存の代替と用途
既存Water Shader Lab（2026-12-25、評価A）にある水面表現を置き換える意図ではなく、それを選ぶ判断の検証方法を補強する。宵の泊地の小水盤・濡れた床ならまず標準Three Reflectorの平面反射、粗い金属や複雑な面には環境マップまたはSSRを検討。既存のThree.js/SSRPass、Drei（2026-12-29）、WebGPU TSLのSSRも代替。高解像度や複雑なシーンでは別カメラ描画負荷・バッファ容量が増え、SSRは画面外を反射できず不完全。既存r160等との互換は未検証。今後GLBの材質にこの画面空間の効果が直接保存されるという意味ではない。
最小検証案（未実施・別承認）：同一の仮ミニ水盤と3小物・移動する物体、カメラと光・色管理固定でA=環境反射、B=標準Reflector、C=SSR。画面外に物体を移す、正面・斜角、6/24/96物体、同解像度、同条件で画質・時間・交点割合・画面端、GPU timer可否・p50/p95・メモリ推計を記録する。外部作者実験の再現ではなく現環境の独立測定を行う。PC RTX3050/iPhone16未測定。今回インストール・描画・実装・保存なし。
