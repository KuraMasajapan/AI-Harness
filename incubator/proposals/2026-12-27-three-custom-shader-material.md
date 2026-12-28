# THREE-CustomShaderMaterial (CSM)｜A+ → A

評価日：2026-12-27 JST
Source: Shader Atlas 定期調査
評価基準：research-dedup v2026-12-19.1（2e1f6d664b91）
Implementation: NOT_IMPLEMENTED

**用途：布・水・植生・接触影等を既存PBR材質へ追加する共通の実装部品**。3D／物体空間・ワールド空間／頂点＋フラグメント／GLSL・Three.js WebGL。

- [公式リポジトリ](https://github.com/FarazzShaikh/THREE-CustomShaderMaterial) 固定コミット `cf86e956715bd6cd97e7ae61ffdf459e4a4c822e`、package 6.4.0。
- [MIT原文](https://github.com/FarazzShaikh/THREE-CustomShaderMaterial/blob/cf86e956715bd6cd97e7ae61ffdf459e4a4c822e/LICENSE.md)、[依存定義](https://github.com/FarazzShaikh/THREE-CustomShaderMaterial/blob/cf86e956715bd6cd97e7ae61ffdf459e4a4c822e/package/package.json)、[実装](https://github.com/FarazzShaikh/THREE-CustomShaderMaterial/blob/cf86e956715bd6cd97e7ae61ffdf459e4a4c822e/package/src/index.ts)を確認。Three >=0.159、React >=18、R3F >=8をpeerとして宣言（Vanillaエントリあり、直接依存は空）。実装は既存材質のonBeforeCompileとキャッシュキーを拡張する。
- **何が得られるか**：標準材質の色・粗さ・光の反射などの土台を活かし、独自処理を足す作業を共通化できる。Lightwellの距離減衰、宵の泊地の波、植生の頂点変形のような処理を個別効果として整理する道具。シェーダー完成品ではない。
- **既存との差**：LightwellはThree純正onBeforeCompileで既に実証。単純な効果1つなら既存方式で十分。複数の効果を組み合わせる場合の保守、パッチやuniform管理が価値候補。依存追加、Three更新に伴う内部シェーダー差、既存処理との衝突、プログラム再コンパイル、カスタム処理のGLBへの保持不可/未検証がリスク。WebGPU/TSLにそのまま移植とは扱わない。
- **最小実証案**：同じLightwellのベンチと光源でA=現在のonBeforeCompile、B=CSMで同じ式のみを移植。描画差・フレーム時間・再コンパイル回数・実装行数を比較。影や色が同じでも保守の改善がなければ追加依存は不要。iPhone実機、GLB再読込は別。
- Evidence: CONFIRMED（原コード・ライセンス・依存宣言）、UNVERIFIED（性能・品質維持・実機・他レンダラ）。Dedup: UNCONFIRMED（現行の専用評価一致なし、全過去本文未網羅）。Decision: CANDIDATE。提案先: `incubator/proposals/2026-12-27-three-custom-shader-material.md`、未保存・採用未承認。

## 照合範囲・次回
research-dedup v2026-12-19.1（blob 2e1f6d664b91）、HARNESS主要4文書とskills README、development 79b306e4（847パス、非切り捨て）、既存初期棚卸し正式ファイル、技術判断台帳、候補関連ファイル名と本文、Harness Inbox 212件（名称・URL等の文字列）、黒板102カードの名称・本文検索。過去322件索引案は前回棚卸しの参照範囲を継承するが本日の候補の全本文再照合ではない。既存Paperのみ一致。全ブランチ・過去会話・すべての実装原コードは未網羅、残る新規2件の重複は未確認。今回は無料Web検索＋GitHub一次コード中心、X新規検索0（無料枠を温存）、課金0。新規インストール・実装・GitHub書込み・Codex利用なし。次は既存Skyport実装の効果単位整理、光と影・水の候補、最近の公式技術投稿の探索を優先する。開発トークンと端末性能は未測定。保存・実証は別途承認。
