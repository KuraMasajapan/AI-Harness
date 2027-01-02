# Three.js 高品質シーンを少ない開発トークンで作るワークフロー

評価日：2027-01-02 JST
Source：Human-submitted（黒板、KanaWorks_AIと表示された比較スクリーンショットおよび投稿本文の提供。原投稿URL未提供・元動画/実コード/AI使用量未取得）。
基準：research-dedup 2026-12-19.1（2e1f6d664b91）、HARNESS・RULES・WORKFLOW・ACCESS・skills README確認。
一次：A++（ChatGPT、品質向上と反復節約は本環境の直接課題）。二次：A+（一括導入でなく効果単位・固定条件比較・数値調整の再利用価値が大きい）。Evidence：PARTIAL（総合）。内訳：CONFIRMED（添付静止画の見え方、公式OSS用途・依存、既存記録）、UNVERIFIED（原作者の実装・速度・AI消費・本環境での品質/節約実測）。Decision：CANDIDATE。Implementation：NOT_IMPLEMENTED。Dedup：UNCONFIRMED（development 1f80072f633e、896パス非切断、関係28 Markdown本文/台帳とHarness Inbox223件のタイトル・URL・要約・備考等を確認。既存と明確に重なるOSSは参照のみ。全ブランチ・未保存草稿・全本文は未網羅）。

## English Summary / 索引用
A token-efficient Three.js workflow prioritizes effect-by-effect iteration, deterministic A/B renders, reusable shader and material settings, and automated regression checks. Procedural geometry, instancing and shaders can generate thousands of objects without proportional LLM output; browser CPU/GPU load is a separate constraint. Reuse existing libraries and introduce dependencies only for verified needs. Track actual model usage and rendering metrics independently; token savings and visual reproduction have not yet been measured.

## 何が青い床を海に見せるか
提供された0:09の左右比較の左は一様な水色と簡素な板・丘。右は青空と自然な立体雲、森林遠景、水面の光と青緑の変化、自然な反射/細波の見え方、木の板の木目・幅・色差、手すりロープ・ひまわり、自然な照明と奥行きが重なっている。投稿の画面外の木葉3,060枚、海面9,000個の光点、焦点移動、板の継ぎ目をまたぐ濡れ跡、花個体差は作者記述であり画像から個数・実装・効果寄与は確認不可。構図の固定は作者記述。品質の根は多くの効果の協調、特に水の反射・法線・深さに応じた色、光の方向、PBR材質、個体差、合理的な被写界深度。DOFやBloomが平坦な形状・材質を自動修正するわけではない。

## 15 OSS の役割と優先順位（研究優先度／実益、既存評価は当時の保存先を優先）
各公式リポジトリのメタデータとREADME確認。主ライセンスはMIT（postprocessing Zlib、Rapier/Playwright Apache-2.0）。各版のLICENSE、同梱資産・依存の権利・表示は実装前再確認。

|OSS・一次資料|役割・現環境の判断|
|---|---|
|[Three.js](https://github.com/mrdoob/three.js)|既存基盤、MIT。カメラ、光、材質、シャドウ、インスタンシングをまず活用。Shader Atlas/JARVIS実証/2026-12-31-web-stack-15-repos-workflow参照。|
|[pmndrs/postprocessing](https://github.com/pmndrs/postprocessing)|既存A+／A+、Zlib。DOF/Bloom等は材質・照明が整ってから。標準addonsが足りるなら追加不要。12/29保存版6.39.6（three <0.188.0）から今回main 6.39.7、peer >=0.168.0 <0.189.0への差を確認：[package.json](https://github.com/pmndrs/postprocessing/blob/main/package.json) blob a888079905d5。r188が範囲上含まれたが公開npm・動作未確認。|
|[webgl-noise](https://github.com/ashima/webgl-noise)|既存A+／A+、MIT。自然な波、風、雲、汚れの関数。ashima READMEはstegu版を推奨する同系譜、12/27既存評価参照。法線や色の式と組み合わせ、重いオクターブを避ける。|
|[three.quarks](https://github.com/Alchemist0823/three.quarks)|A+／A、MIT。水しぶき・蛍等の多数VFXと再利用エミッタ。開発版0.18.0、Three >=0.182.0（[package](https://github.com/Alchemist0823/three.quarks/blob/master/packages/three.quarks/package.json) faa4ccbc53a6）。単純な海面光点はPoints/InstancedMeshで足りる、粒子複雑化時だけ候補。|
|[lil-gui](https://github.com/georgealways/lil-gui)|A+／A+、MIT、0.21.0。既存Fur Shader/Grass Water等に依存言及あり。値の試行を人間がスライダーで行い再利用JSONを出す。開発専用・本番UIに追加不要。|
|[React Three Fiber](https://github.com/pmndrs/react-three-fiber)|既存12/29評価、MIT。React案件の再利用コンポーネント。既存Vanilla Threeを移行する必要はない。|
|[Drei](https://github.com/pmndrs/drei)|既存12/29評価、MIT。R3F部品。React採用時に必要分のみ、外部HDRI/decoder依存も確認。|
|[camera-controls](https://github.com/yomotsu/camera-controls)|A／A、MIT。OrbitControlsより高度な遷移・fit・注視点変更。動かない景観や単純補間は追加不要。開発package peer three >=0.126.1、公開版固定要。|
|[tween.js](https://github.com/tweenjs/tween.js)|A／B、MIT（[LICENSE](https://github.com/tweenjs/tween.js/blob/main/LICENSE) 0de4f0b66761、Robert Pennerの表示保持）、開発package25.0.0依存なし。連続補間、既存GSAPや数行のlerp/Easingで足りる場合は導入しない。|
|[Rapier](https://github.com/dimforge/rapier)|A／A、Apache-2.0。動的衝突・反発・重力の実用価値はあるが鑑賞用海には不要。[JS公式bindings](https://github.com/dimforge/rapier/blob/master/bindings/typescript/README.md) 69d74d9c461a：WASM通常/compat（base64で転送増）/SIMD/決定論版を区別。物理と見た目を分離。|
|[three-mesh-bvh](https://github.com/gkjohnson/three-mesh-bvh)|A+／A、MIT。複雑meshへのraycast等空間問い合わせを改善。0.10.1、peer three >=0.159.0。構築・メモリ増、動くmeshの更新負担確認。小さい景観・クリック対象少数なら標準Raycaster。|
|[howler.js](https://github.com/goldfire/howler.js)|A／A、MIT、2.2.4。環境音・距離音響の再利用。小規模はHTMLAudio/Web Audio。音素材は個別許諾、ミュート/自動再生制限・ユーザー操作・静音設定。|
|[glTF Transform](https://github.com/donmccurdy/glTF-Transform)|A+／A+、MIT。既存Three.js Skills参照済み、CLI 4.5.1。GLB最適化はoffline工程、inspect→選択圧縮→再読込。法線/材質/rig・anim・色を保持。Draco/meshopt/KTX2 decoder・品質劣化、CLIのsharp等追加依存確認。|
|[stats.js](https://github.com/mrdoob/stats.js)|A／A、MIT、0.17.0。FPS/MS/任意パネルを即確認（Chromeのmemory計測条件に注意）。既存requestAnimationFrame計測やrenderer.infoでも可。開発のみ。CPU/GPU時間や全体メモリと同一視しない。|
|[Playwright](https://github.com/microsoft/playwright)|既存（12/31 web-stack 15選/12/25 software factory等）、Apache-2.0。固定カメラ/時刻で再現可能な画像と操作テストを自動取得。iPhone実機計測とは別。mainの1.67.0-nextを安定配布版と混同しない。|

※上記の未独立評価のOSSは用途限定の候補/暫定所見。不存在は断言しない。個別採用の段階で既存照合・固定版・必要コード・依存・権利・安全性を再検証する。静的景観の最低限は既存Three＋効果1つ＋Playwright＋調整パネル（既存UIでも可）。15個同時導入は保守、bundle、互換性、AI修正負担が増える。既存r160等を全て最新版へ変えない。ゲームでは物理／空間問い合わせ／音響を実際の要求が出た時に追加。

## トークンとレンダリング負荷は別の軸
開発AIは指示、必要ファイル、ツール結果、生成コード、再修正の各工程でモデル使用量が変わる。3,060枚の葉や9,000点をforループ・seed付き乱数・GPUインスタンシング/Points/Shaderで生成するなら行数は少数で済み、AIトークンは個数と比例しない。各座標・UV・色をLLMに列挙させたり巨大なSVG/JSON、全ログ、画像を毎回読み込ませると入力/出力/推論や反復が増える。一方ランタイムのGPU・CPU・メモリは頂点、画素、光源/影、材質、粒子の重なり、解像度、draw callsに依存し、少コードでも重くなりうる。Instancingは呼出を減らしても頂点や透明描画負荷が消えない。AI APIを呼ばない一般的な3Dページは閲覧中の描画自体がAIトークンを消費しない。ライブラリは有償AI APIを要求しないが通信・容量・実機負荷・開発AI枠は別。AIトークン節約率は未計測で断定不可。

## 低トークン制作の順序
1. 同一seed、カメラ座標/注視点/FOV、船の位置・時間、照明、露出、解像度、ブラウザ/GPU固定。元画像とコミットを保護。画面外含む現状診断を一度にまとめる。最優先の水面だけを独立。
2. 既存記録（12/25 Water Shader Lab、12/28 Three.js Grass & Water Shaders、12/31 SSR water plane、12/27 webgl-noise、12/29 Three.js Skills）から必要な関数と対応版だけを引く。巨大な資料全体や15OSSを毎回コンテキストへ投入しない。まず標準Threeの法線/粗さ/環境マップと深浅色・細波、それで不足すれば平面反射/SSRを比較。SSRは画面外情報がない。水深の色は近似であり実物理測定ではない。
3. 効果A/B/Cを1件ずつ：①水面 ②一方向の光と木陰（画面外の葉は影専用の簡素なmesh/seed分布も比較）③木材の粗さ・板個体差/濡れの連続 ④風/花の個体差・雲/遠景 ⑤必要な場面のみDOF。各効果は独立toggle、調整可能な色・波高/粗さ/速度/影強度・粒子上限にし、調整JSONを保存。影と反射の追加レンダー、粒子透明overdraw、DOFバッファの負荷を別に測る。ランタイムの品質プリセットはPC/スマホで分ける。
4. 各変更で関連ファイルだけ許可（例: water.js、水面shader、設定JSON、必要なテスト）、他要素や全体を再生成しない。コード差分と採用値を短いチェックポイントに残す。自動スクリーンショット/比較・必要なエラー短縮・CLIテストを1回作って再利用。GUIの数値調整で済むならAIへ再生成依頼しない。
5. 合否の例は事前に決める：同じカメラ位置/解像度で、水面に光源方向と整合した明暗、岸から沖の自然な色変化、繰り返し模様の低減、板の間で濡れ跡が途切れない。効果ON/OFFを視認可能、他要素・操作の回帰なし。固定カメラA/Bを第三者とBOSSが同条件で比較。30fpsなら平均33.3ms目安、60fpsなら16.7ms目安。p95フレーム時間/描画呼出/triangles、解像度/DPR、読み込み時転送bytes、初期表示時間、10秒一定シーンを3回測定。品質目標は予算に応じ決め、従来性能を落とす場合は別プリセット。GPU時間取得不可なら不明、実機未検証を明記。
6. AIコストは同じ品質基準で独立A=通常一括指示、B=水面1効果固定差分＋GUI＋CLI再現。同じモデル/推論条件、元データと合格基準、初期失敗処理を固定。各呼出の使用量が取得できれば入力・出力・キャッシュ・推論の計測定義を確認して二重計上せず合計、呼出回数、採用までの修正回数、時間、差分行数を記録。使用枠%はトークン数と区別。取れない値は不明とし、推定するなら根拠を別記。予想画像を合格証拠にしない。まず水面で実証した後、他の効果へ展開。

## AIへ渡す短い指示テンプレート
「現状の基準画像・seed・カメラ・船の位置と動き・照明/露出・解像度を保護。今回の変更は水面の反射/色/法線だけ。まず既存Threeと保存済みWater Shader Lab/SSR water planeの必要箇所を比較し、最少の依存と変更対象ファイルを宣言する。数値を設定化し、効果をOFFにできるように。固定視点の実レンダーを修正前後に出し、岸と沖の色変化、反射方向、模様反復、fps/p95/描画呼出/転送量を測る。他効果の差分は禁止。定義済み合格条件を満たさない場合は次の原因を１つ提案して停止。各値・実行回数・実測できたAI使用量を短く記録。実測不可は不明。追加依存、全体の再生成、モデル切替、課金は別承認。」

今は読取り・評価・設計のみ。追加費用0、インストール0、Work/Codex0、GitHub書込み0。投稿の画像/素材・コードの転載はしない。保存の承認と実装の承認は分離。採用された最小実証は quality-root-prototype の `experiments/quality-root-prototype/3d/` に同条件画像・測定・トークン内訳・再現手順と採否を別途保存する。
