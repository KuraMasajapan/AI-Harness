# みはらし畑 プライベート版

あるじ自用の兼業農家管理アプリ。メイン画面は生成ジオラマ画像に区画ポリゴンを重ねた俯瞰図。

## 起動

```bash
pip install -r requirements.txt
uvicorn app:app --port 8488
# http://localhost:8488
```

DBは `farm.db`（SQLite、初回起動時に自動作成）。

## 使い方

1. 「区画を描く」を押して画像上で頂点をクリック → ダブルクリックで確定 → 名前・種類・畝数・実面積を登録
2. 区画をクリックすると詳細パネル（作付け登録・作業ログ）が開く
3. 「機具」で農機具の登録と保守点検記録

## API

- GET/POST/PUT/DELETE `/api/regions` — 区画（画像座標ポリゴン）
- GET/POST/DELETE `/api/crops` — 作付け
- GET/POST `/api/work-logs` — 作業ログ（date範囲・region_idで絞込）
- GET/POST `/api/harvests` — 収穫記録
- GET/POST `/api/equipment`, GET/POST `/api/maintenance-logs` — 機具と点検
- GET `/api/summary` — 一覧サマリ
