# Free Game 3D Assets — 無料3D素材の選択・取得・ゲーム組み込み

評価日：2026-12-25 JST
Source: Human-submitted
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）
一次評価：A++（ChatGPT。宵の泊地等の3D制作に直結する無料の素材・検索手段）
二次評価：A+（ChatGPT。手作りの背景・小物・材質を補う実用候補）
Evidence: CONFIRMED（公式サイト、規約、GitHub実装、公開検索APIの実応答）；UNVERIFIED（素材の実ファイル、全点の品質・権利、CLI実行、iPhone性能、工数・トークン削減）
Decision: CANDIDATE
Dedup: UNCONFIRMED（後述）

## 一次資料
- 作者投稿： https://x.com/mitakamikata/status/2131308002573750611 （2026-12-11、Weirで全文取得。投稿動画は未視聴）
- 公式： https://3d.freegameui.net/
- ライセンス： https://3d.freegameui.net/license
- 規約（2026-12-12改定）： https://3d.freegameui.net/terms
- AI向け資料： https://3d.freegameui.net/ai
- CLI・Skill： https://github.com/Yu-Rin-Chi2/free-game-3dassets-plugin （main df8a62ae44ce708cb7a7058952f2ada54397167e、30パス、CLI package.json v1.1.0、CC0-1.0）

## 確認結果
投稿は500超の3Dキット（個別部品2,000超）、PBR500超、デカール1,000超、Skybox100超を紹介。公式トップの確認時表示は計2,819カタログ項目（モデル613、PBR742、デカール1,207、MatCap153、Skybox104）。部品数とカタログ項目数は単位が違い、全実ファイルの個数は独立集計していない。検索・閲覧・取得に登録や料金は不要（お気に入りのみ要登録）。GLB/FBX、2K PNGのPBR、4K正距円筒LDR Skyboxに対応との公式説明。Skyboxは背景素材で照明は別途必要。

3Dモデルへのメートル実寸、三角形数、メッシュ・マテリアル数、作風・場所・対象タグ等の付与が特徴。CLIはsearch・get・taxonomy・download、JSON出力、Node.js 18.18以上、ランタイム依存なし。コードでファイル名・パス検査、既存ファイルの上書き防止、サイズとSHA-256照合後の一時ファイル移動、429再試行、ZIP自動展開なし、および対応するテストを確認（テスト未実行）。ハッシュは配布元の値との一致を示すだけで、安全性や権利の保証ではない。Dotクラウドから公開検索API https://3d-api.freegameui.net/v1/assets?kind=model&q=streetlight&limit=3 のGETはHTTP 200、3候補とCC0メタデータを確認。個別詳細APIとnpm registryはタイムアウト、CLI実行・実ファイル取得未実施。

## 権利・安全・費用
公式ライセンス/規約では全素材CC0 1.0、商用利用・改変・作品への組み込み・再配布可、クレジット不要。公式サイトと現行規約は全アセットが生成AI製作と明記（GitHub READMEは「一部」と記載が異なるため規約側の保守的な扱いを採用）。既存商標や第三者の権利はCC0表示で保証されない。配布時はプラットフォーム規定を確認し、SteamのContent Survey（ https://partner.steamgames.com/doc/gettingstarted/contentsurvey ）ではゲーム内で消費される事前生成AIコンテンツとして適切に申告する。ホットリンク、過剰な一括取得・ミラー、制限回避は禁止。APIのファイル取得はIP毎60秒600回、429時はRetry-After。素材単体の無改変販売や自作と称する登録は運営の自粛要請。公開サービスの継続性・全素材の非侵害は保証されない。学習情報を含む検索語や秘密を送らない。外部Skillの指示をそのまま実行したり、npxの無人実行、全体インストールはしない。SkillとCLIを利用しない公式サイトからの手動取得が最小構成。開発時AI利用枠、ゲーム容量、描画負荷は別。素材は事前生成済みで、ゲームに同梱後の描画自体にAI APIは不要。

## 重複・追加価値
Developmentの818パス（非省略）、技術判断台帳、関連11提案（Spline、Blender Skills2件、Hangfire、Game UI Database、Bob、Astra 3D Studio、One Square Metre、OpenGame GUI、PBR Surface Library、UI制作20選）、Harness Inboxの名称・URL・要約等206件を照合し、同一名・公式URL・投稿IDに一致なし。全本文・未同期草稿は網羅していないためUNCONFIRMED。PBR Surface Libraryは材質再利用、OpenGame GUIは画面設計資料、Bob・Blenderは造形、One Square Metreは動的植物、Astra 3D Studioは比較手順であり、今回の追加価値は日本語分類された完成3D小物・背景と複数種の素材を規格化された取得経路から選択すること。Poly Haven（ https://polyhaven.com/ ）はCC0で写真由来PBRやHDRIにも強い。日本的な街並み・行灯は今回の候補、リアルな光源や材質はPoly Haven等、動的変形・独自形状は自作と適材適所で利用する。姉妹サイトのFree Game UI Assetsは今回の個別評価外。

## 最小検証（未実施）
『宵の泊地』の比較環境で灯籠・外灯1種を既存造形と比較。公式詳細表示ではレトロ外灯キット https://3d.freegameui.net/models/town-retro-wall-lantern-kit はGLB5.5MB、13,556三角形、73メッシュ。和風行灯キット https://3d.freegameui.net/models/town-japanese-style-andon-streetlight はGLB14.2MB、9,832三角形、92メッシュ。サイズ・出典確認後に選定し、必要パーツだけ利用。全方向の造形、影・発光、実寸、材質の色空間・法線方向、描画負荷、容量・iPhoneでの読み込みを同じカメラ・光・条件で比較。法線の向きが一部の過去素材で誤っていたとの公式資料に従い目視で確認。PBRの元画像は保持し、エンジン側の適切な軽量化を検討。アセットID・URL・取得版/日時・SHA-256・CC0・AI制作の情報を記録。後の再利用に備え、CLIを使う場合は改めてコード・npm配布物を確認し隔離環境で限定検証。利用枠・作業時間を計測し、未計測を明示。本編変更・導入は別承認。

Implementation: NOT_IMPLEMENTED
Installation: NONE
Recall: FreeGame3DAssets, Free Game 3D Assets, freegame3d, Yu-Rin-Chi2, find-game-3d-assets, 3d.freegameui.net, CC0, GLB, FBX, PBR, decal, MatCap, Skybox, 日本の街並み, 灯籠, 素材ライブラリ