# Spark — Three.js向け3D Gaussian Splatting描画

評価日：2026-12-29 JST
Source：Human-submitted（10 reposの第8項）
一次評価：A+（ChatGPT、写真由来の自然な室内・景観の表示）
二次評価：A（独自景観、室内背景の候補。MUSANの正本形状・衣服・PBRメッシュの代替にはしない）
Evidence：CONFIRMED（公式資料、package.json、MIT原文）、速度・対応率の作者主張はSINGLE REPORT／実機未測定
Decision：CANDIDATE／Dedup：NEW（確認範囲内）
適用基準：research-dedup 2026-12-19.1、blob 2e1f6d664b91。development tree c6606a23b9f5、854パス非省略、proposals/research/skills/UI_dev_Labの256 Markdown本文・判断台帳、Airtable Harness Inbox 217件を照合。同一保存済み評価なし。未保存草稿・その他プロジェクト全本文は未網羅。

公式：https://github.com/sparkjsdev/spark
資料：https://sparkjs.dev/
README：https://github.com/sparkjsdev/spark/blob/main/README.md
性能上の注意：https://github.com/sparkjsdev/spark/blob/main/docs/docs/performance.md
依存：https://github.com/sparkjsdev/spark/blob/main/package.json
MIT：https://github.com/sparkjsdev/spark/blob/main/LICENSE

Gaussian splatは位置・姿勢・広がり・色・不透明度を持つ多数の粒を投影し、透明度を合成する表現。SparkはThree.js上のWebGL2で既存メッシュと合成し、PLY/SPZ等を読み込んで描画する。mainのpackage.jsonは2.5.0、three >=0.180.0。作者は端末対応・性能を示すが、ユーザー端末での独立実証は未実施。splat数・画面上の重なり・DPRがGPUの描画負荷を左右することを公式資料で確認。

Sparkはビューアー／描画基盤で、写真からの3DGS自動生成や、再編集可能な通常のポリゴン、PBR材質、衝突形状、服の着脱、標準リグ付きGLBを自動生成するサービスではない。箱庭・写真に近い風景・展示物の背景として、Poly Haven/SimReadyのメッシュ資産とは使い分ける。MIT表示を維持、撮影場所・人物・サンプルsplatデータの権利・個人情報は別途確認。描画自体にAI推論は不要、素材生成の計算コストは別。

最小検証案（未実施）：使用許諾が明確な小型3DGS1件を箱庭環境で単独表示し、メッシュとの遮蔽を確認。ファイル容量、ロード時間、p95フレーム時間、表示破綻・DPR、iPhone Safari/Windowsの操作を比較。実在室内の撮影データは本人承認を得るまで使わない。未インストール、未実行、未課金。保存＝採用承認ではない。
