# PBR Surface Library — 生成済み材質の選択・再利用

評価日：2026-12-22 JST
出典：本人持込
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）
一次 A+（ChatGPT、ゲーム材質改善との関連性）／二次 A（具体的な用途と検証価値）
Evidence: CONFIRMED（公式資料、公開JSON API、PNGの取得と寸法確認、試作のビルド・自動テスト）；UNVERIFIED（実画面での質感・FPS・制作効果）
Decision: CANDIDATE（試作のみ、採用未決定）
Dedup: UNCONFIRMED（development a0cc476 の801パス、技術判断台帳・関連提案・既定ブランチ検索に同一候補なし。Airtable、全本文と未同期草稿は未照合）

公式：https://github.com/corysimmons/pbr
権利：https://github.com/corysimmons/pbr/blob/main/NOTICE.md
API：https://pbr.corysimmons.com/api/v1/catalog.json
材質：https://pbr.corysimmons.com/api/v1/materials/oiled.json

v2.0.1、667材質・10カテゴリ、1K/2K/4K。Albedo、OpenGL法線、ARM（AO/粗さ/金属度）、高さ。公式NOTICEは作者の生成済み素材とツールを権利範囲内でMIT、Poly Haven環境画像はCC0と説明。MIT表記を維持。公開JSONのGETは鍵不要。全素材は約94.58GBなので一括取得・スクリプト実行・外部サービス接続は不要。物理的正確さは作者も概算として扱う。

既存のThree.js手続きテクスチャ、Poly Haven等CC0とは重複するが、規格化された地図とAPIで候補選択と部分的な凹凸付加に価値。造形・接合部を優先し、写真風の全面置換、エンジン移行は避ける。

『宵の泊地』比較試作v6ではOiled Walnutの1024×1024 normal PNGを取得し、512×512に縮小・法線再正規化（381,749 bytes、MIT/出典明記）。橋床だけの任意B+モードに使用、通常Bの造形・色・物理は不変。標準BとB+を同地点・時刻で比較、iPhone/PCの実描画とFPS、負荷悪化10%以内、視覚的改善を確認して採否判断。32件の自動テスト・ビルド・非公開反映は成功。WebGL表示差は未検証。本編・Core・Airtableは変更なし。外部AI推論や新規有料API・ツールインストールなし。
比較版：https://skyport-detail-lab-kuramasa.sunnysole15.chatgpt.site/?detail=1&pbr=1

Recall: PBR, corysimmons/pbr, normal map, 三次元材質, 木材, 宵の泊地
