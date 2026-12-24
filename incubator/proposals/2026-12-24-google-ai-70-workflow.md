# Google 2026年のAI活用70選 — 既存環境を補う機能の選別

評価日：2026-12-24 JST
Source: Human-submitted
原投稿：https://x.com/NewsFromGoogle/status/2135763894199050439
公式：https://blog.google/innovation-and-ai/technology/ai/google-ai-tips-2026/
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）
一次（ChatGPT）：A+（開発、調査、動画制作と関連）
二次：A+ / CANDIDATE（重点機能の比較検証用索引）
Evidence: CONFIRMED（Google公式発表・対象機能のドキュメント）／UNVERIFIED（日本の個別アカウントでの提供状況、利用枠・動作・品質の独立検証）
Dedup: UNCONFIRMED（統合記事）。developmentの813パス、技術判断台帳、Gemini API CLIの11/23の2候補、Google AI Studio運用ガイド、Harness Inboxの名称・URL6検索を照合。Antigravity CLI 1.5.29は12/11の既存HOLD（recoX8DJQtNyczntU）だが、今回は別の機能差分。元の判断は維持する。全ファイル本文と未保存草稿は未網羅。

## 評価
Google公式Xの長文記事（70項目）を全文取得。新製品70個ではなく、2026年に公開された機能や使い方の総集編。70項目すべてを個別に実機確認したわけではない。日常生活向けの多数の項目は既存のDot/Muse・Googleアプリで代替可能。BOSSに有益な差分を抽出した。

### 最優先：Antigravity Mobile / Remote Agents（A++、比較候補）
記事27。12月のiOS/Android版発表とRemote Agents文書を確認。個人GoogleアカウントのFreeを含むプランでクラウド実行が案内されている。iPhoneはiOS 26以降。ブラウザでも起動可。PCを閉じても処理継続し、差分・プレビュー・承認をスマホから扱える。自宅PCを付ける必要があるRemote Controlとは別。無料枠の実際の量は個別アカウント未確認、定期クラウドAutomationsとAntigravity Appsの公開機能は原則Pro/Ultra等の対象プラン。モバイルのlocalhostプレビューはWebSocket/SSE非対応。リモート既定権限はTurbo（承認なし）なので、Request Reviewへ変更し、秘密情報のない空プロジェクトから試すべき。GitHub OAuthは個別承認。Codex枠を回復させるものではなく、別枠の開発先候補。
https://antigravity.google/docs/remote-agents/
https://antigravity.google/blog/antigravity-mobile/

### 期間限定：Google Vids（A+、利用条件付き候補）
記事9。別の12/16公式告知で2027年1月31日まで個人Google/WorkspaceアカウントでAI動画生成最大25件を無償提供すると確認。年末記事はOmni 1.2 Flash、12/16告知はOmni 2.1 Flashに言及。実際に選べるモデル・長さ・残数は未確認。期間限定のUI内利用でありGemini APIの無料枠と同一ではない。自社作品・ポートフォリオの短い紹介素材に使える可能性。実行前に商用利用条件・データ取扱いを確認。
https://blog.google/products-and-platforms/products/workspace/vids-25-videos-offer/
https://vids.new

### Chrome Skills（A+、運用改善候補）
記事6。12/10公式更新で参照ファイル追加、会話による作成、SKILL.mdインポート/エクスポート、自動選択を案内。対応地域・言語のデスクトップChromeに展開中。iPhone版で同機能が使えるとは確認できていない。AI Request Studioで行っている反復プロンプトの整理を補完できるが、Dotのスキルをそのまま実行できる保証はない。Chromeは保存前にVirusTotalによる検査を行うと案内しているため、機密を含む内部スキルや参照資料は投入しない。まず公開情報だけの読み取り指示で検証。
https://blog.google/products-and-platforms/products/chrome/gemini-chrome-skills-update/
https://blog.google/intl/ja-jp/products/android-chrome-play/gemini-in-chrome/

### Gemini Docs MCP + Agent Skills（A+、開発の省トークン候補）
記事31。4/1公式評価はGemini APIのコード生成課題で正答率96.3%、正答当たりトークン63%削減を報告。GoogleのSDK・モデルの最新資料と実装指針を組み合わせる技術。NVIDIA nano-code2videoは映像コードの構造・制作工程、こちらはGemini API実装時の誤りと調査負荷を減らす。一般的なコーディングで63%削減との保証ではない。利用料金・実際の接続条件を確認してから、同一SDK課題でMCPなし／ありを比較する。
https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-docsmcp-agent-skills/
https://ai.google.dev/gemini-api/docs/coding-agents

### Gemini API File Slicing（A、文書・映像解析候補）
記事32。11/23公式発表でGemini 4モデルのAPIがPDFページ、Office/表計算の範囲、音声・動画の区間、解析レイヤーや解像度指定に対応。必要部分だけのトークン処理。ただし全ファイルはGoogleにアップロードされる。無料枠や料金はモデル・プロジェクト別。既存のローカル抽出でも代替できるので、公開PDFから必要範囲だけ取得する場合に品質・費用を比較。機密文書は使わない。
https://blog.google/innovation-and-ai/technology/developers-tools/file-slicing-controls/

### AI Mode継続監視（A、GROWgle・懸賞補助）
記事19。Google公式ヘルプはAI Mode対応国・言語、18歳以上、個人アカウントと履歴ONを条件に価格、イベント等の継続監視・通知を案内。GROWgle式探索、黒板、既存懸賞台帳の代替ではなく独立した補助検出器。一次資料照合と重複管理は引き続き必要。監視頻度・精度は実測なし。
https://support.google.com/websearch/answer/18808852?hl=ja

### Gemini agent / Tasks（A、競合調査）
記事16。旧来のTasksは日本でも無料展開と案内。一方、最新の統合Agentタブの初期提供は米・加・豪・韓で、日本はまだ対象と確認できない。Gemini Liveの追加機能は対応地域と言語に順次展開。Dot/Museと重複するが、Googleサービス連携に優位性があり得る。個人情報、外部操作、履歴と接続権限を確認。
https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/
https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/

### Google AI Studio（A、既存候補の補足）
記事29。Web/Androidネイティブを対象とする開発環境。Firebase連携、ブラウザ内Androidエミュレーター、対象新規利用者のWebアプリ最初の2件の無償デプロイを公式案内で確認。iOSネイティブ開発が可能という主張ではない。既存AI Studio運用ガイドと照合し、必要時に新規ダミーアプリで検証。
https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-studio-io-2026/

## 結論・最小検証
1. Antigravityで無料アカウントのRemote Agentの可用性・利用枠・承認設定を確認し、秘密なしの短いWebアプリで差分・iPhone操作・停止後継続を比較（実行は別途承認）。
2. Vidsの無償期間・残数と利用規約を本人アカウントで確認（2027/1/31期限）。品位・権利・ウォーターマークを確認する。
3. Chrome Skills、Docs MCPとSkills、File Slicingは同じ小課題を使い、正答率・実測トークン・修正回数・時間を比較。既存Harnessの安全境界は維持する。
4. その他の生活・教育・写真・地図・検索機能は公式総集編を索引として参照。利用地域・機種・料金は各項目で再確認。今回の優先8項目以外は詳細検証未実施。
今回、アカウント接続、インストール、API実行、購入、試作、Work/Codex利用、GitHubおよびAirtableへの書き込みなし。
