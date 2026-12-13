# みはらし畑 — Codex 引き継ぎ資料

作成: ナル (Devin) 2026-12-13 / 対象: むーさん・Codex・あるじ

## これは何

小規模兼業農家の畑・田んぼ管理アプリ（家族の作業帳）。一般公開も視野に入れているため保守運用の容易性が重要。まずは private 版 (`app-private/`) を家族で使う段階。

**アーキテクチャは意図的にシンプル**: FastAPI + SQLite（単一ファイル `farm.db`）+ 素の HTML/JS/CSS（ビルドなし）。フレームワークやビルド工程を入れない方針。

## 起動手順

```bash
cd projects/miharashi-hatake/app-private
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt   # fastapi, uvicorn, python-multipart
python3 -m uvicorn app:app --host 0.0.0.0 --port 8488
# → http://localhost:8488/
```

- 初回アクセスは「管理者の初期設定」画面（名前・ログインID・パスワードを入力して作成）。
- メンバーは設定画面で招待コードを発行 → 招待コードから登録（招待制・個別パスワード）。
- **ライブデータの復元**: `sqlite3 farm.db < ../scripts/seed-live.sql` で2026-12-13時点のスナップショット（地図4枚・区画2件・作物・作業記録・機具・伝言板）を投入できる。member/session/invite/pw_hash は含まないので、起動後に管理者初期設定をやり直すこと。
- 認証は `mhs_session` クッキー（httponly）。APIは `/api/...`。

## 構成

```
app-private/
  app.py            FastAPI + sqlite3。全エンドポイント・テーブル作成・認証・監査ログ
  farm.db           SQLite実DB（.gitignore対象。スナップショットは scripts/seed-live.sql）
  static/
    index.html      全画面を1ファイルに (home/areas/detail/work/equipment/settings + カレンダーモーダル)
    app.js          全部のUIロジック (~500行)。S=グローバル状態、api()=fetchラッパ
    codex.css       Codexデザインのスタイル。CSS変数で light/dark テーマ
    farm.png        拠点の俯瞰図（区画ポリゴンは画像ピクセル座標のJSON）
    maps/           追加地図画像
docs/               これまでの仕様・Codexモック案・レビュー資料（下に主要なもの）
scripts/seed-live.sql  ライブDBスナップショット
backend/            旧 v0 API（むーさん仕様の別実装。app-private が現行）
```

## 実装済み（2026-12-13時点）

- 招待制アカウント（管理者=あるじ + メンバー個別パスワード）、ログイン/ログアウト
- 事後承認制: メンバーの記録は即反映、管理者が否決すると差し戻し・回答要求が本人に通知 (`message` kind=system)
- 作業の伝言板: 全体連絡 + 区画ごとの連絡、要確認フラグ、未読バッジ、**作業記録の保存で自動投稿**（例: あるじさんが右の段々畑で除草）
- 区画ポリゴン: 画像上の頂点クリックで新規描画、「形を編集」で頂点ドラッグ/辺の+で追加/頂点削除/確定・取消。14色パレットで色分け、選択中は白枠+発光。表示フィルタ（すべて表示/解除）
- 日時3分離（作業日 date / 入力 created_at / 承認 reviewed_at）、全変更を `change_log` に監査
- 区画・機具は削除ではなくアーカイブ方針（履歴を残す）
- PCは管理者以外ビューモード（画面幅が広いとき非管理者の編集系UIを隠す `applyViewMode`）、記録はスマホ経由の想定
- 月間カレンダー（📅ボタン→全画面モーダル）: Open-Meteo 実予報（約16日先まで濃色）+ それより先は昨年同日実績（薄色・点線）+ 日ごとの作業記録 + 作物生育ガントバー（カレンダーと同月スケール、赤線=今日、◆=収穫目安）
- light/dark テーマ切替（右上 ☀️/🌙、現在モードのアイコン表示、localStorage `theme`）
- API応答は `Cache-Control: no-store`（削除直後に古い一覧が見える障害の再発防止）。静的ファイルは `?v=YYYYMMDD` のキャッシュバスターで更新

## 設計上の重要な決定

- **地図3層構造（全体→エリア→品種）は「後から増やす」方針で未導入**。現行は平たい `map → region(polygon)` 構成。必要になったら area テーブル + region.area_id を足すだけにする（剥がすより足す方が楽という結論）
- 自動天気検知ポリゴンは不可能なので人が描く。仮枠で登録→あとから「形を編集」で修正する運用
- 凡例: 実線マス=実データ（観測・予報）、点線で薄いマス=昨年同日実績
- 配色: Codex採用のライト案D（明灰+ブルーアクセント）とダーク案B（深緑）をテーマ化。高齢者向けに文字は大きめだが「先進的」な見た目を維持する方針（あるじの指定）
- **UI変更は必ず 1) 画像モック提示 → 2) あるじ承認 → 3) 実装** の順（あるじのルール、厳守）

## 残タスク（大きい順）

1. **LINE実連携** — 通知の外部配信（差し戻し・回答要求・伝言板）。Messaging APIのチャネルキーが必要（あるじに要相談）。連絡UIはLINE風チャットで実装済み
2. **AI自動承認の配線** — 決定: 定型の新規報告のみAIが自動承認（許可した区画×作業種別の組み合わせに限定）。訂正・削除・区画変更は必ず人へ回す。サーバー側に auto_approve ルール表 + POST work-log 時の判定を足す形
3. 共有PC運用の細部（ログイン中ユーザーの表示強化など、必要になったら）
4. スマホUIの本格確認（現状はレスポンシブだが細部未検証）

## 運用上の注意

- `app-private/static/maps/` の画像・`farm.png` はリポジトリにコミット済み。`farm.db` はコミットしない（シードで復元）
- **DevinのプレビューURLは期限つき**（あるじのDevin試用期間終了後は動かない）。本番運用は **Vercel + Supabase** 方針で決定（`docs/vercel-supabase-setup.md` に非エンジニア向け手順書あり）
- DB切替: 環境変数 `SUPABASE_DB_URL`（または `DATABASE_URL`）があると Supabase Postgres、無ければローカル SQLite。地図画像の新規アップロードは `SUPABASE_URL` + `SUPABASE_SERVICE_ROLE_KEY` 設定時に Supabase Storage バケットへ送られる（ローカルは従来通り `static/maps/`）
- Postgres移行: `scripts/schema-pg.sql`（スキーマ）→ `scripts/seed-live-pg.sql`（ライブデータ、パスワード・セッション除く）。再生成は `scripts/export_sqlite_to_pg.py`
- 外部APIは Open-Meteo（キー不要）。天気の緯度経度は設定画面で入力（`setting` テーブル）
- Codexへのデザイン依頼は「現在の雰囲気を保つ」ことを必ず明記（全体デザインの統一が求められている）
- ブランチ: 作業は `devin/1795932581-miharashi-hatake-spec`、マージ先は `development`

## 関連ドキュメント

- `docs/spec-v0.md` — むーさんの v0 API 仕様（backend/ 用）
- `docs/codex-polygon-board-brief.md` — ポリゴン+伝言板デザインの承認済みブリーフ
- `docs/codex-calendar-variants-brief.md` — カレンダー案A〜Eの検討
- `docs/admin-approval-proposal.md`, `docs/setup-flow.md` — 事後承認・導入フロー
