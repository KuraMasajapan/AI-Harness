# Google model-viewer — GLB検品・公開用3Dビューア

評価日：2026-12-29 JST
Source：Human-submitted（10 reposの第9項）
一次評価：A++（ChatGPT、GLBをスマホ/PCで簡単に見せる用途に直接関連）
二次評価：A+（既存の配布ZIP・表示不具合確認・3D作品比較の閲覧窓口を低負担化）
Evidence：CONFIRMED（README、依存定義、Apache-2.0原文、AR・操作の公式仕様）、実機未測定
Decision：CANDIDATE／Dedup：NEW（確認範囲内）
適用基準：research-dedup 2026-12-19.1、blob 2e1f6d664b91。development tree c6606a23b9f5、854パス非省略、proposals/research/skills/UI_dev_Labの256 Markdown本文・判断台帳、Airtable Harness Inbox 217件を照合。同一保存済み評価なし。未保存草稿・その他プロジェクト全本文は未網羅。

公式：https://github.com/google/model-viewer
ドキュメント：https://modelviewer.dev/docs/
AR資料：https://modelviewer.dev/examples/augmentedreality/
README：https://github.com/google/model-viewer/blob/master/packages/model-viewer/README.md
依存：https://github.com/google/model-viewer/blob/master/packages/model-viewer/package.json
Apache-2.0：https://github.com/google/model-viewer/blob/master/LICENSE

Web Componentsの<model-viewer>でGLB/glTFを表示し、カメラ操作、アニメーション、poster、alt、操作注釈、ARを提供する。React不要。AndroidではWebXR/Scene Viewer、iOSではQuick Lookを使用可能と公式資料が説明。iOSの自動USDZ生成はアニメーション等が制約され、必要なら別途ios-srcに検証済みUSDZを指定する。空間共有型マルチプレイヤーARには別の仕組みが必要。masterのpackage.jsonは4.4.0、three ^0.183.0をpeerとする（r188との無条件同時利用不可）。ライブラリはレンダラーの既定品質を提供するが、作品独自シェーダーや自由な複数物体配置には従来Three.jsが適する。

Apache-2.0の通知・改変の明示等を維持し、モデル・HDRI・デコーダ・フォント等の利用条件は個別確認。CDN版だけでなく版固定・自前ホストを候補とする。GLBの閲覧不具合と作品品質を区別した検品、モバイル配布、資産図鑑に活用し得る。

最小検証案（未実施）：既存自作GLB1体と軽量版を同一画面で表示。既存自作ビューアとのA/B比較でロード成功、操作、外観・アニメーション、容量、初回表示時間、キーボード/タッチ、iPhone Safari Quick LookとWindowsを確認。未インストール、未実行、未課金。保存＝採用承認ではない。
