# みはらし畑 Vercel + Supabase 運用セットアップ手順

エンジニアでなくても順番に進められる手順です。全体で30〜60分程度。

## 構成

- **Vercel**: アプリ（FastAPI）を動かすサーバー。GitHubにpushすると自動でデプロイされる
- **Supabase**: データベース（Postgres）と地図画像の保管場所（Storage）
- **GitHub**: `KuraMasajapan/AI-Harness` の `development` ブランチにある `projects/miharashi-hatake/app-private` を使う

ローカル開発は従来どおり SQLite（`farm.db`）で動きます。環境変数 `SUPABASE_DB_URL`（または `DATABASE_URL`）が設定されているときだけ Postgres に切り替わるので、PC上での確認は今まで通り `uvicorn app:app --reload` でOKです。

---

## 1. Supabase 側の準備

### 1-1. プロジェクトを作る

1. https://supabase.com にログイン（おうちクエストと同じアカウントでOK）
2. 「New project」→ Organizationを選び、名前は `miharashi-hatake` など
3. Database password を決めて控える（後で接続文字列に使う）
4. Region は `Northeast Asia (Tokyo)` を推奨
5. 「Create new project」で数分待つ

### 1-2. テーブルを作る

1. 左メニュー「SQL Editor」→「New query」
2. リポジトリの `projects/miharashi-hatake/scripts/schema-pg.sql` の中身を全部貼って「Run」
3. 続けて `scripts/seed-live-pg.sql`（現在のライブデータの移行用スナップショット）を貼って「Run」
   - これで現在の区画・作物・作業記録・メッセージがそのまま入る
   - メンバーは名前と権限だけ移行され、パスワードは移行されない（後述の初期設定で再登録）

### 1-3. Storage にバケットを作る（地図画像用）

1. 左メニュー「Storage」→「New bucket」
2. Name: `maps`、**Public bucket** にチェックを入れて作成
   - アプリから新規アップロードされた地図画像はここに入る
   - リポジトリにコミット済みの画像（farm.png や既存の maps/）は Vercel からそのまま配信されるのでアップロード不要

### 1-4. 接続情報を控える

左下「Project Settings」→「Database」:

- **Connection string** →「URI」タブにある `postgresql://postgres:[YOUR-PASSWORD]@db.xxxx.supabase.co:5432/postgres` をコピーし、`[YOUR-PASSWORD]` を 1-1 のパスワードに置き換えたものを控える（これが `SUPABASE_DB_URL`）
- 接続プーラーを使う場合は「Transaction」モード（port 6543）のURIでも動く

左下「Project Settings」→「API」:

- `Project URL`（`https://xxxx.supabase.co`）→ `SUPABASE_URL`
- `service_role` のキー（`secret` と表示される長いキー。「Reveal」を押すと見える）→ `SUPABASE_SERVICE_ROLE_KEY`

⚠️ `service_role` キーは管理者権限です。アプリのサーバー側だけが使うもので、ブラウザや他の人には絶対に渡さないでください。

## 2. Vercel 側の準備

### 2-1. プロジェクトをインポート

1. https://vercel.com に GitHub アカウントでログイン
2. 「Add New…」→「Project」→ `KuraMasajapan/AI-Harness` を「Import」
3. **Root Directory** を `projects/miharashi-hatake/app-private` に設定（「Edit」ボタンから選択）
4. Framework Preset は「Other」のまま

### 2-2. 環境変数を入れる

「Environment Variables」に以下を追加（Production と Preview 両方）:

| 名前 | 値 |
|---|---|
| `SUPABASE_DB_URL` | 1-4 で控えた postgresql://... のURI |
| `SUPABASE_URL` | 1-4 の Project URL |
| `SUPABASE_SERVICE_ROLE_KEY` | 1-4 の service_role キー |
| `SUPABASE_BUCKET` | `maps`（1-3で別名にした場合はその名前） |

### 2-3. デプロイ

「Deploy」を押す。数分で `https://xxxx.vercel.app` のURLが発行される。

### 2-4. 初回起動の確認

1. 発行されたURLを開く → 管理者の初期設定画面が出る
2. あるじのアカウントで名前・ログインID・パスワードを再設定（移行でパスワードは引き継がれないため）
3. 地図・区画・記録が見えたら移行完了

## 3. 運用メモ

- **更新**: `development` ブランチにpushするだけで Vercel が自動デプロイ（別プロジェクトの Production ブランチ設定に応じて main マージでも可）
- **画像**: 設定画面からの地図追加・差し替えは Supabase Storage に保存される。サーバー再起動や再デプロイでも消えない
- **DBバックアップ**: Supabase ダッシュボードの「Database → Backups」で自動バックアップ（無料枠は7日分）
- **ローカル開発**: 環境変数を入れなければ従来通り SQLite で起動する。`app-private/farm.db` はgit管理外
- **制約**: Vercel 無料枠の関数実行時間は最長10秒。通常操作では問題ないが、長い処理を足すときは注意

## トラブルシュート

- **ログイン画面が出ない / 500系エラー** → Vercel の「Deployments → Functions → Logs」でエラーを見る。`SUPABASE_DB_URL` のパスワード部分（URIエンコード要、`@`や`#`は `%40` `%23`）が多い原因
- **地図が表示されない** → `map.image` が http 始まりの行は Supabase Storage の `maps` バケットが Public か確認
- **ローカルで psycopg2 のエラー** → `pip install -r requirements.txt` を再実行（ローカルで Postgres を使わなくてもインストール自体は必要）
