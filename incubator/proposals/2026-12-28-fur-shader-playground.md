# Fur Shader Playground｜A+ → A

評価日：2026-12-28 JST
Source: Shader Atlas 定期調査
評価基準：research-dedup v2026-12-19.1（2e1f6d664b91）、quality-root-prototype。
Evidence: CONFIRMED（原コード・README・LICENSEの存在と記述範囲）、UNVERIFIED（性能・品質・実演再現）。Dedup: UNCONFIRMED（development 848パス、関連16 Markdown、台帳、Harness Inbox 214件、黒板116件確認。同名・URLなし。全本文・未保存草稿未網羅）。Decision: CANDIDATE。Implementation: NOT_IMPLEMENTED。

分類：毛／3D／物体空間頂点＋フラグメント、GLSL3。

[公式](https://github.com/MelodicBloom/fur-shader-playground)／[固定版](https://github.com/MelodicBloom/fur-shader-playground/tree/7104284e3dd58490800f05040845f1c4aa293b19)（2026-10-24）。
[原コード shaders.ts](https://github.com/MelodicBloom/fur-shader-playground/blob/7104284e3dd58490800f05040845f1c4aa293b19/src/shaders.ts)（ced58e2d50b7）：同一形状を複数層で法線方向にずらし、断片の一部を消すことで毛の密度・長さ・光沢を作る。頂点側の根元オフセットと接線。 [main.ts](https://github.com/MelodicBloom/fur-shader-playground/blob/7104284e3dd58490800f05040845f1c4aa293b19/src/main.ts)（fd81064aa8a9）ではInstancedMeshによる層描画、根元ごとのバネ計算、低品質モード12層・上限96層を確認。依存three ^0.186.1、lil-gui ^0.21.0、Vite/TypeScript。作者記載のPlaywright 6/6、約15–18fpsはChromiumのSwiftShader・低品質時の報告。実GPU・iPhone16での計測ではない。1描画呼出しでもレイヤー重複描画の負荷は残る。現コードは球・面・トーラス等であり、MUSANの共通リグと服着脱への追従は未確認。通常GLBに独自GLSLを保持して移植できるわけではない。
[LICENSE MIT](https://github.com/MelodicBloom/fur-shader-playground/blob/7104284e3dd58490800f05040845f1c4aa293b19/LICENSE)（9633262df5ce）。配布時は著作権・許諾文を保持、依存等別。
既存モミの木の枝先曲げとは別方式。BOSSは現時点で短毛テクスチャを優先し毛のリグ不要と判断しているので、採用優先度は低い。将来、三次元の毛先が必要になった場合だけ同じ球体で標準PBR、sheen、12/24層を比較。輪郭・斜光・フレーム時間・VRAM、静止時と操作時を分離。MUSAN本体を変更しない。
