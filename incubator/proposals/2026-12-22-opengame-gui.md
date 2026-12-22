# OpenGame Game UI Database — AI向けゲームUI参考セット

評価日：2026-12-22 JST
Source: Human-submitted
評価基準: research-dedup 2026-12-19.1（2e1f6d664b91）
一次評価：A+（ChatGPT、ゲームUIの設計・統一に関連）
二次評価：A
Evidence: CONFIRMED（公式掲載・仕様・ライセンス）、UNVERIFIED（実接続・制作効果）
Decision: CANDIDATE
Dedup: UNCONFIRMED

## 一次資料
- https://opengame.io/gui
- https://github.com/opengamehq/game-ui-database
- https://github.com/opengamehq/game-ui-database/blob/main/LICENSE.md
- https://opengame.io/gui/for/mcp-server

公式記載は15,112画面、1,574セット・動画、29画面種別。画像はNano Banana 2、動画はVeo 3.1 Fastによる生成物で、実在ゲームの実画面・プレイ映像ではない。1セット5〜15画面、同一デザインでタイトル、HUD、設定等を比較可能。動画は6秒。制作済みUIコードの提供ではない。

公開APIとRemote MCP（https://gui.opengame.io/mcp）は鍵・登録不要と公式説明。APIは1IP毎分300リクエスト制限あり。お気に入りライブラリ取得には認証が必要。CLIも用意されるが導入不要。Dotクラウドから公開APIにGETしたところHTTP 403、検索ツールでも直接取得できず、API/MCP/CLI実動作と安定性は未確認。回避・インストールは行わない。

画像・動画・データは独自ライセンスv1.1（2026-12-20）。参考、改変、製品使用は認められるが素材単体や有料素材集等としての販売は禁止。再配布時のライセンス・NOTICE条件、元ゲームの知財と非侵害保証なしに注意。コード部分のMITとは別。原作のロゴ・キャラクターなどは転載せず、配置や配色の発想を参考に独自制作する。

## 重複・差分
development a4c03ec の800パス・Proposal202件のファイル名、判断台帳、関連5提案（Game UI Database、MotionSites、frontend UI motion toolkit、Game Feel Toybox、Astra 3D Studio）、Airtable Harness Inboxの名称・URL・要約を確認。同一サービスの記録は見つからないが、全本文と未同期草稿は未確認。
既存 2026-12-18-game-ui-database.md（gameuidatabase.com）は実ゲームの観察に優れる。OpenGameは生成されたセットによる統一感と機械検索が別の価値。MotionSitesはWeb演出、Game Feel Toyboxは演出比較、Astra 3D Studioは描画比較で役割が異なる。

## 最小検証（未実施）
『宵の泊地』でファンタジーUI https://opengame.io/gui/style/fantasy を参考に、タイトル・案内・終了画面を一つの様式で統一する案を制作。現在のUIと同じ画面サイズで比較し、iPhoneで文字可読性、タップ領域、世界観の統一、修正工数を確認する。最初はWebの目視と参照URLだけで十分。定期的な検索の必要が生じ、公開APIの接続確認後に読み取り限定MCPを別途検討。非公開プロジェクト情報は検索に送らない。実装や作品公開は別判断。

Recall: OpenGame GUI, opengamehq/game-ui-database, game UI, HUD, menu, reference set, MCP, 宵の泊地
Implementation: NOT IMPLEMENTED
Installation: NONE
