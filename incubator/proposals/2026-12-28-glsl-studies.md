# GLSL Studies｜A++ → A+

評価日：2026-12-28 JST
Source: Shader Atlas 定期調査
評価基準：research-dedup v2026-12-19.1（2e1f6d664b91）、quality-root-prototype。
Evidence: CONFIRMED（原コード・README・LICENSEの存在と記述範囲）、UNVERIFIED（性能・品質・実演再現）。Dedup: UNCONFIRMED（development 848パス、関連16 Markdown、台帳、Harness Inbox 214件、黒板116件確認。同名・URLなし。全本文・未保存草稿未網羅）。Decision: CANDIDATE。Implementation: NOT_IMPLEMENTED。

分類：毛・布・材質・VFX／2D・3D共通原理／画面空間フラグメント、SDF・レイマーチ、GLSL ES 3.00。

[公式ギャラリー](https://github.com/gokayfem/glsl-studies)／[固定版](https://github.com/gokayfem/glsl-studies/tree/fbd8580b87b6b29578f3a4a0f9249128a7de64c9)（2026-12-14更新）。
作者READMEでは44分類の653作品と347のShader Skillsショーケース、計1,000のアニメーションを案内。全てを独立した移植可能シェーダーとして数えない。今回の確認は3作品の原コード。
- [レッキスウサギの短い毛皮](https://github.com/gokayfem/glsl-studies/blob/fbd8580b87b6b29578f3a4a0f9249128a7de64c9/fur/lib/02_rex_rabbit_flank.glsl)：毛の密度、毛足、色、毛の流れを定義し、毛の方向に応じた描画を行う。blobs c9675b0ae181。
- [メリノ羊のフリース](https://github.com/gokayfem/glsl-studies/blob/fbd8580b87b6b29578f3a4a0f9249128a7de64c9/fur/lib/03_merino_sheep_fleece.glsl)：毛の束・カール・高さ・色の変化を数式化。be95d6a1f758。
- [タオル生地のループ毛](https://github.com/gokayfem/glsl-studies/blob/fbd8580b87b6b29578f3a4a0f9249128a7de64c9/textiles/lib/05_terry_cloth_loop_pile.glsl)：糸のカーブ・照明・遮蔽を手続き的に表現。85b96bd1b3a7。

既存Poly Haven/ambientCGは撮影由来PBR、Matsynthは材質生成、Image to PBRは画像由来。GLSL Studiesの差は、毛・布の描画過程そのものをコードで読める点。既存Dテクスチャを置き換える根拠はまだない。上記毛皮コードは独自カメラ・照明とサンプリングを持つ画面全体の描画例で、GLBの標準PBRとしてそのまま貼れない。移植には照明なしのBaseColorと法線・粗さ等を別々に取り出す/作る工程、継ぎ目とUVの確認が必要。既存のモデル形状・リグへ直接適用できる証拠なし。

権利：[MIT](https://github.com/gokayfem/glsl-studies/blob/fbd8580b87b6b29578f3a4a0f9249128a7de64c9/LICENSE)（89916c719ec7）。[個別クレジット](https://github.com/gokayfem/glsl-studies/blob/fbd8580b87b6b29578f3a4a0f9249128a7de64c9/credit.md) と [第三者通知](https://github.com/gokayfem/glsl-studies/blob/fbd8580b87b6b29578f3a4a0f9249128a7de64c9/THIRD_PARTY_NOTICES.md) に適用範囲・作者のMIT/CC0等が明記されている。再配布する場合は対象コードの通知と元許諾まで再照合。外部参考画像・論文の権利は別。コレクション一括取得は不要。

最小検証案：同じ球体・クリーム色（BOSSに確認）・照明・視点・解像度、現行D 1K対コード由来の新しい1K素材。毛束の細かさ、素材の繰返し境界、斜光、GLB再読込、容量と実機FPSを比較。原シェーダーそのものの見た目とPBRに落とした結果も区別。実行時AI不要の可能性は高いが、開発消費・描画負荷・品質は未実測。実証前に参考ギャラリーから目標を決定する。
