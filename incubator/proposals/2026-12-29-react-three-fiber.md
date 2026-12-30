# React Three Fiber — Three.jsをReactコンポーネント化

評価日：2026-12-29 JST
Source：Human-submitted（10 reposの第4項）
一次評価：A+（ChatGPT、3D UIを構造化・再利用）
二次評価：A（Reactを既に使う案件に明確な利点、既存Vanilla案件の置換は不要）
Evidence：CONFIRMED（README・package.json・MIT原文・公式ドキュメント）、性能未実測
Decision：CANDIDATE／Dedup：NEW（確認範囲内）
適用基準：research-dedup 2026-12-19.1、blob 2e1f6d664b91。development tree c6606a23b9f5、854パス非省略、proposals/research/skills/UI_dev_Labの256 Markdown本文・判断台帳、Airtable Harness Inbox 217件を照合。既存THREE-CustomShaderMaterial評価でR3F peer言及あり、単独保存済み評価なし。未保存草稿・その他プロジェクト全本文は未網羅。

公式：https://github.com/pmndrs/react-three-fiber
README：https://github.com/pmndrs/react-three-fiber/blob/master/readme.md
依存：https://github.com/pmndrs/react-three-fiber/blob/master/packages/fiber/package.json
MIT：https://github.com/pmndrs/react-three-fiber/blob/master/LICENSE
公式性能注意：https://r3f.docs.pmnd.rs/advanced/pitfalls

Three.jsのReact renderer。JSXをThreeオブジェクトへ変換し、入力イベント、状態、部品組立、描画ループをReactの構成部品と接続する。新しい3Dエンジンではない。masterのpackage.jsonは9.8.1、React/ReactDOM >=19 <19.4、three >=0.156、READMEはR3F v8=React18、v9=React19の対応を明記。公開npmの最新版は別途固定する。高速更新をReact stateへ毎フレーム流さず、描画ループでdeltaを使う、インスタンス化・資源共有・破棄を意識する。作者の速度優位の記載を独立測定済みと扱わない。

既存Vanilla Three.jsは単独HTMLの箱庭やA/B比較デモで簡単かつ依存が少ないため維持。React開発の部品化・状態連動が具体的に必要な場合だけ候補。MIT表示を維持、依存パッケージのライセンス個別確認。外部モデル・APIは不要、開発AI使用枠は別。

最小検証案（未実施）：既存の小型GLB1体をVanilla/R3Fの2条件で表示し、照明・操作・サイズを固定。複数インスタンス、表示切替・解放の後に、初回転送量、p95フレーム時間、描画呼び出し、メモリ、修正回数をPCとiPhone Safariで比較。React版が必要な場合のみ採用。未インストール、未実行、未課金。保存＝採用承認ではない。
