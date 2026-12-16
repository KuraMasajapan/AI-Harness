# みはらし畑 Vercel + Supabase 運用セットアップ手順

エンジニアでなくても順番に進められる手順です。全体で30〜60分程度。

## 構成

- **Vercel**: アプリ（FastAPI）を動かすサーバー。GitHubにpushすると自動でデプロイされる
- **Supabase**: データベース（Postgres）と地図画像の保管場所（Storage）
- **GitHub**: `KuraMasajapan/AI-Harness` の `development` ブランチにある `projects/miharashi-hatake/app-private` を使う

ローカル開発は従来どおり SQLite（`farm.db`）で動きます。環境変数 `SUPABASE_DB_URL`（または `DATABASE_URL`）が設定されているときだけ Postgres に切り替わるので、PC上での確認は今まで通り `uvicorn app:app --reload` でOKです。

> **すでにSupabaseの14テーブル・RLS・データ移行が完了している場合**
> 既存データの再構築は不要です。そのまま「1-4. 接続情報を控える」と「2. Vercel 側の準備」へ進んでください。

---

## 1. Supabase 側の準備

### 1-1. プロジェクトを作る

1. https://supabase.com にログイン（おうちクエストと同じアカウントでOK）
2. 「New project」→ Organizationを選び、名前は `miharashi-hatake` など
3. Database password を決めて控える（後で接続文字列に使う）
4. Region は `Northeast Asia (Tokyo)` を推奨
5. 「Create new project」で数分待つ

### 1-2. テーブルを作る（初回構築時のみ）

1. 左メニュー「SQL Editor」→「New query」
2. リポジトリの `projects/miharashi-hatake/scripts/schema-pg.sql` の中身を全部貼って「Run」
   - 全14テーブルの作成（`seed-live-pg.sql` および `app.py` が要求する全列を含む）と、全14テーブルの **RLS（Row Level Security）有効化** まで一気に実行される
   - 冪等（`IF NOT EXISTS`）なので、既存DBに対して再実行しても既存データは消えない
3. 続けて `scripts/seed-live-pg.sql`（現在のライブデータの移行用スナップショット）を貼って「Run」
   - これで現在の区画・作物・作業記録・メッセージがそのまま入る
   - メンバーは名前と権限だけ移行され、パスワードは移行されない（後述の初期設定で再登録）

### 1-3. Storage にバケットを作る（地図画像用）

1. 左メニュー「Storage」→「New bucket」
2. Name: `maps`、**Public bucket** にチェックを入れて作成
   - アプリから新規アップロードされた地図画像はここに入る
   - リポジトリにコミット済みの画像（farm.png や既存の maps/）は Vercel からそのまま配信されるのでアップロード不要

### 1-4. 接続情報を控える

#### Database 接続URI（`SUPABASE_DB_URL`）
上部「Connect」ボタン（または左下「Project Settings」→「Database」→「Connection string」→「URI」）:

- Vercel などのサーバーレス環境では **Transaction pooler（port `6543`）** のURIを推奨:
  `postgresql://postgres.[PROJECT-REF]:[YOUR-PASSWORD]@aws-0-ap-northeast-1.pooler.supabase.com:6543/postgres`
- `[YOUR-PASSWORD]` を 1-1 のパスワードに置き換える（`@` `#` `%` などの記号はURIエンコード要）
- `sslmode=require` は未指定でもアプリ側で自動付与される。`?pgbouncer=true` が付いたURIを貼ってもアプリ側で自動除去するためそのまま使える

#### Project URL と新 Secret key（`SUPABASE_URL` / `SUPABASE_SECRET_KEY`）
左下「Project Settings」→「API Keys」（旧「API」タブ）:

- `Project URL`（`https://xxxx.supabase.co`）→ **`SUPABASE_URL`**
- **Secret keys** セクションの `sb_secret_` で始まる新しい Secret key → **`SUPABASE_SECRET_KEY`**
  - 旧来の `service_role` キー（JWT形式）は 2027年初頭に廃止予定のため、新しい `sb_secret_` キーを使う
  - アプリの Storage アップロードは新方式（`apikey: sb_secret_...` ヘッダー、JWT用の `Authorization: Bearer` を付けない方式）に対応済み
  - ※ 後方互換のため旧環境変数 `SUPABASE_SERVICE_ROLE_KEY` もフォールバック対応しているが、新規設定では `SUPABASE_SECRET_KEY` を使用すること

⚠️ `SUPABASE_SECRET_KEY` は管理者権限です。アプリのサーバー側だけが使うもので、ブラウザや他の人には絶対に渡さないでください。

## 2. Vercel 側の準備

### 2-1. プロジェクトをインポート

1. https://vercel.com に GitHub アカウントでログイン
2. 「Add New…」→「Project」→ `KuraMasajapan/AI-Harness` を「Import」
3. **Root Directory** を `projects/miharashi-hatake/app-private` に設定（「Edit」ボタンから選択）
4. Framework Preset は「Other」のまま

### 2-2. 環境変数を入れる

「Environment Variables」に以下を追加（Production と Preview 両方）:

| 環境変数名 | 必須 | 値 / 説明 |
|---|---|---|
| `SUPABASE_DB_URL` | 必須 | 1-4 で控えた Transaction pooler（port `6543`）の `postgresql://...` URI |
| `SUPABASE_URL` | 必須 | 1-4 の Project URL（`https://xxxx.supabase.co`） |
| `SUPABASE_SECRET_KEY` | 必須 | 1-4 の `sb_secret_` で始まる新しい Secret key |
| `SUPABASE_BUCKET` | 任意 | `maps`（既定値も `maps`、1-3 で別名にした場合のみ変更） |
| `ADMIN_SETUP_TOKEN` | 初回必須 | 初回管理者登録を保護するための任意のランダム文字列（例: 20文字以上の英数字）。未設定だと本番（Vercel/Postgres）では初回管理者登録が自動的にロックされる |

### 2-3. デプロイ

「Deploy」を押す。数分で `https://xxxx.vercel.app` のURLが発行される。

### 2-4. 初回起動の確認

1. 発行されたURLを開く → 管理者の初期設定画面が出る
2. **セットアップトークン** に 2-2 で設定した `ADMIN_SETUP_TOKEN` を入力し、あるじの名前・ログインID・パスワード（PBKDF2-HMAC-SHA256 でハッシュ保存）を設定
3. 地図・区画・記録が見えたら移行完了
4. 完了後、Vercel の環境変数 `ADMIN_SETUP_TOKEN` は削除してしまってOK（管理者が1名以上登録済みの時点で `/api/setup-admin` は二度と実行できない）

## 3. 運用メモ

- **更新**: `development` ブランチにpushするだけで Vercel が自動デプロイ（Production ブランチ設定に応じて main マージでも可）
- **画像**: 設定画面からの地図追加・差し替えは Supabase Storage に保存される（Vercel は読み取り専用ファイルシステムのため、`SUPABASE_URL` と `SUPABASE_SECRET_KEY` の設定が必須）。サーバー再起動や再デプロイでも消えない
- **セキュリティ**:
  - 全14テーブルで RLS を有効化しているため、Supabase の公開 API（PostgREST）経由での匿名アクセスは遮断される
  - 全API（参照・追加・更新・削除）でセッション認証（管理操作は管理者権限）を検証し、メンバー一覧APIはパスワードハッシュを返さない
  - パスワードはソルト付き PBKDF2-HMAC-SHA256（600,000回）で保存される
- **DBバックアップ**: Supabase ダッシュボードの「Database → Backups」で自動バックアップ（無料枠は7日分）
- **ローカル開発**: 環境変数を入れなければ従来通り SQLite で起動する。`app-private/farm.db` はgit管理外
- **制約**: Vercel 無料枠の関数実行時間は最長10秒。通常操作では問題ないが、長い処理を足すときは注意

## トラブルシュート

- **ログイン画面が出ない / 500系エラー** → Vercel の「Deployments → Functions → Logs」でエラーを見る。`SUPABASE_DB_URL` のパスワード部分（URIエンコード要、`@`や`#`は `%40` `%23`）が多い原因
- **初回管理者設定で「ADMIN_SETUP_TOKEN が未設定」と出る** → Vercel の Environment Variables に `ADMIN_SETUP_TOKEN` を追加して再デプロイする
- **地図アップロードで 500 エラー** → `SUPABASE_URL` と `SUPABASE_SECRET_KEY`（`sb_secret_` 始まり）が設定されているか、`maps` バケットが存在するか確認
- **地図が表示されない** → `map.image` が http 始まりの行は Supabase Storage の `maps` バケットが Public か確認
- **ローカルで依存パッケージ不足** → `pip install -r requirements.txt` を再実行（`fastapi`, `uvicorn[standard]`, `psycopg2-binary`, `python-multipart` が含まれる）
