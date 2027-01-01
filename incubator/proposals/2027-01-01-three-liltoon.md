# three-liltoon｜A+ → A+

評価日：2027-01-01 JST
Source: Shader Atlas 定期探索（公開Web/GitHub、X直接検索なし）
評価基準：research-dedup v2026-12-19.1（2e1f6d664b91）。
Dedup: UNCONFIRMED（development d99a411557c7f5589098c575fea8b42a0f877b51 の888パス・評価関連350 Markdown全文、Harness Inbox 223件、黒板177カードで名称・URL照合。同一候補の記載なし。その他プロジェクト全文・未保存資料は未網羅）。
Implementation: NOT_IMPLEMENTED。
Evidence: CONFIRMED（README・コード・ライセンス・テスト仕様）、UNVERIFIED（独立実行・描画品質・性能・互換性）。Decision: CANDIDATE。

分類：キャラクター材質・毛・輪郭・透明材質／3D／物体空間・追加描画パス／GLSL ES・WebGL2。単一シェーダーでなく材質統合ライブラリ。

公式：https://github.com/mochiya-labs/three-liltoon
固定：v0.1.9、commit 4e7a37e27156f0755ca8ad560dda037d8da5d994（2026-10-17）。
[README](https://github.com/mochiya-labs/three-liltoon/blob/4e7a37e27156f0755ca8ad560dda037d8da5d994/README.md)（7dd1a52a5bab）：UnityのlilToonをWebGL2に移植する非公式alpha。通常GLBにlilToon設定が自動付与されるわけではなく、専用glTF拡張 MOCHIYA_materials_liltoon 1.3 または実行時の材質指定が必要。標準GLBのフォールバックは保持。Three.js peer >=0.180.0 <0.190.0、作者確認版0.180.0/0.185.1、任意VRM peer >=3.4.0 <4。WebGPU/WebXR非対応。ライティング・影・透明描画はUnityと差がある。
[原コード FurDeformation.ts](https://github.com/mochiya-labs/three-liltoon/blob/4e7a37e27156f0755ca8ad560dda037d8da5d994/src/renderer/FurDeformation.ts)（2e0e995186a0）：骨行列とウェイトで元形状を浮動小数点レンダーターゲットに変形するGLSL3。通常メッシュとSkinnedMesh対応、CPUフォールバック。既存Fur Shader Playground（球体中心、スキン追従未確認）とは異なる。
[テスト](https://github.com/mochiya-labs/three-liltoon/blob/4e7a37e27156f0755ca8ad560dda037d8da5d994/test/integration/fur-skinning.spec.ts)（f354d231d537）：4骨・モーフ付きのベイク参照と反復描画差を比較する仕様。[parity README](https://github.com/mochiya-labs/three-liltoon/blob/4e7a37e27156f0755ca8ad560dda037d8da5d994/test/parity/README.md)（3cf1f5cadfc8）：承認済みUnity参照画像なしと明記、通常テストの完了をUnity同等の証明としない。こちらでは未実行。
[MIT LICENSE](https://github.com/mochiya-labs/three-liltoon/blob/4e7a37e27156f0755ca8ad560dda037d8da5d994/LICENSE)（16296f0a110d）、[THIRD_PARTY_NOTICES](https://github.com/mochiya-labs/three-liltoon/blob/4e7a37e27156f0755ca8ad560dda037d8da5d994/THIRD_PARTY_NOTICES.md)（040b1a8fb979）、lilToon由来含む通知を保持。素材/モデル/第三者依存別途確認。Node >=20、ESM。npm配布現物未確認。

用途：将来の着せ替え可能なキャラクターやアニメ調3D。MUSANの現在の柔らかい短毛・標準GLBの目標では先にPBR・sheenと顔の改善を優先。独自材質が必要になった場合のみ、別の小型骨付き試作で標準PBR／toon／furを同視点・照明・色・ポーズで比較。前側・側面・斜光、関節追従、衣装境界、GPU/CPU時間・VRAM・GLB再読込時のフォールバック・iPhone16で検証。現作品は変更しない。低負荷・同等品質・GLB汎用表示は未証明。導入・実証は別承認。
