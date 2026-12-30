# Drei — R3Fの再利用可能な3D部品集

評価日：2026-12-29 JST
Source：Human-submitted（10 reposの第5項）
一次評価：A+（ChatGPT、3D部品開発の省力化）
二次評価：A（R3F前提では有益、Vanilla Threeのみには追加導入不要）
Evidence：CONFIRMED（README、ソース、package.json、MIT原文）
Decision：CANDIDATE／Dedup：NEW（確認範囲内）
適用基準：research-dedup 2026-12-19.1、blob 2e1f6d664b91。development tree c6606a23b9f5、854パス非省略、proposals/research/skills/UI_dev_Labの256 Markdown本文・判断台帳、Airtable Harness Inbox 217件を照合。同一保存済み評価なし。未保存草稿・その他プロジェクト全本文は未網羅。

公式：https://github.com/pmndrs/drei
README：https://github.com/pmndrs/drei/blob/master/README.md
依存：https://github.com/pmndrs/drei/blob/master/package.json
MIT：https://github.com/pmndrs/drei/blob/master/LICENSE
GLBローダー実装：https://github.com/pmndrs/drei/blob/master/src/core/Gltf.tsx
公式GLTF資料：https://drei.docs.pmnd.rs/loaders/gltf-use-gltf

@react-three/dreiはR3F用の既製部品・抽象化。useGLTF、カメラ、Environment、材質、文字、反射・影、各種インタラクションを提供。masterの依存はR3F ^9、React/ReactDOM ^19、three >=0.159。R3Fへの依存に加え、多くの追加パッケージを含むため必要な機能とビルドを選ぶ。useGLTFのDraco decoderは公式実装でGoogle CDNを既定参照し、decoder pathの変更が可能。ネットワーク依存を避ける用途ではdecoderを同梱・固定し、オフライン表示を確認する。個別の追加資産・HDRI・フォント・外部モデルの許諾はライブラリMITとは別。

箱庭・Mu-san比較UIのGLB読み込みには既存GLTFLoader/OrbitControls等で十分な場合がある。React製3D編集・衣服一覧の繰り返し部品ではuseGLTF等に価値が見込まれる。最小検証案（未実施）：R3F単体とDreiのuseGLTF＋カメラ操作を比較し、同一GLBの表示・操作、キャッシュ／モデル破棄、ネットワーク要求、転送サイズ、p95描画時間、記述量を確認。MIT表示を維持。未インストール、未実行、未課金。保存＝採用承認ではない。
