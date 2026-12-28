# Three.js Grass & Water Shaders｜A+ → A

評価日：2026-12-28 JST
Source: Shader Atlas 定期調査
評価基準：research-dedup v2026-12-19.1（2e1f6d664b91）、quality-root-prototype。
Evidence: CONFIRMED（原コード・README・LICENSEの存在と記述範囲）、UNVERIFIED（性能・品質・実演再現）。Dedup: UNCONFIRMED（development 848パス、関連16 Markdown、台帳、Harness Inbox 214件、黒板116件確認。同名・URLなし。全本文・未保存草稿未網羅）。Decision: CANDIDATE。Implementation: NOT_IMPLEMENTED。

分類：植生・水／3D／ワールド空間、頂点＋フラグメント、GLSL1/3。

[公式](https://github.com/boona13/threejs-grass-water-shaders)／[固定版](https://github.com/boona13/threejs-grass-water-shaders/tree/97fb7ea3135362dbb1ba80cdfa8fb27ec8d0b159)（2026-05-09）。package 0.1.0、three ^0.170.0、lil-gui ^0.20.0。草GLSL3、水GLSL1。
[草の原コード](https://github.com/boona13/threejs-grass-water-shaders/blob/97fb7ea3135362dbb1ba80cdfa8fb27ec8d0b159/src/grass/grassShader.glsl.ts)（c06ac0f81cb8）：起点地形高さ・勾配から草の配置/消失、2種類の風変化、押し倒し円、距離で揺れを軽減。
[水の原コード](https://github.com/boona13/threejs-grass-water-shaders/blob/97fb7ea3135362dbb1ba80cdfa8fb27ec8d0b159/src/water/waterShader.glsl.ts)（b9a67d471a2d）：4段階のノイズで法線を動かし、マスクで水岸を制御、波紋最大32個・泡発生源48個。空の近似反射であり、本物の鏡面に周囲の3D物体が直接映る描画ではない。作者Macの1ms未満という草描画報告は測定条件不十分、Windows/iPhone未測定。
[LICENSE MIT](https://github.com/boona13/threejs-grass-water-shaders/blob/97fb7ea3135362dbb1ba80cdfa8fb27ec8d0b159/LICENSE)（7c145243ce85）。READMEに任意の帰属という説明があるが、再配布時はLICENSEの著作権と許諾文保持が条件。付属テクスチャの来歴は別途確認し、まずはコード内生成ノイズを優先。
Water Shader Labの水面反射・屈折やOne Square Metre、ProcThreeTreeの植生と重複するが、地形と水岸の接続、草の局所押し倒しを2つの独立モジュールとして使う価値がある。宵の泊地の写実的な水面に必ず勝るわけではない。箱庭ミニ池を別デモとして、同一サイズ・照明・カメラ・描画解像度でWater Shader Labと比較（波紋・水際・反射・描画負荷）。草は同一密度で押し倒しと根元固定を確認。実証は未実施。
