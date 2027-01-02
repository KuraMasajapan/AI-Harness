# Technology Decisions — AI-Harness

AI-Harness環境における外部技術の評価履歴。**REJECTは当環境での不採用**を意味し、技術・サービス全般の否定ではない。詳細な不採用レポートは残さず、再調査時の重複検知に必要な最小限の根拠のみ記録する。

| 評価日 (JST) | 技術・一次資料 | 判断 | 不採用の決定的根拠 |
| --- | --- | --- | --- |
| 2026-11-10 | **Freebuff** — [公式](https://freebuff.com/) / [投稿](https://x.com/jahooma/status/2119982082227343592) | **REJECT（現行AI-Harnessへの導入）** | [公式の無料枠説明](https://freebuff.com/blog/how-is-freebuff-free)では日本は原則1日5時間分で無制限ではない。[公開利用規約（2026-11-12発効予定）](https://freebuff.com/terms-of-service)は無料推論の外部自動操作・中継を制限。[公開プライバシー文書（同日発効予定）](https://freebuff.com/privacy-policy)にはプロンプト／プロジェクト情報の広告個別化利用、接続リポジトリの評価を記載。Codex等に対する実測上の優位性も未確認。 |
| 2026-11-11 | **LocalHarness** — [公式](https://pypi.org/project/localharness/) | **REJECT（今回暫定・現行導入のみ）** | TRINITYと機能重複。移行・権限検証コストに見合う優位の実測なし。 |
| 2026-11-11 | **FlashProve** — [公式](https://github.com/anthropics/FlashProve) | **REJECT（今回暫定・現行導入のみ）** | モデル生成元の証明は研究段階で、現行家庭用環境と導入費用が不釣合い。 |
| 2026-11-11 | **Murmury** — [公式](https://github.com/GianlucaBave/murmury) | **REJECT（今回暫定・現行導入のみ）** | Mac会議補助の用途に偏り、現行AI-Harnessの開発要件と直結しない。 |

再評価は、規約・データ処理条件の変更や、隔離環境での明確な性能優位が確認された場合に限る。

## HOLD — 保留技術

| 評価日 | 技術・一次資料 | 判断 | 根拠・再評価条件 |
|---|---|---|---|
| 2026-12-03 | Granim.js — https://github.com/sarcadass/granim.js | HOLD（一次A・二次B） | MITライセンス、README、package.json確認済み。バージョン2.0.0。取得した最終pushは2022-12-06。単純なグラデーション用途ではCSSで代替可能。画像合成や状態連動表現について具体的な需要が発生し、CSSより明確な優位性が確認された場合に再評価する。無料利用可能。性能未実測。Human直接提供。Grok評価なし。 |
| 2026-12-03 | Claude Auto-connect — https://support.claude.com/en/articles/15537633-auto-connect-your-organization-s-apps-to-claude / Airtable recgtVrHh8UgVg2H6 | HOLD（一次A・二次B） | Grok：MEDIUM / CONFIRMED / ABSORB・EXPERIMENT。ChatGPT：CONFIRMED。Team/Enterprise向けの集中認証、ID-JAG、IdP管理を公式資料とSupabase・ClickUp資料で確認。個人向け無料運用には不適合。Claude-issued方式は接続先独自の認証条件やMFAを強制しないため権限の過剰付与に注意。既存の個別OAuth、Nango、Access管理と比較し、組織向け認証の具体的需要が発生した場合に模擬ユーザーで権限取消・最小権限・誤認証拒否を検証する。実装未承認。受信2026-12-03 17:42 JST。 |

### 2026-12-04 — Glassy Dashboard V43

- Source: https://www.instagram.com/reel/DgKm0dVT8Km/
- Author: Arastoo (@code.xr)
- Published: 2026-11-25
- Intake: Human-submitted
- Dedup: UNCONFIRMED
- Stage 1: B
- Stage 2: B
- Evidence: SINGLE REPORT
- Decision: HOLD

React.js / CSS3 / HTML5を用いたグラスモーフィズム系ダッシュボードのデザイン事例。投稿本文は取得済みだが、動画、実装コード、ライセンス、価格、描画性能は未確認。

developmentのファイルツリー、関連Proposal、技術判断台帳、Airtable検索では同一案件を確認できなかった。ただし過去の未保存評価および全ファイル本文の網羅的照合は未完了。

既存のGlisse（2026-12-02、A+ / CANDIDATE）と用途が重複する。独自技術としての追加価値は未確認のため、デザイン参考資料として保持する。

再評価条件：ソースコードと利用条件が確認でき、既存候補にない有用な実装が判明した場合。

Implementation: NOT IMPLEMENTED
Installation: NONE

### 2026-12-11 — Footer Design

- Source: https://footer.design/
- Intake: Human-submitted
- Stage 1: A
- Stage 2: B
- Evidence: CONFIRMED
- Dedup: UNCONFIRMED
- Decision: HOLD

公開フッターデザイン事例集。無料閲覧可能。用途が限定的で既存デザイン参照手段と重なるため独立導入は保留する。作品の複製・素材再利用には権利確認が必要。具体的なフッター改善案件が生じた場合に再評価する。

### 2026-12-11 — MotionSites Studio

- Source: https://studio.motionsites.ai/
- Pricing: https://studio.motionsites.ai/pricing
- Intake: Human-submitted
- Stage 1: A
- Stage 2: B
- Evidence: CONFIRMED
- Dedup: UNCONFIRMED
- Decision: HOLD

AIによるWebデザイン編集・コード出力サービス。有料プランがあり、既存Codex開発環境との重複が大きい。正確な無料枠、コード品質、データ処理条件は未確認。既存手順より明確な制作時間短縮が期待できる具体的案件で再評価する。

Implementation: NOT_IMPLEMENTED
Installation: NONE

## 2026-12-14 — OpenArt

公式：https://openart.ai/ja
MCP：https://openart.ai/ja/mcp/
接続先：https://mcp.openart.ai/mcp
料金：https://openart.ai/pricing
規約：https://openart.ai/terms/
プライバシー：https://openart.ai/privacy/
ヘルプ：https://openart.ai/help/
利用者報告：https://www.trustpilot.com/review/openart.ai

Source: Human-submitted
一次評価：A+
二次評価：A
Evidence: CONFIRMED（公式機能） / MULTIPLE REPORTS（課金・返金関連）
Dedup: UNCONFIRMED
Decision: HOLD

画像・動画・音声・一貫性のあるキャラクター・3Dワールド生成を集約したクラウドサービス。公式MCP・CLIとCodex等への連携資料を確認。公開REST APIは未提供。

新規40クレジット。継続無料枠は未確認。MCPはStarter以上（月額14ドルから）、商用利用はPlus以上（月額34ドルから）。取得時の公式表示価格であり変動可能。月間クレジットの繰越なし。

公式ヘルプは生成物の初期非公開と自社モデル学習への不使用を明記。利用規約にはユーザーコンテンツのサービス運営等に関する広範な利用許諾条項がある。第三者モデル提供元の処理条件は未検証。悪意の明確な証拠は確認できない。

Reddit、Trustpilot、BBBにクレジット消費、返金、自動更新に関する複数の苦情あり。個々の報告は独立実証されていない。

既存ChatGPT画像生成との重複、追加課金、商用利用条件を理由にHOLD。動画制作、キャラクター一貫性、MCP経由の素材制作に具体的な需要が発生した場合に再評価する。

developmentファイルツリー、技術判断台帳、Airtable名称・URLを検索。同一保存記録は未発見だが全本文照合は未完了。評価方針原文、実機動作、生成品質、通信、安全性監査は未確認。規約・プライバシーの直接取得には制約があり検索結果の本文を使用。

Implementation: NOT IMPLEMENTED
Installation: NONE

## 2026-12-17 — Grok Observer HOLD / 再評価

全件Source: Grok Observer。
一次評価はGrokの元の重要度・証拠・推奨行動を保持する。
developmentツリー、技術判断台帳、Airtable名称・URL、利用可能なGitHub検索を照合。全本文・未保存ドラフトの網羅照合および2026-10-13評価方針原文は未確認。LocalHarness以外のDedupはUNCONFIRMED。

- Freefall — https://github.com/walidboulanouar/freefall
  Inbox: rec7exoT1dOppyeK5、観測12-16 JST。
  Grok HIGH / CONFIRMED / EXPERIMENT。二次A / CONFIRMED / HOLD。
  MIT。ローカル・クラウドモデル、音声・画面操作、MCPを公式READMEで確認。Apple Silicon向けMac版、Windows/Linuxプレビュー。未署名の配布物と広い画面・入力権限を考慮し保留。Windows安定版と隔離試験で再評価する。

- OpenClaw Enterprise — https://github.com/openclaw/openclaw-enterprise
  Inbox: recQxBnxIHZZfASBg、観測12-16 JST。
  Grok MEDIUM / CONFIRMED / ABSORB。二次B / CONFIRMED / HOLD。
  Kubernetes基盤のエージェント管理をREADMEで確認。個人運用では構成・保守負担が大きい。複数利用者の管理や分離が必要になれば再評価する。

- LocalHarness — https://github.com/ahwurm/localharness
  Inbox: recYzfxINkntmnIB1、観測12-16 JST。
  Grok HIGH / CONFIRMED / EXPERIMENT。二次B / CONFIRMED / HOLD。
  Dedup: UPDATED。2026-11-11のREJECTは当時の導入判断として保持。
  現行READMEとSECURITY.mdでモバイル、Discord、記憶、権限制御等を確認。一部外部プラグインは承認ゲート外で実行され、OS隔離を保証しない。Hermesとの比較で明確な優位性が確認されれば再評価する。旧版からの全変更履歴は未照合。

- 自己改善型AIの誤学習
  正規投稿：https://x.com/elvismei627/status/2132033057058087156
  Inbox: rec6r0YInlPgPL188、観測12-13 JST。
  Grok MEDIUM / SINGLE REPORT / EXPERIMENT・review。二次A / SINGLE REPORT / HOLD。
  Weirで正規投稿本文を確認。信頼できるテストと独立評価なしのSkill自動生成は誤りの固定化につながり得る。既存LESSON・Human承認方針と重複。自動Skill昇格を検証する段階で再評価する。

- AWS NeptuneMemory — https://github.com/aws/neptune-memory
  公式発表：https://aws.amazon.com/about-aws/whats-new/2026/12/neptunememory-amazon-neptune/
  Inbox: recrixmIv9eHN2sga、観測12-13 JST。
  Grok HIGH / CONFIRMED / EXPERIMENT。二次B / CONFIRMED / HOLD。
  Neptune Analyticsを用いた共有記憶MCP。公式READMEの最小グラフ稼働費目安は0.48ドル/時。S3、Bedrock等への依存もあり、無料・ローカル優先方針に合わない。料金と組織的利用需要が変化すれば再評価する。

- Omarchy Local AI — https://github.com/omacom/omarchy-local-ai
  Inbox: reclsWTGXjDA65gnH、観測12-12 JST。過去関連Inbox: rec0Z587ujQIQXcFH。
  Grok MEDIUM / CONFIRMED / EXPERIMENT。二次A / CONFIRMED / HOLD。
  ハードウェア別モデル設定、計測記録、固定イメージ、制限付きPodman実行をREADMEで確認。Arch Linux系の運用を前提とし、現環境での直接導入は保留。PC構成確定後、モデル選定用資料として再評価する。

- Antigravity CLI 1.5.29 — https://x.com/han8jrp/status/2131308478786568574
  公式：https://antigravity.google/docs/changelog/
  Inbox: recoX8DJQtNyczntU、観測12-11 JST。
  Grok MEDIUM / MULTIPLE REPORTS / EXPERIMENT。二次B / SINGLE REPORT（当該修正） / HOLD。
  Weirで認証待ちを親エージェントへ通知するとの投稿を確認。公式更新履歴でバージョンは確認したが、当該修正詳細は確認できなかった。MCP認証待ち問題の実地再現時に再評価する。

- UI Harness — https://github.com/browser-use/ui-harness
  Inbox: recdER1czBuNVqbkV、観測12-10 JST。
  Grok HIGH / CONFIRMED / EXPERIMENT。二次B / CONFIRMED / HOLD。
  公式READMEでGo、MIT、ログイン済みChrome、Macネイティブ操作、認証UI対応を確認。Mac中心、機密画面・ブラウザ権限のリスク、既存操作機能との重複が理由。専用隔離環境が必要になる場合に再評価する。

- Kairn — https://github.com/primeline-ai/kairn
  旧URL：https://github.com/kairn-ai/kairn
  Inbox: recin4Cn5l9eJKZcg、観測12-10 JST。
  Grok MEDIUM / CONFIRMED / EXPERIMENT。二次A / CONFIRMED / HOLD。
  旧URLの移転応答と現公式READMEを確認。SQLite/FTS5、段階的読み込み、22 MCPツール、経験の減衰と自動昇格を備えるpre-1.0の記憶基盤。既存統治型記憶設計と重複し、自動昇格とHuman承認の整合性が未検証。記憶候補の比較試験時に再評価する。

Implementation: NOT IMPLEMENTED
Installation: NONE
保存は導入、課金、外部接続、Core/TRINITY変更を承認しない。

## 2026-12-17 — 叠号（Multi-Agent Account Manager）

投稿：https://x.com/jonnyhlkw/status/2133064583007101003
GitHub：https://github.com/ldjx7/multi-agent-account-manager
Release：https://github.com/ldjx7/multi-agent-account-manager/releases/tag/v0.9.0
規約：https://openai.com/ja-JP/policies/terms-of-use/

Source: Human-submitted
一次評価：A++
二次評価：A+
Evidence: CONFIRMED（公開機能・部分的なコード検証）
Dedup: UNCONFIRMED
Decision: HOLD

Tauri 2を使用したApache-2.0のマルチAI連携アプリ。Muse、ChatGPT Dot、Hark、Cue、小豆、外部API・CLIを統合し、グループチャット、タスク分担、結果統合、共有Markdownノート、PC遠隔操作、暗号化同期、双方向MCP連携を提供する。

Weirで投稿本文を取得。公式README、Release v0.9.0、ファイルツリー、グループチャット制御、OAuth、Cookie処理、MCP、ブラウザ拡張権限、ビルド設定の関連コードを確認。実動作は未検証。

Windows、macOS、Android、iOSに対応。iOSは17.0以上と自己署名が必要。公開コミュニティ版は無料。

Muse・Mr.Dots間の連携、Crosswalkの代替研究、TRINITYのエージェント連携への応用価値が高い。

非公開通信プロトコルへの依存、認証情報の取り扱い、未署名バイナリ、権限自動承認、ブラウザ拡張の広範なアクセス権限をリスクとして確認。公式配布版には非公開Pro拡張が含まれる可能性がある。悪意の明確な証拠は未発見だが、包括的な安全性監査は未実施。利用制限回避を目的とする運用は採用しない。

developmentファイルツリー、技術判断台帳、GitHubコード検索、Airtable名称・URL検索を実施。同一保存記録は検索範囲内で未発見。既存Crosswalk Proposalとの機能重複を確認。全本文・未保存ドラフトの網羅照合および2026-10-13評価方針原文の確認は未完了。

公開版の認証処理、通信先、依存関係、安全性およびサービス利用規約との整合性を確認できた段階で再評価する。初回は実アカウントを接続しない静的コード調査を優先する。

Implementation: NOT IMPLEMENTED
Installation: NONE

保存は導入・アカウント接続・課金・インストール・Core/TRINITY変更を承認するものではない。

## 2026-12-19 — BotArk

Source: Human-submitted
一次評価：A++
二次評価：A+
Evidence: CONFIRMED（公開仕様・部分的コード確認）
Dedup: UNCONFIRMED
Decision: HOLD

投稿：
https://x.com/dldx028/status/2133910170120126696

公式：
https://github.com/qybaihe/botark
https://github.com/qybaihe/botark/releases/tag/v0.22.0

MITライセンスのElectron製マルチAI統合環境。
Muse、ChatGPT Dot、Grok、Hermes等を統合。
自動メンションによる共同作業ルーム、
ローカルMCP、Slack連携、スマホ遠隔承認を提供。

叠号、Crosswalk、既存Slack連携と機能重複。
Hermes直接対応、共同作業の制御、
スマホ承認機能に追加の研究価値を認める。

認証情報の取り扱い、非公式通信方式への依存、
サービス利用規約との整合性、
配布物の安全性、PC停止時の動作が未確認。

本アカウントへの接続は保留。
認証方式・外部通信・依存関係・権限境界の
静的検証後に再評価する。

共同作業ルームの設計はAI-Harness及び
TRINITYの将来設計における参照候補とする。

Implementation: NOT IMPLEMENTED
Installation: NONE

## 2026-12-04 — Qwen4-35B-A3B

保存日：2026-12-19 JST（当時の評価履歴と受信記録から再構成した要約）
Source: Grok / Harness Inbox rectnBq1BDSiJamce
出典：https://huggingface.co/Qwen/Qwen4-35B-A3B
Grok原評価：HIGH / CONFIRMED / EXPERIMENT
当時の評価記録：一次 A+、二次 B
Evidence: CONFIRMED（モデル公開仕様）
Decision: HOLD

ローカルAI候補。推論で活性化するパラメータ数だけではモデル全体のメモリ要件を判断できない。検討中のRTX 3060 12GB単体での運用には制約があり、CPU・RAMへの分散時の速度も未確認。小型モデルを優先し、手元の構成に合う量子化版のメモリ消費・応答速度と実行コードの安全性を確認できた時点で再評価する。

Implementation: NOT IMPLEMENTED
Installation: NONE

## 2026-12-21 — Grok Observer HOLD

Source: Grok Observer / Harness Inbox。観測日はJST。Grok原評価と二次評価は別。research-dedup 2026-12-19.1（blob 2e1f6d664b91）。developmentの提案・調査Markdown 202件と判断台帳を照合。未保存の草稿、実機動作は未確認。直近の観測12-17〜12-21の9件を評価（候補3件は個別Proposal）。過去の空欄147件は未照合で、連続した全期間の評価済みとは扱わない。

- MolmoWeb2 / Ollama v0.40.24 — https://github.com/ollama/ollama/releases/tag/v0.40.24
  recNwcR1mMPAEHFwd、12-18。Grok HIGH / CONFIRMED / EXPERIMENT（ローカル操作）。二次 A / CONFIRMED（モデル・拡張対応） / HOLD。Obscuraとは別の画像ベース操作だが、GPUなしWindowsの速度・成功率は未確認。まず既存ブラウザ・定型APIを優先。対象PCで架空の読み取り課題を比較できる段階で再評価。
- Ollama v0.40.23 — https://github.com/ollama/ollama/releases/tag/v0.40.23
  recIgHMD5lWTi3Py4、12-17。Grok MEDIUM / CONFIRMED / EXPERIMENT（ローカル推論）。二次 B / CONFIRMED（変更内容） / HOLD。Metal最適化はApple Silicon向け、+15%は公式リリースで未確認。既存Qwen4判断を維持し、Windowsでの小型モデル比較が必要になれば再評価する。
- Deem-4B — https://huggingface.co/eschatialabs/Deem-4B
  recTdH8sdZtdejGQm、12-21。Grok MEDIUM / SINGLE REPORT / EXPERIMENT（ローカル判定）。二次 B / CONFIRMED（モデル配布）・UNVERIFIED（Auto-mode運用） / HOLD。元投稿 https://x.com/surlymochan/status/2134281732689924323 の本文、低信頼時の振り分け、日本語精度は未確認。固定ルールと人の承認を優先し、曖昧な日本語の判定を補助させる具体的需要が出た時に再評価する。
- uai — https://github.com/all-uncensored-ai/all-uncensored-ai
  recsxmVyU1yMKXz6n、12-19。Grok MEDIUM / CONFIRMED / EXPERIMENT（機器に合う設定）。二次 B / CONFIRMED（公開機能） / HOLD。ハードウェア判定・コンテキスト調整は確認、Windows CPUでの精度と速度は未確認。Ollama手動設定とllmfitで代替し、PC構成確定後に手動設定で困る場合だけ再評価する。
- Humanbound — https://www.humanbound.ai/docs/cli/local-engine
  rec6PEqWTV9ZTaoiq、12-19。Grok MEDIUM / CONFIRMED / EXPERIMENT（オフライン防御評価）。二次 B / CONFIRMED（公開機能） / HOLD。Ollama利用のローカル防御評価を文書確認。Apple M2での速度は開発元測定でWindows CPUや検出精度に外挿しない。ダミーツールの既存回帰テストで不足する指標が出たら再評価する。
- Codex共有枠の異常報告 — https://github.com/openai/codex/issues/68496
  recnWfnl0wy4dX2bb、12-17。Grok HIGH / MULTIPLE REPORTS / EXPERIMENT・Human review（利用枠と作業中断）。二次 A / CONFIRMED（共有枠）・MULTIPLE REPORTS（個別異常） / HOLD。公式 https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan 。既存Astra更新記録と制度説明は重複するが、異常の共通原因やBOSSの枠切れとの関係は未確認。進捗を小分け保存し、同条件で利用画面の前後差を再現できた時に再評価する。

Implementation: NOT IMPLEMENTED
Installation: NONE

## 2026-12-22 — Naive（Naïve）

- Source: Human-submitted / https://t.co/FNcdaJJSy5 → https://usenaive.ai/
- Research-dedup: 2026-12-19.1（blob 2e1f6d664b91）
- Dedup: UNCONFIRMED。development c666315d の800パス・Proposal202件のファイル名、関連Proposal7件の本文、判断台帳、Harness Inboxの名称・URL・説明を照合し同一記録なし。全本文と未保存草稿は未照合。
- Stage 1: A+（ChatGPT。自律型組織、役割別委任、常駐運用との関連性）
- Stage 2: B（設計参照に価値あり、現環境での導入効果は限定的）
- Evidence: CONFIRMED（公式仕様・料金・公開スターターテンプレート。実行性能・安全性は未検証）
- Decision: HOLD

公式 https://usenaive.ai/docs/hosting/ceo-agent はCEOによる役割別採用、タスクカード割当、実行開始、結果集約と予算設定を説明。MCP・REST・SDK・CLI・ChatGPT掲載アプリに対応するが、PlusのカスタムMCPおよびDotsからの利用、既存Museの起動は未確認（https://usenaive.ai/docs/connect/chatgpt）。公開 https://github.com/usenaive/naive-starter-template はMITのSaaS例であり、ホスト基盤全体のOSS性は未確認。

https://usenaive.ai/docs/platform/pricing の現行記載では無料実行枠なし。Standard $20/月・1,000 credits、Plus $60・3,000、Pro $200・10,000（50 credits=$1）。使用分はクレジットから消費し不足時追加。旧資料の無料クレジット記述とは不一致。ホスト側Autopilotは既定ON、メール・投稿・公開・デプロイ等が事前承認なし。外部エージェント用承認設定とホストチームの設定は別。支出上限が通信・公開を許可する根拠にはならない。https://usenaive.ai/privacy も参照。

TRINITYの人間承認・独立検証、OpenRigのチーム編成、Orcaの遠隔操作、Agent Autoloopの待機再開と重複するが、事業テンプレート・担当者別タスク/コスト管理・実資源の一体化は参考価値あり。現行Dots＋Harnessを置き換えない。無料の比較として既存構成で架空の依頼3件を役割別に割当、承認待ち・コストと完了証跡をカード化する。外部実行が具体的に必要になり、費用・権限設定（Autopilot OFF、最小権限、予算上限）を事前確認でき、合成データだけの隔離検証で既存構成に対する利点を測れる場合に再評価。

Implementation: NOT IMPLEMENTED
Installation: NONE

## 2026-12-22 — Asian Canal Environment（Leartes Studios）

- Source: Human-submitted / https://t.co/lXGta0ssAn → https://assetstore.unity.com/packages/3d/environments/fantasy/asian-canal-environment-267011
- Research-dedup: 2026-12-19.1（2e1f6d664b91）
- Dedup: UNCONFIRMED。development 848ad88 の801パス・Proposal203件のファイル名、判断台帳、関連3提案（Astra 3D Studio、Papercraft、OpenGame GUI）、Harness Inboxの名称・URL・要約を照合し同一記録なし。全本文・未同期草稿は未確認。
- Stage 1: A+（ChatGPT、運河・東洋風街並みの3D制作との関連性）
- Stage 2: B（Unityでの直接利用には魅力、現行ブラウザとAI開発環境では制約が大きい）
- Evidence: CONFIRMED（商品・仕様・規約の記載）、UNVERIFIED（変換・実機性能・以前の販売価格）
- Decision: HOLD

公式商品ページは2026-12-22 JST確認時FREE。過去$87.99と期間は未確認。254の固有メッシュ、52マテリアル、162テクスチャ（1K/2K）、最大4段階のLOD、独自コリジョン、例示マップを掲載。ポリゴン数は約1K〜32Kとの説明。2.6GB、v1.0（2023-11-29）、Unity 2021.3.6、URP/HDRP向け、Built-in非対応。モデル実物・品質・最新Unity互換性は未検証。Godot版 https://leartesstudios.gumroad.com/l/asiancanale も掲載されるが無料・同一許諾とは未確認。

Standard Unity Asset Store EULA／Extension Asset。https://unity.com/legal/as-terms および https://assetstore.unity.com/browse/eula-faq を確認。無料でもOSSではない。通常の非Restrictedアセットは条件付きで他エンジンの製品へ組み込み可能だが単体配布・抽出可能な配布を避ける必要があり、AI/MLへの入力・生成工程利用は明示的許諾なしに行わない。別ストアCosmosも https://cosmos.leartesstudios.com/ai-policy でAI参照・訓練利用を制限しているため無条件の代替経路ではない。

『宵の泊地』はブラウザ・iPhone向け。UnityのShader Graph等は直接転用できるとは限らず、素材変換、軽量化、公開方法・利用許諾の確認が必要。OpenGame GUIはUIの資料、Astra 3D Studioは比較手順であり、今回は実素材。代替は既存の独自制作と https://polyhaven.com/license のCC0素材（石材・木材等、同等の街並みセットは未確認）。Unity主体のプロジェクト、または許諾済み且つ配布条件を満たせる環境ができた場合、搭載候補の橋・灯籠・建物を少数選び手動で導入し、同カメラで見た目・容量・iPhone描画性能を比較する。購入・取得・AIへのアップロード・変換・公開は未実施。

Implementation: NOT IMPLEMENTED
Installation: NONE

## 2026-12-22 — Christmas Giving: The 3D Worlds Unreal Unity Godot Engine Bundle（Leartes Studios／Humble Bundle）

- Source: Human-submitted / https://t.co/hlKJtIuZDh → https://www.humblebundle.com/software/christmas-giving-3d-worlds-software
- Research-dedup: 2026-12-19.1（2e1f6d664b91）
- Dedup: UNCONFIRMED。development 848ad88 の801パス・Proposal203件のファイル名、判断台帳、関連3提案、Harness Inboxの名称・URL・要約を照合し同一記録なし。全本文・未同期草稿は未確認。
- Stage 1: A+（ChatGPT、冬景色とクリスマスの街づくりに関連）
- Stage 2: B（割安だが現行のAI主体・ブラウザ向け制作との制約）
- Evidence: CONFIRMED（販売元の価格表示、内容、ライセンス案内）、UNVERIFIED（実物・変換・実機性能・個別のファイル対応）
- Decision: HOLD

Humble公式は2026-12-22 JST時点で12パック$5、合計MSRP $1,670と表示。キーはCosmosで引換、期限は2028-01-04と表示。販売終了日は公式ページのカウントダウンから確定できず、複数の価格情報サイトでは2027-01-04 19:00 UTC（日本時間1/5 04:00）と掲載。公式の購入画面で再確認する必要あり。全点を全エンジンで使用できるとは限らず、12点中6点は商品名にUnreal Engine／UE5を明記。個別形式は未確認。

用途候補：Christmas Decorations Megapack（装飾）、The Christmas Market（屋台）、Norwegian Winter Island Village Megapack（雪の港・村）。Frozen Norseは販売元ページ https://cosmos.leartesstudios.com/bot/environments/frozen-norse-environment にUnity/Unreal対応と102メッシュを掲載。その他の候補も含め、バンドルの実際の取得形式と権利は未検証。

販売元FAQ https://cosmos.leartesstudios.com/frequently-asked-questions はHumble Bundleの提供素材をStudio Licenseと説明。条件付きで商用製品に組み込めるが、OSSではない。https://cosmos.leartesstudios.com/ai-policy および https://cosmos.leartesstudios.com/legal/digital-asset-licensing-contract のAI入力・訓練・素材単体再配布制限に注意。AI補助による技術的処理と、生成AIへの素材参照入力は別扱い。Studio LicenseでAIへの素材入力が許諾されるとは判断しない。

Asian Canal Environmentと共通する制約は、AIへの入力の可否・ブラウザ向け変換・モバイル性能・公開時の素材配布条件。『宵の泊地』では現行の独自制作・CC0素材を優先し、将来の人手主体のUnity/Godot/Unreal開発で必要になった場合に再評価する。セール期限だけを理由に購入しない。許諾・形式・容量を確認できた場合に少数モデルでA/B比較。購入、キー取得、引換、変換、AIへの素材入力、公開は未実施。

Implementation: NOT IMPLEMENTED
Installation: NONE

## 2026-12-22 — Zoes（旧 Anywhere）

- Source: Human-submitted / https://zoes.dev/
- Official repo: https://github.com/usezoes/zoes （旧 mingo023/anywhere、mingo023/zoes）
- Research-dedup: 2026-12-19.1（2e1f6d664b91）
- Dedup: UNCONFIRMED。developmentの805パス、技術判断台帳、Orca・Paseoの既存提案、Harness InboxのZoes、zoes.dev、mingo023、Anywhereを照合。同一記録なし。全本文・未同期草稿は未確認。
- Stage 1: A+（ChatGPT、Windows/iPhoneによる複数エージェント開発の関連性）
- Stage 2: B（既存候補との重複が大きく、主環境でのモバイル接続未検証）
- Evidence: CONFIRMED（MIT、リリース、公式機能とコード）、UNVERIFIED（実機・安全性・利用量節約）
- Decision: HOLD

2026-12-22 JST、v0.1.103（534ca84）のWindows x64インストーラおよびZIP、Linux x64、Mac、各OSのpocketd配布を確認。アプリ自体に課金や専用モデルはなく、既存CLI・契約を使用するためCodex利用枠は増えない。14種類のCLI対応（Codex・Claude Code・Hermes等）、作業ツリー別並行作業、差分・PR確認、会話/変更のSSH移送、MCP経由の他エージェントへの分担、CLI、定期実行。pocketd（Go）がログイン時に常駐し画面を閉じても稼働するが、ホスト停止時は実行されずWindows更新時は端末が終了。iPhone版はTestFlight公開β。公式ペアリング手順はMacとTailscaleを前提に記載し、Windows直接接続は未検証。
https://github.com/usezoes/zoes/releases/tag/v0.1.103
https://zoes.dev/docs/install
https://zoes.dev/docs/agents
https://zoes.dev/docs/architecture
https://zoes.dev/docs/iphone
https://zoes.dev/docs/delegation

安全性：Windows配布は公式文書上未署名。Codex起動コードにはAsk（read-only/on-request）、Edits（workspace-write/on-request）、Full（danger-full-access/never）が明示され、Fullを使用しない。Usage表示は既存CLIのアクセストークンでchatgpt.comの利用状況エンドポイントを参照する実装。専用サーバーへの転送と同義ではないがAPI安定性やローカル秘密保護は未検証。MCP分担ツールはCodexでデフォルト承認、親のアクセス権継承、既定同時実行上限6/親・12/ホスト・深さ3（公式）。worktreeはセキュリティ隔離ではなく、分担数の増加は消費枠を増やし得る。通知は運営者の中継サービス経由、通常通知暗号化・Live Activity例外は公式説明であり独立監査未実施。
https://github.com/usezoes/zoes/blob/v0.1.103/packages/pocketd/internal/launch/codex.go
https://github.com/usezoes/zoes/blob/v0.1.103/packages/pocketd/internal/accounts/codex.go

代替：T3 Code（https://t3.codes/）はiOS・Webと既存契約・多エージェント連携、Orca（2026-12-17）、Paseo（2026-12-06）はworktree単位の並列・遠隔管理、公式Codex Remoteは既存Codexのみの遠隔利用の基準。Zoesの実益はログイン常駐、構造化したBoard、SSH上の会話/作業移送およびHermesへのMCP分担という一体構成。Muse本体の外部起動、Dotクラウドの既存タスク制御、モデル利用枠拡大の実証なし。現状T3 Code・Orca・公式Remoteを優先し、WindowsからiPhone接続できることとSSH移送に明確な実益がある場合に再評価。隔離ダミーrepo・無秘密・Ask権限・分担上限1から、安全な拒否、再接続、差分保持、消費枠を比較する。インストール、実機実行、認証・設定変更なし。

Implementation: NOT IMPLEMENTED
Installation: NONE

## 2026-12-23 — ZLI
- Source: Human-submitted / https://github.com/RosMengHeang/ZLI
- Stage 1: A+（並行実装・比較・統合を一画面で行えるため）。Stage 2: B / HOLD。Evidence: CONFIRMED（公式v0.1.29の資料・コード・配布・CI定義；実機未検証）。
- Dedup: UNCONFIRMED。development 811パス（再帰一覧）、技術判断台帳、Paseo・Orca・CC Switch・Mercuryの4提案本文、Harness Inbox 206件を照合し同一候補なし。全本文・未保存草稿は未網羅。
- MIT、Windows/macOS/Linux向け。既存CLI・認証・利用枠を使用し、AI枠は増えない。Git worktree分離、2〜4案Best of N、差分レビュー・統合、ブラウザ、外部サービス連携。worktreeはセキュリティ隔離ではない。Windowsインストーラー未署名。Codexにread-only/on-request、workspace-write/on-request、dangerFullAccess/neverのモードがあり、後者は禁止推奨。zli.jsonで秘密を複製し得る。公式の外部中継は任意・既定OFF、暗号化は作者説明。iPhone配布は公式README上Expo招待テスター限定、PR#267で実機iPhone・実スマホ経由リレー未テストを明記。
- 既存Orca/Paseo/Zoes・公式Codex Remoteと重複。独自の評価価値はBest of N＋レビュー・採択の一体UI。公式Remoteを優先し、署名済み配布または隔離環境での安全確認、一般iPhone利用、並列比較の利得が明確になれば再評価。ダミーrepo・秘密なし・read-only→制限編集・2案同条件で比較し、権限、差分、消費枠を確認する。
- Sources: https://github.com/RosMengHeang/ZLI/releases/tag/v0.1.29 ; https://github.com/RosMengHeang/ZLI/blob/v0.1.29/v2/apps/server/src/providers/CodexProviderAdapter.ts ; https://github.com/RosMengHeang/ZLI/blob/v0.1.29/v2/apps/mobile/README.md ; https://github.com/RosMengHeang/ZLI/pull/267 ; https://github.com/RosMengHeang/ZLI/blob/v0.1.29/v2/apps/web/src/sessions/bestOf.ts 。未インストール・認証/実行なし。

## 2026-12-23 — Topography（Piers Cowburn）
- Source: Human-submitted / https://typo.toys/topography/
- Research-dedup: 2026-12-19.1（2e1f6d664b91）
- Dedup: UNCONFIRMED。development 811パス、技術判断台帳、Astra 3D Studio・Papercraft・One Square Metreの提案本文、Harness InboxのTopography/typo.toys/THREE.Terrain検索で同一候補なし。全本文・未保存草稿は未網羅。
- Stage 1: A+（ChatGPT、ゲーム地形・箱庭制作への応用）。Stage 2: B / HOLD（直接転用）。Evidence: CONFIRMED（公式画面の編集操作・2048px PNG・共有リンク・WebGPU要件）、UNVERIFIED（公開ソース、改変・商用・素材再利用許諾、3D書き出し、描画性能）。
- ブラシによる盛土・掘削、地層・水位・天候・植生・建築を組み合わせる。浮遊島や紙工作風表現は制作参考。クラウドブラウザではWebGPU非対応表示で描画不可、コード取得はHTTP 403。画像出力は標高データ・GLBとは異なる。原作のコード・素材を取得・流用せず、許諾とゲーム用出力の確認後に直接導入を再評価する。
- 代替： https://github.com/IceCreamYou/THREE.Terrain （MIT、標高画像入出力・地形生成/編集・植生配置）および https://github.com/m-w-marker/heightmap-level-generator （MIT、公式READMEは商用出力利用可・CC0テクスチャ、16bit標高・GLB・配置JSONを明記）。いずれも実機未検証。独自最小実証は浮遊島1つ、ブラシで高さ変更、地層段差・水際・地形に沿った植生と衝突判定、同じ視点からの比較、Windows/iPhone性能と再読込時の形状一致を測定。制作時のAI消費は未計測、ゲーム内の描画自体は推論不要の構成を目指す。ASTRA HIGHの試作は別途承認。本編変更・インストール・実装なし。

## 2026-12-23 — 300 Free Resource Websites（Moh4696）
- Source: Human-submitted / https://github.com/Moh4696/300-free-resource-websites
- Research-dedup: 2026-12-19.1（2e1f6d664b91）
- Dedup: UNCONFIRMED。development 811パス、技術判断台帳、2026-12-23 UI制作20選の本文、Harness Inboxの名称・URL・作者検索で同一リストなし。Lucide、SVG Repo、Uiverse、Realtime Colors、WebAIM、Fontshareなど既存評価と部分重複。全本文・未保存草稿は未網羅。
- Stage 1: A+（ChatGPT、開発・デザイン・学習等の無料候補発掘）。Stage 2: B / HOLD（一括導入・転載）。Evidence: CONFIRMED（master aaf4073、JSON300件・19分類、無料225、無料枠73、権利上問題あり2、OSSタグ34は重複集計。公開コードと作者の検査結果）、UNVERIFIED（全リンクの実際の安全性・無料条件・個別許諾・運用環境での効果）。
- 2026-12-06の作者検査は257件ok、43件401/403/429/503等、移動・破損0と報告。200系は安全性の証明ではなく、43件の正常なブラウザ動作も今回未実証。擬似Safari UA、16並列curl、DNS-over-HTTPS・外部readerへのURL転送を含むcheck_links.pyは実行しない。build.pyはREADME/HTML生成、render_images.pyはPlaywrightの画像生成、template.html/docs/index.htmlは外部Google Fonts・favicon取得とlocalStorage、innerHTMLを使用（エスケープ処理あり）。静的確認で主要コードに明白な窃取処理は見つからないが完全な安全監査ではない。根のLICENSEなし・GitHubライセンス情報nullのため、一覧を一括転載または改変配布しない。権利問題の2件（pdfdrive、Sci-Hub）は除外。検査・Webhook・ファイル変換サイトへ秘密/個人情報を入力しない。Webhook.site無料はURL IDを知る人が閲覧でき、urlscan.ioは可視性設定がある。Vercel Hobbyは個人的・非商用用途。
- 参考候補：Squoosh https://github.com/GoogleChromeLabs/squoosh （端末内画像圧縮、利用情報の分析あり）、Responsively https://github.com/responsively-org/responsively-app （AGPL-3.0、画面サイズ比較、実機Safariの代替ではない）、IT-Tools https://github.com/CorentinTh/it-tools （GPL-3.0、自前運用可能）。未導入・未実機検証。既存20選を優先し、未評価の候補を目的別に個別の公式資料・ライセンス・コード・費用で照合。必要時のみダミー入力で最小検証を別途承認。リスト全体の導入価値が確認でき、再配布許諾と安全な取扱いが明確になれば再評価。
- Sources: https://github.com/Moh4696/300-free-resource-websites/blob/aaf4073d79629be8f356879fcbfffde14ec34579/data/tools.json ; https://github.com/Moh4696/300-free-resource-websites/blob/aaf4073d79629be8f356879fcbfffde14ec34579/audit.md ; https://github.com/Moh4696/300-free-resource-websites/blob/aaf4073d79629be8f356879fcbfffde14ec34579/scripts/check_links.py ; https://docs.webhook.site/ ; https://docs.urlscan.io/pages/visibility ; https://vercel.com/pricing 。コード実行・導入・外部への個人情報送信・Airtable変更なし。

## 2026-12-24 — OpenCognit Desktop（ADE）

- Source: Human-submitted / https://opencognit.com/x/
- Official repo: https://github.com/OpenCognit/OpenCognit
- Version: [v0.21.0](https://github.com/OpenCognitOS/opencognit-releases/releases/tag/v0.21.0)（2026-12-21 UTC）
- 評価基準: research-dedup 2026-12-19.1（2e1f6d664b91）
- Stage 1: A+（ChatGPT、複数CLI・Harness・使用量管理への関連性）
- Stage 2: B（既存の遠隔・並列開発と重複、独自の管理画面は有用だが導入の安全性と実益が未実証）
- Evidence: CONFIRMED（公式資料とmainのライセンス・配布実在）／CONFLICTING（Pro料金・更新期間の公式記載）／UNVERIFIED（実機・安全性・節約効果）
- Dedup: UNCONFIRMED。development 811パス、技術判断台帳、Orca/Paseo提案本文、Harness InboxのOpenCognit検索を照合。完全一致なし、全本文・未保存草稿は未網羅。
- Decision: HOLD

Windows/Linux/macOS（Apple Silicon beta）上のローカルADE。既存のCodex、Claude Code、Gemini、Hermes、他のCLI等を並列起動し、タスク分担・承認・Git worktree・レビュー・共有ルール・Graphifyによる依存関係・利用量を管理する。モデルや無料AI枠の提供ではない。無料は同時4エージェント・2プロジェクト、期限なし、モデル契約・利用枠は既存のまま。Proは提示URL/手引きで$49、トップページでは$129→$90のクリスマス表示、規約は12か月更新、販売ページは永久更新と不一致。購入不要、条件は決済前確認必須。デスクトップ版は独自ライセンス・非OSS（main 27パス、README/LICENSEの明記）。旧legacy、CLI・プラグイン・スキルの公開コードは別物。公式Windows配布は約186.6 MB、リリースにSHA256と更新署名情報が存在するが実ファイル及びAuthenticode未検証。

実用上の追加価値：Harnessの指示過多・参照切れ・MCP不一致の点検、グラフによる変更影響の可視化、Codex CLIログのモデル・日・プロジェクト別トークン集計とCSV出力。API価格換算は実請求額とは別、Hermes/Cursorは集計対象外、Dot/ChatGPTクラウドタスクの消費量まで計測できる証拠はない。iPhoneは無料のSafariホーム画面アプリ（Tailscale経由、PCで実行・常駐が必要）、ネイティブApp Store版はない。

安全性：公式はローカル保持・署名更新・シェル実行チェックを説明するが、デスクトップ本体は独立ソース監査不能。Guardrailsの制約として自作スクリプト内部の処理を検査できない、Grok端末フック非対応、Hermes/Kimiのファイル操作に保護漏れ、プロジェクト内.envの読取非制限、通常のプログラム内部の資格情報利用は検出できない旨を明記。自律モード・承認迂回・スキル市場の自動インストールを無効化し、秘密なしの別OSユーザー/VM、読み取り最小権限で検証する。主契約のアカウントや機密repoをいきなり接続しない。

代替：Orca/Paseo/Zoes/ZLI・公式Codex Remote、AI-Harness/TRINITYの独立承認と既存Graphifyを優先。今の環境で導入を急がず、必要になれば無料の隔離環境で同じダミーrepo・Codex CLI 1体について、ログの集計正確性、承認拒否と保護範囲、iPhone接続切断復帰、常駐負荷を比較し、明確な追加価値が出たら再評価する。UIの設計思想のみ活用可能。インストール、接続、認証、実機実行なし。

- Sources: https://opencognit.com/x/ ; https://opencognit.com/ ; https://opencognit.com/docs/en/license/ ; https://opencognit.com/terms/ ; https://github.com/OpenCognit/OpenCognit/blob/main/LICENSE.md ; https://opencognit.com/security/ ; https://opencognit.com/docs/en/guardrails/ ; https://opencognit.com/docs/en/usage/ ; https://opencognit.com/docs/en/harness/ ; https://opencognit.com/app/

## 2026-12-25 — Tinyplanet（lasseastrup）

- Source: Human-submitted / https://t.co/n4KOrGTPlB / https://github.com/lasseastrup/Tinyplanet
- 評価基準: research-dedup 2026-12-19.1（2e1f6d664b91）
- Stage 1: A+（ChatGPT、ブラウザ3D世界の生成・ゲームへの応用）。Stage 2: A / HOLD（技術参考は有用、直接導入は保留）。
- Evidence: CONFIRMED（mainの公開コード、package.json 0.1.0、公式デモ2ページのHTTP 200、操作・GLB出力コード）。UNVERIFIED（実機描画・性能、出力素材とコードの再利用許諾）。
- Dedup: UNCONFIRMED。development 814パス、技術判断台帳、One Square Metre/Astra 3D Studio本文、Harness InboxのTinyplanet/lasseastrup検索で同一記録なし。全本文・未保存草稿は未網羅。

惑星編集 https://lasseastrup.github.io/Tinyplanet/ （ドラッグ回転・スクロール拡大、Rでランダム生成）、飛行ゲーム https://lasseastrup.github.io/Tinyplanet/game.html （WASD/矢印操縦、Shift加速、Space攻撃、Nで新世界、HでHUD非表示、Mでミュート、タッチ/ゲームパッド対応）。TypeScript/Three.jsのシード付き手続き生成で、球状地形、気候、植生・集落、海・雲・照明を一体化。GLBは地形、海、植生・建物・雲などのインスタンスを出力できるが、大気と層状雲等のシェーダーは含まない。対応エンジンの拡張互換性は要検証。生成・描画時にAI推論を要求する構成ではない。Topographyは地形編集参考、One Square Metreは植生表現、Astra 3D Studioは同条件比較であり、球状世界生成・飛行は追加価値。現行mainの再帰ツリーにライセンスファイルなし、GitHub license=null。READMEのゲーム用出力案内だけで商用・改変・再配布許諾を断定しない。権利を確認できるまでは公式デモ・設計参考に限定。再評価条件：作者の許諾確認後、1惑星のGLB読み込み、植生・海・陰影の差、PC/iPhoneの描画性能を確認。未インストール・未試作・トークン未計測・Airtable変更なし。

## 2026-12-25 — AetherHub（GPUオーケストレーション／Muse連携）

- Source: Human-submitted / https://github.com/mingzi206-gh/AetherHub / https://pypi.org/project/aetherhub/
- Version: main 8df2924e391e（2026-12-24 UTC）、pyproject.toml v0.2.5（Beta、Python 3.11+、Colab公式CLIは3.12+）
- 評価基準: research-dedup 2026-12-19.1（2e1f6d664b91）
- Stage 1: A++（ChatGPT、GPU購入・低固定費運用・Muse連携に直結）。Stage 2: A+（統合機能・選択肢は魅力的、実環境の適合未検証）。Decision: HOLD（現行Museへの導入・認証・無料GPUの外部API化は保留）。
- Evidence: CONFIRMED（GitHubのApache-2.0ライセンス本文、PyPI公開、MCP/認証/クラウドGPU制御コード、ModelScopeの24/192GB掲載とAMD新規対象者への100時間告知、AMD中国のポイント換算、Google/Kaggle公式利用条件）。UNVERIFIED（日本の本人アカウントの資格、即時確保、Museでの連携、全経路の公式許可、安全性、性能、実費）。
- Dedup: UNCONFIRMED。development 814パス・技術判断台帳・Kaggle無料GPU/OLLAMA KVキャッシュ/GPU-Unlock関連本文、Harness InboxのAetherHub/mingzi206/ModelScope/Radeon Cloud検索を照合。同一候補なし、全本文・未保存草稿は未網羅。

### 実際の仕組み
AetherHubはGPUを提供する会社ではなく、手持ちのローカルGPU・SSHサーバー・クラウドGPUにモデルを配置し、OpenAI互換・Anthropic互換の推論APIとローカルstdio MCPで統合管理するOSS。llama.cpp/Strata/vLLM等を選ぶ。画像・動画・音声エンジンにも対応を案内しているが実機は未検証。Muse本体のGPT等が無料になる、既存Museトークン枠が増える、という意味ではない。MCPの起動・読取・停止機能を別モデルへ委譲する構成は検討できるが、BOSSのMuse隔離環境でstdio MCP・Python・ネットワーク・永続プロセスが動作するかは未確認。

### 投稿の5構成を照合
- ModelScope AMD 192GB：公式トップに期間限定無料GPUとして掲載。AMD×ModelScope 2.0告知は適格な新規ADP登録者へのNotebook 100時間付与を明記。既加入者の再取得不可。正確なGPU型番、100時間と192GBの同一割当、日本居住者の申請資格、本人認証、期限・混雑、外部API運用の許諾は使用前に確認。70BのBF16重みは概算140GB、別途KVキャッシュ等が必要で、192GBでも全モデル・性能を保証しない。
- ModelScope NVIDIA 24GB：公式容量掲載確認。A10型番、付与時間、本人認証、AMDとの同時起動可否は未確認。
- AMD Radeon Cloud 48GB：中国サイトの開発者プログラムは1ポイント＝1時間換算、券の30日有効、本人1アカウントを明記。無料・無制限ではなくポイントや待機列の制約あり。48GB構成は公式ドメイン掲載の実習テンプレートでも確認。日本資格・現在の実割当未確認。
- Kaggle T4×2：公式発表・Notebook文書、既存研究と整合。2枚のVRAMは自動で単一大容量にならずモデル分割が必要。無料枠・空きは変動。規約は個人の内部・非商用用途を原則とし、外部推論サーバーの可否は確認できない。AetherHubのKaggleコードには公開トンネルを介したサービスURL取得があり常用非推奨。
- Google Colab T4：無料GPU自体は公式FAQで確認、特定GPU/時間は保証なし。無料枠のNotebook UIを回避するWeb UI中心の利用やリモート制御、全枠での制限回避目的の複数アカウント利用・リモートプロキシ接続は禁止と記載。公式CLIで許可されたNotebook計算を行うのと、外部常駐推論ゲートウェイ化は別。Pro/Pro+/Google AI有料契約の高性能GPUも利用枠・空きに従い、無料化・確実な配分ではない。現在のBOSSの契約・残高を前提にしない。

### セキュリティ・課金
認証を公式OAuth等に移す設計は有益だが、秘密を一切扱わないわけではない。ModelScopeコードはアクセストークンからセッションCookieを得てLinuxの0600ファイルへ保存する。Colab認証はGoogle Drive.fileスコープを追加するコードあり。RadeonのCookieインポート、暗号化資格情報同期、ブラウザ遠隔認証・トンネルの代替経路も残存。SECURITY.mdのloopback・管理者キー・再帰マスキング対策は設計上の対策で完全な監査ではない。MCP課金ガードで明示的に列挙された有料ノードIDはcolab-a100、全GPU・別経路に同等の予算制限が働く保証なし。残高枯渇停止・アイドル解放は実機未検証。uvxもコード・依存を取得して実行するため「インストール不要＝安全」とみなさない。主アカウント、資格情報、個人情報、私有repoを投入せず、認証・登録・課金・規約迂回は行わない。

### 比較・次の検証
既存のKaggle無料GPU研究（A+）やOllama KVキャッシュ量子化（A+）は単体の利用・省メモリが中心。AetherHubの差分は複数GPU・モデルの選択、起動/停止、API共通化。最初はAetherHubなしでModelScope/AMD公式案内から日本の資格・期限・無料残量と用途条件を確認し、認証やGPU起動は別途承認。適格なら公式Notebook内で許可される小型モデル1つの短時間推論、VRAM・待機・生成速度・停止後残高を測定。AetherHubは次段階で秘密なしの隔離環境に固定版を置き、依存・通信先・MCP read-only・支出ゼロ制御を検証し、明確な優位があれば再評価。複数アカウントによる枠の回避、外部プロキシへの迂回、無料枠での禁止されたサーバー化は禁止。未インストール、未認証、未起動、費用・トークン未計測、Airtable変更なし。

### 一次資料
- https://github.com/mingzi206-gh/AetherHub/blob/main/LICENSE
- https://github.com/mingzi206-gh/AetherHub/blob/main/SECURITY.md
- https://github.com/mingzi206-gh/AetherHub/blob/main/mcp_server.py
- https://github.com/mingzi206-gh/AetherHub/blob/main/compute/modelscope.py
- https://github.com/mingzi206-gh/AetherHub/blob/main/compute/colab.py
- https://github.com/mingzi206-gh/AetherHub/blob/main/compute/kaggle.py
- https://www.modelscope.cn/
- https://www.modelscope.cn/posts/437059
- https://developer.amd.com.cn/developer-program-intro
- https://developer.amd.com.cn/radeon/templates/5843/preview
- https://research.google.com/colaboratory/faq.html
- https://github.com/googlecolab/google-colab-cli
- https://www.kaggle.com/docs/notebooks
- https://www.kaggle.com/terms
- https://www.kaggle.com/aup

## 2026-12-25 — Replit Pro holiday promo 2026

- Source: Human-submitted / https://replit.com/holiday-promo-2026
- 評価基準: research-dedup 2026-12-19.1（2e1f6d664b91）
- Stage 1: A+（ChatGPT、iPhone中心のアプリ開発・期間限定無料枠）。Stage 2: B / HOLD（本人環境の対象資格が確認できず、既存環境との重複と継続費用が大きい）。
- Evidence: CONFIRMED（公式特典条件・価格表示・Agent/DB/公開機能）。UNVERIFIED（日本の本人の業務用ドメイン資格、キャンペーン付与クレジット・満了後条件・実機品質）。
- Dedup: UNCONFIRMED。development 814パス、技術判断台帳、Lovable提案本文、Harness InboxのReplit/holiday-promo-2026検索で該当する同一記録なし。全本文・未保存草稿は未網羅。

Replitは自然言語からWeb/モバイルアプリや業務ツールを構築し、コード編集・テスト・認証・DB・GitHub連携・ホスティングをまとめる商用クラウド開発環境。Proは最大15人、並列Agent最大10件、予算設定、クレジット繰越、DB復旧最大28日。公式ホームの通常表示はCore月$20、Pro月$100（年払い換算$90/月）、Proの基準クレジット$100相当。販促で付与されるクレジット・終了時の具体的な扱いは明記なし。AI、公開、DB/ストレージは同じ枠の消費対象で無制限ではない。2026年11月から新規Starter提供終了、適格者のCore3日トライアル案内あり。

特典は対象企業ドメインの業務用メールで2026-12-10〜12-31 23:59 PST（日本時間2027-01-01 16:59）に新規登録し、認証後2か月。個人メール・既存契約に紐づくメールは除外、カード不要、1人1回、譲渡不可、勤務先の規則遵守。勤務先メールを個人目的で使わず、本人資格・無料枠・超過停止・更新条件確認後のみ検討する。申込なし。

既存のLovable、Codex＋ChatGPT Sites、GitHub＋Vercel/Supabaseと重複。独自の利点は一体化された開発・プレビュー・DB付き公開とiOS/Androidアプリの試作。米国での公開ホスティング、権限とデータ保護、試用後の課金・移行が課題。適格かつ費用上限を確認できる場合だけ、個人情報なしの小規模アプリで消費クレジット、GitHub持ち出し、公開停止・データ移行を比較する。導入・登録・課金・実装・Airtable変更なし。

Sources: https://replit.com/holiday-promo-2026 ; https://replit.com/ ; https://docs.replit.com/billing/plans/replit-pro ; https://docs.replit.com/billing/plans/starter-plan ; https://docs.replit.com/billing/ai-billing ; https://docs.replit.com/features/agent/overview ; https://docs.replit.com/learn/projects-and-artifacts/replit-deployments ; https://docs.replit.com/learn/projects-and-artifacts/version-control

## 2026-12-25 — OpenHands × micro1 $100クレジット（12 Days of OpenHands Day11）

- Source: Human-submitted / https://t.co/7afitXbpP9 / https://www.openhands.dev/freetokens
- 評価基準: research-dedup 2026-12-19.1（2e1f6d664b91）
- Stage 1: A+（ChatGPT、開発クレジットとOSSハーネスの実用性）。Stage 2: B / HOLD（特典参加）。OpenHands自体はデータ共有を伴わないローカル運用の参考候補。
- Evidence: CONFIRMED（公式特典、実フォーム、一般プライバシーポリシー、micro1買収発表、MITの公開repoと公式製品仕様）。UNVERIFIED（採択・日本資格、クレジット期限、対象モデル、特典固有の提供データ項目・二次利用・撤回条件・実測性能）。
- Dedup: UNCONFIRMED。development 814パス、技術判断台帳、Harness InboxのOpenHands/freetokens/micro1検索で該当記録なし。全本文・未保存草稿は未網羅。

公式応募は審査制、承認後100ドル分の開発クレジット。公式フォームをブラウザで読取確認：必須はメール、GitHubユーザー名、開発予定の説明、両社ポリシーの確認と3項目のmicro1への提供同意。利用中のagent interaction dataはmicro1のAIモデル学習へ共有される。締切・有効期限・対象国・超過費用は公開画面に明記なし。2026-12-21、micro1はOpenHandsの買収契約を発表。両社はデータ提供と無料トークンの交換を説明し、OSSを独自LLMでデータ共有なしに継続使用する選択肢も明記。

OpenHandsの2026-12-10発効一般プライバシーポリシーは、入力・コード・エージェントのステップ、ツール呼出、結果等を個人情報を含むコンテンツとして挙げ、学習・改善に利用する場合や、匿名化等を施したデータを第三者に共有・ライセンス・販売する場合を明記。削除請求は既に匿名化またはライセンスされたデータには影響しない。特典固有の匿名化・保持期間・撤回・秘密情報除外・提供先範囲は未確認。非公開AI-Harness、家族情報、懸賞台帳、勤務先や顧客データは投入しない。仮に参加を再評価するなら、本人が全条件確認・同意した上で、権利を保有する公開前提のダミーrepo・合成データだけを独立環境で使用。主GitHub・秘密を接続しない。

OpenHandsはMITのOSSハーネス/Agent Canvas、Cloud、Enterprise、Python Software Agent SDKを提供。CLI/ACP経由でCodex等の利用、MCP・Skills・自動化が可能。自己ホスト版はソフト無料、モデル・実行資源は別費用。Teams通常月$500（10席）。Cloudは単一ユーザー向けホスト型で同時会話制限、GitHub等の権限承認が必要。Factory Droid/既存Codex・Dotと実行基盤が重複するが、オープンなSDK/自己ホスト・ACPが差分。特典より、必要時にデータ提供なしの隔離構成を比較する。申込・アカウント接続・同意・実装・課金・Airtable変更なし。

Sources: https://www.openhands.dev/freetokens ; https://www.openhands.dev/privacy ; https://www.micro1.ai/legal/privacy-policy ; https://www.openhands.dev/blog/openhands-joins-micro1 ; https://www.micro1.ai/blog/micro1-acquires-openhands ; https://github.com/OpenHands/OpenHands ; https://docs.openhands.dev/overview/introduction ; https://docs.openhands.dev/openhands/usage/agent-canvas/acp-agents ; https://www.openhands.dev/pricing

## 2026-12-24 — Hello（国産パーソナルAIアシスタント）

- Source: Human-submitted / https://hello.ai/
- 評価基準: research-dedup 2026-12-19.1（2e1f6d664b91）
- Stage 1: A+（既存のMuse・Dotと比較できる生活支援AI）
- Stage 2: A（050電話の発着信・途中交代、グループチャット内の個別AI、MCP連携に具体的な検証価値。料金とデータ取扱いの制約から導入保留）
- Evidence: CONFIRMED（法人情報、運営者発表、App Store掲載、プライバシーポリシーの記載）／UNVERIFIED（実動作、無料枠・通話料金、モデル別性能）
- Dedup: UNCONFIRMED（development技術判断台帳、GitHub既定ブランチのhello.ai検索に一致なし。development全本文・未保存草稿未確認）
- Decision: HOLD

東京都渋谷区の株式会社HelloAI（2026年11月11日設立、法人番号5011001181749）が12月24日に正式提供開始。国内法人による開発・提供は確認、国産基盤モデルや国内完結処理ではない。公式ポリシー3・6章はOpenRouter、Together AI等の外部AI事業者への情報送信と国内外での処理・保存を規定。学習への利用制限と保存制限の設定を説明するが、例外あり。電話は日本の050番号、録音・文字起こし・本人交代。録音は電話事業者に期限を定めず保存され、アカウント削除で直ちには消えない（7章）。グループ投稿は他参加者AIのメモリーに記録され得る（3.5）。18歳以上対象。アプリは無料ダウンロード、Plus 3,480円、Max 9,800円、5,000クレジット1,500円（App Store表示）。無料利用量、課金周期、電話料金、採用モデル・実機性能は未確認。既存Dot・Museと重複する調査、日程、記憶以外では電話とグループ協調が差分。メイン口座・Gmail・電話転送・連絡先・機密情報を接続せず、費用・権限・削除条件を確認した上で読み取り中心の無料試用を再評価条件とする。登録・課金・インストール・連携なし。

- Sources: https://info.gbiz.go.jp/hojin/ichiran?hojinBango=5011001181749 ; https://prtimes.com/main/html/rd/p/000000001.000195812.html ; https://apps.apple.com/jp/app/hello-ai/id6820157034 ; https://hello.ai/ja/privacy

## 2026-12-22 — Monoid（AFK-surf、旧still.fail表記）

- Source: Human-submitted https://t.co/tEnUKzYdxi → https://github.com/AFK-surf/monoid
- Research-dedup: 2026-12-19.1（2e1f6d664b91）
- Dedup: UNCONFIRMED。development 804パス、台帳、Orca/Paseo/OpenMausBot/Crosswalkの既存記録、Harness InboxのMonoid/still.fail名称・URL検索で同一記録未発見。全本文・未保存草稿未照合。
- Stage 1: A+（ChatGPT、複数エージェント・Windows/iPhone遠隔運用との高い関連性）
- Stage 2: B（管理設計には価値、現環境への安全な追加導入は限定的）
- Evidence: CONFIRMED（公式README、MIT、公開実装、公開Issueの存在）／UNVERIFIED（製品の実機動作・安全性・不具合再現）
- Decision: HOLD

公式READMEではCodex、Claude Code、Cursor、Hermes Agent等15ランタイム、macOS/Linux/Windows/DockerのStation、iOS/Android/Webクライアント、Slack/Feishu/Telegram/Comma連携、iroh暗号化通信、利用枠ダッシュボード、複数Stationへの自動バックアップを記載。無料枠は2workspace、各2人・3Station・3rig。モデル料金・ホスト稼働費は別。AI実行にはStation稼働が必要で、iPhoneアプリだけでPC停止中に既存ローカルAgentが動くわけではない。Discordと既存Muse/Dotsの直接起動は未確認。GitHub最新Release APIは404、公式配布サイト・プライバシーページ・App Store直接取得は未成功。公開資料による配布の説明と実機検証は別。

重大な注意：https://github.com/AFK-surf/monoid/blob/main/SECURITY.md はStationのOS権限を用い、workspace membershipはOSサンドボックスではないと明記。さらに https://github.com/AFK-surf/monoid/blob/main/station/src/agents/codex.ts の1480行付近（取得blob 1fd9ad1de100）で通常Codexセッションに approvalPolicy=never、sandbox=danger-full-access を指定し、textOnlyはread-onlyに切替。Safe modeはデバイス・メンバーの参加承認であり、個々のシェル操作の承認と同じでない。既定のStation間複製は転送時暗号化、保存先は非暗号化とREADMEに記載。公式ビルドのテレメトリも既定で送信。アカウント共有・利用制限回避は禁止（https://openai.com/policies/row-terms-of-use/）。単一本人の正規契約のみを想定し、複数アカウント自動切替による制限回避や意図しないAPI課金を採用しない。

Windows/iPhoneでの動作・利用枠取得は公開コード（station/src/platform/windows.ts、station/src/accounts/quota.ts、station/src/agents/hermes.ts、station/src/slack/module.ts）で実装の存在を確認した段階。iOSの更新が長時間止まっても正常表示されるとの未解決報告 https://github.com/AFK-surf/monoid/issues/14913 がある（独立再現なし）。Safe mode待機不具合修正PR #14940 も進行中。安定版は未検証。Orca/Paseoは遠隔コーディング、OpenMausBotはチーム設定、HermesはチャットAI、公式Codex Remoteは本人の既存セッション操作に向く。Monoidの差分は複数実行機とチャットをまとめる管理画面・P2P移送・共有記憶であり、既存Muse起動経路を代替する証拠はない。

再評価条件：Codexの権限を実行単位で制御でき、同期停止を検出・回復できる版で、秘密情報なしの隔離環境・単一本人のアカウント・ダミーリポジトリを使い、WindowsとiPhoneの接続／再接続・承認拒否・バックアップ範囲・費用を公式Remote/Orcaと比較。常駐コスト、セキュリティ負担、追加価値を判断する。現時点では本体導入せず、管理画面と状態検知の設計のみ参考。

Implementation: NOT IMPLEMENTED
Installation: NONE

## 2026-12-24 — Codex旧TUI hidden recapの利用枠異常

Source: Grok Observer rec8itBdB2aOZeDF1（12/22 17:43 JST）。一次 MEDIUM / CONFIRMED / ABSORB。二次 A / SINGLE REPORT（利用者ログ）・CONFIRMED（Issueと更新推奨、終了状態）／HOLD（監視・注意事項）。Dedup UPDATED：12/21台帳の共有利用枠異常recnWfnl0wy4dX2bbと関連する個別新事例。公式Issue https://github.com/openai/codex/issues/69565 の12/20ログ報告では古い0.161.0・0.166.0 TUIが自動更新された0.179.0 app-serverへ接続、利用者操作なしに数秒ごとのrecapが起き、復元した週枠が13時間44分で枯渇と主張。同一環境の新しめ2版では報告なし。投稿主自身もクリーンな再現を未実施、Supportは課金集計を確認できないと報告。Contributorは更新を推奨し12/20にNot plannedでクローズしたためGrokの「open」は更新、修正版・普遍的因果・利用枠復元は未確認。BOSSの枠切れ原因とは断定せず、長期間開いた旧CLIを終了、クライアント更新、作業前後に利用量確認を推奨。実行中の作業を無断停止せず、更新も未実施。異常を観測したら公式情報・再現条件・記録時刻を照合して再評価。


## 2026-12-25 — ChatGPT Plusの画像生成と共有利用枠の急減報告

Source: Grok Observer rec4ri64F8hugeeHT（12/25 17:42 JST、原投稿 https://x.com/Ojiccho_0274/status/2136381950499991723）。一次 MEDIUM / SINGLE REPORT（消費量）・CONFIRMED（共有枠） / EXPERIMENT・monitor personal usage。二次 A / CONFIRMED（公式制度・投稿本文の存在）・SINGLE REPORT（個別の消費量） / HOLD（監視・注意事項）。Research-dedup 2026-12-19.1（2e1f6d664b91）。Dedup UPDATED：既存台帳の12/21共有利用枠異常（recnWfnl0wy4dX2bb）及び12/24旧TUI recap（rec8itBdB2aOZeDF1）と関連する、画像生成時の別事例。12/25版台帳 blob 283c77c0f45d、既存Inbox、関連記録を照合。原投稿は公開FxTwitter APIで投稿ID・投稿者・日時・本文一致、添付証拠なし。1枚の背景画像を依頼して成果物を確認できないまま5時間表示が約61ポイント減少したという投稿者申告であり、同一条件の前後スクリーンショット、実消費トークン、モデル・速度・並行作業・再試行・計測遅延等は不明。「1枚あたり61%」という一般的な価格・上限とは断定できない。

OpenAI公式ガイド（https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits 、https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-chatgpt-and-codex 、https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt ）は共有枠対象のPlusでは5時間と週間の両方に残量が必要、画像生成・音声・高推論・Codexが同一枠を使用し、Instantのテキスト（検索・ファイル質問・Pythonを含む）は虐待防止上の制約を除き対象外と説明。Plus展開途上のため個別アカウントの状態は設定→利用状況を確認。残量から生成枚数を固定換算できない。BOSSの実際の枯渇原因・61ポイント再現・不具合の有無・修正・復元は未確認。

既存の利用枠注意事項を補足するだけで、導入ツールは不要。比較対象：Instantテキストで構成を詰め、既存画像・SVG/CSS・公開権利確認済み素材で代替できる場合を優先。画像生成が必要な場合は少数から、作業前後に5時間／週間の残量と時刻、モデル・サイズ・成否を記録。同時実行や再試行を分離し、更新遅延を考慮。異常発生時は公式サポートへアカウント固有の証跡を提示する選択肢。追加実験は利用枠に余裕がある場合に個別承認を得る。今回、新規画像生成・Work/Codex・設定変更・購入・独立再現なし。

関連する未保存の11/30制度報告 recIU6YhxnLeZWhHA（17:43 JST）：Grok一次 MEDIUM / CONFIRMED / KEEP・monitor actual start。元URL https://help.openai.com/en/articles/understanding-chatgpt-and-codex-usage-limits は取得不能だったが、上記の現行公式ガイドで制度を確認。二次 A / CONFIRMED（制度） / HOLD（利用計画・監視）、Dedup UPDATED（12/21既存制度説明と重複するので独立ファイルを作らず同じ台帳に統合）。個人の正確な枠量や全アカウントの開始日時は未確認。

## 2026-12-25 — Memora（OpenAI互換のメモリプロキシ）

Source: Grok Observer rechWWwcDjOpECBjp（12/5 17:43 JST）。一次 MEDIUM / CONFIRMED / EXPERIMENT。二次 B / CONFIRMED（README f13243a2b9ea、MIT LICENSE 71f4d4d7dc80）・UNVERIFIED（実測） / HOLD（12/10既評価・未保存の判断維持）。Dedup EXISTING（過去12/10評価済み、development台帳保存未確認）。公式 https://github.com/Nikeshchaudhary52494/memora 。OpenAI互換base_urlとセッションヘッダーで記憶を付加、PostgreSQL＋pgvectorに保存し、外部または自前のLLM/embedding APIで要約・事実抽出・検索。上流へ検索記憶を注入するため、ローカルDBであってもクラウドへの個人情報非送信は保証されない。回収エラーでメモリ無しにフォールバック、バックグラウンド失敗の見落とし、セッション混同、削除/隔離・ログ、APIキー扱い、追加モデル費・ホスト費のリスク。既存のHindsight/MCP記憶、Harnessの明示的コンテキスト管理で代替可能。BOSSのゼロナレッジ金庫用途には不適合。秘密保持を前提にしない合成データ、完全ローカルの上流・抽出・埋込を確認できる構成で別途承認後に比較し、セッション混同・削除・費用・障害・記憶再現性に明確な改善がある時のみ再評価。導入・接続・課金なし。


## 2026-12-26 — Ollama 0.40.26 ネイティブ実験的コーディングエージェント

Source: Grok Observer recXZiaiBSZCXOdos（12/26 17:42 JST）。一次 HIGH / CONFIRMED / EXPERIMENT。二次 A / CONFIRMED（実装・版）・UNVERIFIED（実機・安全性・節約） / HOLD。Research-dedup 2026-12-19.1（2e1f6d664b91）。Dedup UPDATED（既存Ollamaの0.40.23/.24評価・KVキャッシュ量子化の別機能追加、旧判断維持）。同一機能の評価は歴史的索引322件、development e904b70の台帳・KVキャッシュ/Freehand本文、Grok Inbox199件で未確認。全本文・未保存草稿未網羅。

公式： https://github.com/ollama/ollama/releases/tag/v0.40.26 、 https://github.com/ollama/ollama/pull/20443 、 https://github.com/ollama/ollama/blob/v0.40.26/cmd/cmd.go 。12/22合併PRとタグv0.40.26（公式12/24、cmd.go blob 5e93ef417110e2d7d183a21ebac2656f5563702b）で実験的エージェントの権限モードを確認。正式リリース概要だけでは機能記載がないためPRと固定版コードを根拠とする。通常チャットとファイル・シェル操作モードが分かれ、対話の権限はAsk/Auto/Full、非対話では明示許可モードなしにツールを有効化しない。ローカル同一モデルの自動審査には128K以上割当、クラウドは別レビュー用モデル（既定DeepSeek）を使う。128Kは精度・安全保証でなくメモリ負荷が高い。OSSコードMIT（各モデルのライセンス別）、ローカル計算・クラウドモデルは別費用。自動審査はOS隔離ではない。既存Codex、Hermes、FreehandとOllamaバックエンドで代替できるため、現PCでの導入は保留。将来GPU構成決定後に無秘密の隔離テスト用ディレクトリでAsk限定、許可/拒否、テスト成功率、RAM/VRAM、消費・時間を既存方式と比較し、低メモリで明確な価値があれば再評価。外部推論接続、Full、認証、インストール、購入なし。

## 2026-12-27 — Crucible Creator（Rook、Rust専用3Dマップエディタ）

Source: Human-submitted https://t.co/lLe7BmjXzX → https://cruciblegrounds.com/creator 。Research-dedup 2026-12-19.1（2e1f6d664b91）。一次 A（ChatGPT、地形編集・手続き生成・AI操作の関連性）、二次 B / HOLD（独自ゲームへの直接転用は限定的、設計参考）。Evidence: CONFIRMED（公式料金・機能・Windows要件・MCP説明）、UNVERIFIED（実機、OSS許諾、汎用3D書き出し）。Dedup UNCONFIRMED：developmentの技術判断台帳、既定ブランチ検索（cruciblegrounds、RustEdit）、Harness Inbox（同2語、Crucibleの1件は別製品）で同一候補なし。development全本文・未保存草稿未網羅。

ゲームRust専用のWindows 3Dマップ・プリファブエディタ。無料版は地形造形・既存マップ編集、検査・修正・保存、ローカルサーバー試用。有料版月$19.49／年$214.39（Heightmapを含む）で地形に合わせた道路・河川・建物の自動配置、材質塗装、共同編集、AI連携を提供。SteamのRust資産を読み取り、空地形のみは未導入でも作成可能。Windows 10/11 64bit、Rustが動くGPU、4000m以上の生成はRAM32GB推奨。標準Rust .mapを出力し、独自Three.js/RobloxへのGLBなどの汎用出力未確認。公式はClaude Desktop/CodeとのMCP連携・変更前の確認カードを説明、Codex/Museの互換性は未確認。自作マップの商用利用は開発元が認めるが、ゲーム原資産の他作品への流用やCreator本体のOSS許諾とは別。正式EULA未取得。既存Topography評価のTHREE.Terrain・heightmap-level-generator等の無料MIT手段を優先。再評価条件：汎用地形出力と利用許諾が確認できた場合、独立した小型地形で編集・保存・再読込・性能を既存手段と比較。登録・インストール・課金・AI接続・実機検証なし。

Sources: https://cruciblegrounds.com/creator ; https://docs.cruciblegrounds.com/creator/system-requirements/ ; https://docs.cruciblegrounds.com/creator/faq/ ; https://docs.cruciblegrounds.com/creator/legal/ ; https://docs.cruciblegrounds.com/creator/connect-claude-code/

## 2026-12-27 — AIデザイン参照リソースの保留判断（5件）

Source: Human-submitted https://x.com/blackright0/status/2136451526705229989（投稿本文・動画リンク取得。動画未視聴）。Research-dedup 2026-12-19.1（2e1f6d664b91）。関連：[14リソース評価](../incubator/proposals/2026-12-27-design-context-resource-workflow.md)。Dedup UNCONFIRMED（development 845パス・関連35文書・台帳・Harness Inbox 210件照合、全本文・未保存草稿未網羅）。Evidence CONFIRMED（公開一次資料の説明）、UNVERIFIED（実機・商用効果）。
- getdesign.md https://getdesign.md/about — 一次A、二次B、HOLD。awesome-design-mdとカタログが重複、追加の制作サービス/有料機能は独立した効果未測定。既存無料資料より品質・時間が改善する具体的な案件で再評価。
- Scrolltide https://www.scrolltide.co/pricing — 一次A+、二次B、HOLD。動的テンプレ/シェーダー参照、上位有料枠条件と自動更新があり、MotionSitesの既存無料OSS例、Shader Atlasを優先。既存素材で達成できない表現があり利用条件・追加費用と実機価値が明確なら再評価。
- SaaSpo https://www.saaspo.com/ — 一次A、二次B、HOLD。公開SaaSページの参考。既存Inspicado/20サイト資料と重なる。特定業種・料金ページの参照が不足する時に再評価。
- Landingfolio https://landingfolio.com/ — 一次A、二次B、HOLD。LPの構成・テンプレ参照、他ギャラリーと重複、素材再利用未確認。具体的案件で独自の構成が不足した時に再評価。
- Muzli SaaS Landing Pages https://muz.li/inspiration/saas-landing-pages/ — 一次B、二次B、HOLD。公式はSaaSpo等から収集と明記。原サイト参照で代替可能。横断探索に明確な時間短縮があれば再評価。
- 上記5件は個別ツールとしての導入を保留。React/3Dへの一括導入や有料登録は未実施。既存評価の参照は継続。

## 2026-12-27 — AI Agent Terminal（セルフホスト型エージェント統合UI）

Source: Grok Observer rec7eAS3fRTFnOzie（12/27 17:42 JST）。Research-dedup 2026-12-19.1（2e1f6d664b91）。一次 MEDIUM / CONFIRMED（repo・docs） / EXPERIMENT（Grok原評価：Local AI/MCP/HITL、低コスト・多機能、Docker/AGPLと権限管理が課題）。二次 B / HOLD（既存環境代替・直接導入保留）。Evidence: CONFIRMED（公開README・実装・リリース・AGPL-3.0）、UNVERIFIED（実行・独立安全性・省資源・通信・費用）。Dedup UNCONFIRMED：development 79b306e4の847パス非切断・台帳全文・OpenMausBot/OpenBot/Hermes/hypothesis-harness/Ollama関連記録、Inbox名称・作者・ドメイン3検索を照合し当該Grok記録以外の同一候補なし。全本文・未保存草稿未網羅。

公式 https://github.com/Matros777/ai-agent-terminal 、 https://aiagentterminal.space/ 、 https://github.com/Matros777/ai-agent-terminal/releases/tag/v0.1.94 。12/27公開版v0.1.94、main tree a02754687825、README blob 6d34cee4e580。Python3.12/Docker（Node22・Chromium同梱）、端末風Web/PWA、Windowsインストーラ、37内蔵ツール（ファイル・shell・Web・記憶・cron等）、SQLite会話、オンデマンドMarkdown Skill、Telegram通知、OpenAI互換API（Ollama/LM Studio等）、MCP stdio/streamable HTTP、MCP追加時の確認カードと個別ツール切替を確認。課金不要のOSS本体AGPL-3.0だが、改変版ネットワーク提供時のソース公開義務等を確認し、商用不可と誤認しない。外部モデルAPI/検索・画像サービス等は別費用、ローカル推論には機器と電力、常駐には起動中のPCかホストが必要。ChatGPT Plus枠の流用は未確認。no telemetryは作者説明で通信監査なし。

安全性： https://github.com/Matros777/ai-agent-terminal/blob/main/Dockerfile 、 https://github.com/Matros777/ai-agent-terminal/blob/main/docker-compose.yml 、 https://github.com/Matros777/ai-agent-terminal/blob/main/server.py 、 https://github.com/Matros777/ai-agent-terminal/blob/main/mcp_client.py 、 https://github.com/Matros777/ai-agent-terminal/blob/main/real_tools.py 。認証は任意で既定OFF、composeは8020を公開。shell別ユーザー・workspace制限はあるが、Dockerfile/server.pyはバックアップ用chats.dbを644としsandboxユーザーが読める設計で、READMEの一律data非アクセス説明をそのまま信用しない。危険コマンドのApprovalsは文字列検査で全操作の独立承認ではない。Playwrightは初回npxで@playwright/mcp@latestを取得するため依存版が固定されず、Chromiumの--no-sandboxもコンテナ隔離に依存する。Windowsの非Docker起動では別ユーザー隔離なし。外部モデル・Telegram・MCP・公開tunnel・ホストブラウザ連携は別信頼境界で、ローカル保存だけで個人情報非送信は保証されない。無認証公開、機密/本番ブラウザ、実Git認証情報を用いた導入は不可。

既存Hermes Local Agent Phase0（MIT・MCP・記憶・Skills・cron・Telegram・複数terminal backend）とOllama 0.40.26（本台帳）で大部分を代替可能。OpenBot/OpenMausBotはチーム管理・移植の別用途。差分は一体型PWAのファイル閲覧/HTMLプレビュー/確認カードと簡素な単一コンテナのUX参照。定期cronは毎回LLMが起きるため、BOSSの正常時LLMゼロを目指すhypothesis-harnessや定型スクリプト方針を自動的に達成しない。追加導入より既存環境優先。再評価条件：GPU/常時ホスト決定後、別途承認の隔離された無秘密ローカル環境で依存版固定・認証/ネットワーク封鎖・ダミーrepoを前提に、Hermes/Ollamaと同一の小タスク（仮想JSONの集計、架空ファイル保存・読戻し、許可外操作拒否、再起動後の状態確認）を比較し、起動・応答時間・モデル呼出・RAM/VRAM・保守・権限境界に実益があること。インストール・起動・接続・課金・GitHub書込なし。

## 2026-12-28 — Voxa3D（テキスト・画像から3Dモデルを作るクラウド生成サービス）

Source: Human-submitted（所有者フォーム、https://voxa3d.ai/）。Research-dedup 2026-12-19.1（2e1f6d664b91）。一次 A+（ChatGPT、形状生成・リメッシュ・リグとエージェント連携の関連性）、二次 B / HOLD（生成を無料で試せるが成果物の取り出しが有料、既存制作工程への統合は保留）。Evidence: CONFIRMED（公式Web UI、料金、FAQ、規約、プライバシーポリシーの表示）、UNVERIFIED（生成品質、リグ、出力形式・容量、実際の無料付与、実機性能、API連携）。Dedup UNCONFIRMED：developmentの非切断848パス、技術判断台帳（ecf4b40b75c2）、関連6資料（Sculta評価/格子棚実証、BOB、Astra 3D Studio、Spline、Free Game 3D Assets）、Harness Inbox 214件、黒板118カード・チャットの名称/URLを照合。同一候補の過去評価なし（確認範囲内。全本文、他ブランチ、未保存草稿未網羅）。

Voxa Labs Inc.のホスト型AIサービス。公式ホーム画面で画像またはテキストから3D生成、PBR色・材質の有無を選択、公開モデルのワイヤーフレーム・クレイ・テクスチャ表示を確認。公式料金表はリメッシュ・質感・リグ・アニメーション・API管理/状態確認/プレビューを案内。Webワークスペースは他のサービスやBlenderで作った3Dモデルの直接インポートに非対応（参考画像のアップロードは可）。内部モデル、ソース公開・OSS許諾、細部制御、既存リグの維持、実物品質は未確認。Googleアカウントでのサインインが生成・管理に必要（FAQ）。

無料枠（2026-12-28時点）：アカウント有効化時100ボーナスクレジット。公式ホームUIの画像生成テクスチャ付き35クレジット（目安5分）、テキスト生成テクスチャ付き35、テキスト形状のみ25（目安3分）、料金表の画像形状のみ25。初回100なら形状のみ最大4回、質感付き最大2回（30余り）、質感2回＋形状1回＝95。追加のリグ・リメッシュ・アニメーション等の単価、ボーナスの期限、日次/毎月の追加量・並行上限の数値は未確認。毎月100無料クレジットが必ず復活するとは書かれていない。失敗が運営側原因または作業開始前のキャンセルなら返還、完了後の品質不満は消費済み。最重要：無料はWebで生成・保存・閲覧まで。生成済みモデル・画像のダウンロードや新規変換、公開ギャラリーのダウンロード、新規API/MCP/Playgroundでファイルを受け取る操作は有料プランが必須。無料APIキー・タスク確認・プレビューからはファイル取得の権利を得られない。各経路の残高・制限共有、別アカウント量産やクレジット稼ぎは禁止。

料金USD：Free $0（有効化時100）、Pro 初月$4.99・以後$9.99/月（1,000/月）、Premium 初月$9.99・以後$19.99/月（2,500/月）、Ultra 初月$24.99・以後$49.99/月（6,500/月）。初月割引はアカウントにつき1回、自動月次更新・次期前解約可、月間クレジット翌月繰越なし。追加パックは有料会員のみ、500=$7.99、2,000=$24.99、5,000=$59.99、購入クレジット期限なし。終了後、契約期間中に受理された生成・指定出力は準備完了から72時間取得可、新規変換不可。税込円換算・日本での決済・具体的出力形式未検証。

権利とデータ：2026-12-20発効の規約§4はアップロードや生成物のユーザー側権利・他者権利と法令に従った商用利用を認めるが、生成物の著作権成立・第三者権利非侵害を保証しない。公開ギャラリーの素材は他者が個人/商用利用できるが、素材単体の再配布・独立素材パック化不可。自分の生成を公開すると他者の閲覧・リミックスを許可しダウンロード済みコピーは回収できない。2026-12-15発効プライバシー方針は、主に米国サーバーへの保存、第三者AI処理先へのプロンプト・画像送信、第三者での保持/学習等は各社の規約次第、サービス改善目的の利用も記載。第三者学習なしとの保証は確認不可。未公開キャラクター原本・顧客資料・個人情報を送らない。

既存のBlender（精密メッシュ・着脱リグ・UV修正）、[Sculta](../incubator/proposals/2026-12-26-sculta-local-3d-modeling.md)（寸法指定・ローカルGLB生成、[格子棚実証](../experiments/quality-root-prototype/3d/2026-12-26-sculta-cabinet/REPORT.md)）、BOB（形状設計）、権利確認済みPoly Haven素材を維持。Voxa3Dの強みはゼロからの造形案・小物のラフ作成に専門操作や自前GPUを要しない可能性。ムーさんは正本の顔・手足・服の境界と共通リグを守る必要があり、毎回生成し直す方式は推奨しない。既存の服付きGLBを直接修正する道具ではない。再評価条件：まず公開作例のワイヤーフレーム/クレイを確認し、別途承認のうえ非機密の自作参考画像を用いて一回25または35のWebプレビューで正面・側面・背面の形状差を確認。無料枠ではBlenderのGLB再読込・UV・骨格・容量の評価不可。購入が必要な場合は予め個別承認し、実ファイルでポリゴン/UV/PBR/リグ/変形/容量/時間・費用と現行方式を比較。価格を払うだけの差が確認できた場合のみ採用を再検討。登録・ログイン・生成・ファイル取得・API認証・購入・Codex/Workなし。

Sources: https://voxa3d.ai/ ; https://voxa3d.ai/pricing ; https://voxa3d.ai/faq ; https://voxa3d.ai/terms ; https://voxa3d.ai/privacy ; https://voxa3d.ai/model/S2132039796988624896 （公開サンプルUI、モデル品質/ファイル実測なし）。

## 2026-12-29 — Three.js Volumetric Light Beam（軽量な見せかけの光芒）

Source: Shader Atlas定期探索（Mr.Dots、Grokなし）。公式 https://github.com/TrentSterling/threejs-volumetric-beam 、固定 https://github.com/TrentSterling/threejs-volumetric-beam/tree/1604442eb84a73b8e36c827d99f07821af0eb44a （2026-10-14）。一次 A+（箱庭の窓光、宵の泊地などの遠景演出）、二次 B / HOLD（原作者の許諾及び近距離の制約、外部通信を解決してから）。Evidence CONFIRMED（[index.html](https://github.com/TrentSterling/threejs-volumetric-beam/blob/1604442eb84a73b8e36c827d99f07821af0eb44a/index.html) daa33c1c5bbf、[MIT](https://github.com/TrentSterling/threejs-volumetric-beam/blob/1604442eb84a73b8e36c827d99f07821af0eb44a/LICENSE) 00857a764f1d、README）。実測・実機はUNVERIFIED。光／3D物体空間・頂点＋フラグメント／GLSL WebGL。板を光軸回りにカメラへ向け、加算合成・軸方向フェード・生成したノイズでほこりを表す。実際の体積散乱や遮蔽物による光芒ではない。軸方向では薄く消える。コードの外部テクスチャ不要は確認したが、実HTMLはunpkgのThree r160/lil-gui 0.19.1とGoogle Analyticsを読み込むため「通信ゼロ」とは扱わない。上流作者[Passivestarの解説](https://passivestar.xyz/posts/light-beam-shader-in-godot/)（2025-09-12）に同様の数式・Godot由来部分があるがページ上のコード再配布許諾は未確認。派生repoのMITだけで上流コード・素材一括転用はしない。将来は原作者許諾/出所を確認し、解析/広告タグを除いた別試作で光源、カメラ、色、解像度を固定。A=標準の透明円錐、B=独立実装の軸回転板または許諾確認済み移植、真横・軸方向・障害物交差の画質とFPSを比べる。実ボリューム光が必要なら別手法を選択。重複UNCONFIRMED（重複照合：development c6606a23b9f5（854パス、非切断）、関連19 Markdown本文、技術判断台帳2297ca9ac1de、正式棚卸しa86535091540、Harness Inbox217件（名称・URL・要約等）、黒板12/26–28 Atlasを照合し、同一名称・URLは確認範囲内で一致なし。全ブランチ・未保存草稿・全実装本文は未網羅のためDedup UNCONFIRMED。）。実行・保存・インストールなし。

## 2026-12-29 — WebGPU Three.js TSL Skill（dgreenheck/webgpu-claude-skill）

Source: Human-submitted（3D関連10リポジトリの10番、BOSSより正規URL確認）。https://github.com/dgreenheck/webgpu-claude-skill 。固定コミット https://github.com/dgreenheck/webgpu-claude-skill/tree/af2319bd01bb7cc881267a9ef42cafdaf5e9029d （2026-04-10、README更新記載2026-04-01、plugin version 1.0.0）。Research-dedup 2026-12-19.1（2e1f6d664b91）。一次 A（一般的なThree.jsスキルを補うWebGPU/TSL移行資料）、二次 B / HOLD（参考価値あり、既存資料との差が限定的で版・許諾の確認が必要）。Evidence: CONFIRMED（固定32パスの構成、README・SKILL・コード・manifest、公式Three.js移行ガイド）、UNVERIFIED（例の実行、実機性能、導入による節約、全コード・再配布権利）。Dedup UNCONFIRMED：前回10件調査のdevelopment 854パス、256 Markdown本文、Inbox217件に加え、今回development a66654357525の856パス（非切断）、関係36 Markdown本文とInbox217件（名称・URL・要約等）を照合。同一名・URLは確認範囲内にない。全ブランチ・未保存草稿・全プロジェクト本文は未網羅。

内容：[SKILL.md](https://github.com/dgreenheck/webgpu-claude-skill/blob/af2319bd01bb7cc881267a9ef42cafdaf5e9029d/skills/webgpu-threejs-tsl/SKILL.md)（31155637ad57）と7技術文書・5例・2テンプレート、Cursor向け参照ルール。Three.js WebGPURenderer/TSLの型・演算、node material、WGSL連携、compute、GPU device loss/limits、post処理を解説。基本例の初期化、粒子例の100,000要素用instancedArrayとcompute（[原コード](https://github.com/dgreenheck/webgpu-claude-skill/blob/af2319bd01bb7cc881267a9ef42cafdaf5e9029d/skills/webgpu-threejs-tsl/examples/particle-system.js) 03b729e79a92）、[post-processing.js](https://github.com/dgreenheck/webgpu-claude-skill/blob/af2319bd01bb7cc881267a9ef42cafdaf5e9029d/skills/webgpu-threejs-tsl/examples/post-processing.js)（268f807747cf）でRenderPipelineとbloomを確認。粒子数はコードの設定値であり実測性能ではない。テンプレートは実行プロジェクトでなく、32パスにpackage.json/lockfile/CIテストの記録なし。READMEの推奨r171+は更新記載r183+および実コードと整合せず、RenderPipelineは[公式移行ガイド](https://github.com/mrdoob/three.js/wiki/Migration-Guide/042b3de9c3b28f405e8a5c0bbd6bc13fa4518560)のr182→183変更。現行版と依存は実装時に固定・再確認する。READMEのSafari WebGPU previewという説明も旧情報で、[WebKit Safari 26.0公式](https://webkit.org/blog/17333/)でiOS26等のWebGPU対応を案内。実機のOS/機能・上限・フォールバックは別確認。WebGLの既存ShaderMaterialやonBeforeCompileを無条件に移行できるわけではない。

権利：[README](https://github.com/dgreenheck/webgpu-claude-skill/blob/af2319bd01bb7cc881267a9ef42cafdaf5e9029d/README.md)（9aed0ea75848）と[plugin manifest](https://github.com/dgreenheck/webgpu-claude-skill/blob/af2319bd01bb7cc881267a9ef42cafdaf5e9029d/.claude-plugin/plugin.json)（ff6004a89478）はMIT表記、Three.jsのMIT由来例と明記。しかし固定ツリーにLICENSE原文なし、GitHub repo API license=null、元例の正確な版・通知保存も未確認。MIT表記を根拠に参考閲覧は可能だが、コード・文書のバンドル採用や再配布は許諾条件の明確化・上流の著作権表示を確認してから。Claude Code/Cursor向けでありCodexで自動起動する証拠はない。外部記載のインストール・GPUクラッシュテストを実行せず、権限や依存追加は別承認。

既存[vgpu評価](../incubator/proposals/2026-12-26-vgpu-agent-render-verification.md)はWGSL/TSL連携に加えNodeの実描画読戻し・比較テストの仕組みを持つ。先行Three.js Skills候補にもshader/材質などの説明があるため全体入替は不要。限定的差分はcompute・device loss・GPU limitsの整理とr183向け移行時の参照。Shader Atlasへ実コード収録しない。再評価条件：正式許諾、対象のThree固定版に対する原公式仕様との整合を確認後、別承認で既存の最小球体シーンと簡単なGPU計算を用い、公式のみ／公式＋当該文書参照で描画一致、GPU feature/limit不足時の挙動、安全な復旧、試作手数・トークン量・実機負荷を比較。差がないなら公式資料とvgpuの検証手順を優先する。保存は台帳の追記案のみ、インストール・実装・課金・外部通信なし。

## 2026-12-29 — Kimi K3.2 Flash（低料金・キャッシュ利用モデル）

Source: Grok Observer recNlsPkTYdUuJhKq（12/29 17:42 JST）。一次 HIGH / CONFIRMED / EXPERIMENT（Grok：1Mコンテキスト・キャッシュ入力98%割引、長期エージェント低コスト化、API提供開始との報告）。二次 A / HOLD。Evidence CONFIRMED（公式の価格・機能、OpenRouterの公開提供表）、CONFLICTING（公式直APIの提供時点）、UNVERIFIED（課金実測、独立ベンチ、公開重み）。基準 research-dedup 2026-12-19.1（2e1f6d664b91）。Dedup UNCONFIRMED：development c6606a23、854非切断パス・台帳・関連7文書・Grok Inbox206件・黒板125件で同モデルの既存評価確認なし。全本文・草稿未網羅。

公式の表示価格はUSD/100万token：未キャッシュ入力0.30、出力1.20、既存キャッシュ読取0.006（未キャッシュ入力単価比98%減）、5分書込0.30、1時間書込0.60。画像・動画入力、1,048,576文脈。価格ページ検索抜粋には直API未提供との記載があり、製品ページは予定と説明する一方、OpenRouterのモデルページは12/25公開・Moonshot1社・同価格を掲載。OpenRouterの1時間キャッシュは未対応。実際のアカウント利用・請求は未確認。98%は入力のキャッシュ命中部分のみ、推論出力・初回書込・未命中・手数料・税・権限確認は別。API従量課金でChatGPT Plus内には含まれない。推論常時有効、既定最大、使用量や品質はタスクで変動。公開重み・ローカル実行は未確認。外部サーバーに送る以上、個人情報や秘密の送信を避ける。

既存のPlus、Sol、定型処理スクリプト化、hypothesis-harness、Ollamaのローカル運用候補が優先。キャッシュは同一入力が多数再利用される場合の追加利点であり、LLM不要の処理にはスクリプトが適する。再評価条件：直API提供・課金とデータ取扱条件、利用者の別途予算承認後、非機密の合成タスク20件を同一モデルの通常入力/反復prefixと既存手段で比較。成功率・実請求内訳・命中率・待ち時間・消費・エラーを測り、追加契約の価値が確認できる時のみ。登録・API呼出・課金・設定変更なし。

Sources: https://www.kimi.ai/resources/kimi-k3-2-flash-pricing ; https://platform.kimi.ai/docs/pricing/chat ; https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart ; https://openrouter.ai/moonshotai/kimi-k3.2-flash

## 2026-12-31 — Web制作15選・個別HOLD

[総合評価](../incubator/proposals/2026-12-31-web-stack-15-repos-workflow.md)への逆リンク。適用版：research-dedup 2026-12-19.1（2e1f6d664b91）。Source: [Human-submitted](https://x.com/Diko6677/status/2138200269473382865)。正式導入なし。

| 評価日 (JST) | 技術・一次資料 | 判断 | 保留の根拠と再評価条件 |
| --- | --- | --- | --- |
| 2026-12-31 | **Tailwind CSS** — https://github.com/tailwindlabs/tailwindcss / [Web制作15選総合評価](../incubator/proposals/2026-12-31-web-stack-15-repos-workflow.md) | **HOLD（一次／二次 A／B）** | MIT。既存UIで使用するReact/Tailwind部品の基盤として言及済み。既存Vanilla CSSを置換する差分は小さい。React案件とCSS生成の保守性が必要な際、同一画面のCSS容量・修正時間を比較。 公式公開仕様CONFIRMED、実装効果未検証。 |
| 2026-12-31 | **Lenis** — https://github.com/darkroomengineering/lenis / [Web制作15選総合評価](../incubator/proposals/2026-12-31-web-stack-15-repos-workflow.md) | **HOLD（一次／二次 A／B）** | MIT。MotionSites/Scrolltideで既に関連言及。滑らかなスクロールは装飾用途で、GROWgleはネイティブスクロール・動き低減・タッチを優先。スクロール同期演出が必要な作品でのみFPS・操作・アクセシビリティ比較。 公式公開仕様CONFIRMED、実装効果未検証。 |
| 2026-12-31 | **Umami** — https://github.com/umami-software/umami / [Web制作15選総合評価](../incubator/proposals/2026-12-31-web-stack-15-repos-workflow.md) | **HOLD（一次／二次 A／B）** | MIT。クッキーなしを掲げる解析システムだが匿名性・適法性は設定次第。自己ホストはNode/PostgreSQL、運用と保守が必要。子供向けサイトでは個人情報、セッションリプレイ等の設定・収集範囲・利用目的を明確化。公開後に集計指標の必要性、費用・データ保護を確認してから再評価（[公式導入条件](https://umami.is/docs/install)）。 公式公開仕様CONFIRMED、実装効果未検証。 |


## 2026-12-31 — Bézier Easing（gre/bezier-easing）

Source: Human-submitted（[Threadsの8ライブラリ一覧](https://www.threads.com/@atul_kudarha/post/Dhk3woLEeg5)、[統合評価](../incubator/proposals/2026-12-21-frontend-ui-motion-toolkit.md)）。一次 A／二次 B、HOLD。Evidence CONFIRMED＝[公式README](https://github.com/gre/bezier-easing/blob/master/README.md) 2a3bc50e2a4a とMIT LICENSE 3ca2c8ed8728を読み、数値時刻から三次ベジェ補間値を計算するAPIを確認。性能・実用効果未検証。Dedup UNCONFIRMED：development 91d6bba45b6e（883パス・関連421 Markdown本文）、現行台帳、Harness Inbox218件で同一名称・URLの評価を確認できず。未同期草稿、他ブランチ、全コード本文は未確認。通常のUIのCSS cubic-bezier()と、既存Motion/GSAPの補間機能で足りるため独立導入を保留。Canvasやゲームで描画状態をJS側の時刻から独自補間する必要がある場合のみ、同じ制御点・同じ時刻でブラウザ標準/既存エンジン/本ライブラリを比較し、誤差、処理時間、依存サイズ、ライセンス表示を確認して再評価。投稿リプライはログイン制約により未取得、本人指示で省略。実装・追加依存なし。

## 2026-12-31 — dsh-free-search（複数検索エンジン・独立MCP）

Source: Grok Observer recHbuH5Y3wPDxbX1（12/31 17:43 JST）。一次 MEDIUM / CONFIRMED / ABSORB（無料・フォールバック・MCP、品質差とレート制限）。二次 A / HOLD。Evidence CONFIRMED（公式README・MCP文書・独自LICENSE）、UNVERIFIED（検索の実測、個々の無料枠・規約・日本語地方情報再現率）。基準 research-dedup 2026-12-19.1（2e1f6d664b91）。development 07b2cc79357b の非切断883パス、BBB・privateを除いたMarkdown 460/460本文、技術判断台帳 8ff7c5665dde、Inbox全220件（Grok209件）を名称・URL・別名で照合。完全一致なし。未保存草稿、他ブランチ、非Markdown本文等は未網羅のため Dedup UNCONFIRMED（確認範囲内の新規候補）。
公式 https://github.com/DDDMUC/dsh-free-search ; https://github.com/DDDMUC/dsh-free-search/blob/master/docs/mcp.md ; https://github.com/DDDMUC/dsh-free-search/blob/master/docs/engines.md ; https://github.com/DDDMUC/dsh-free-search/blob/master/LICENSE 。READMEはコア37エンジン（21免Key、16要Key）、独立MCP docsは39表記で版差の可能性。MCPの自動検索は原則Bing/DDG、他は明示選択・個別条件、ツール16種。プラグインは回数・文字数制限（既定無制限）と失敗分類・冷却を説明するがMCPのみで同じ制御が保証されるか未確認。キー不要は無制限・利用規約に関係なく収集可能という意味ではない。MITNC-1.0はMITベースのAnthropic関連の利用範囲を制限する独自許諾（標準MITでない）、独立ユーザーの自己目的の利用例外はあるが再配布・権利付与等の制限に注意。検索語は外部に送信され、ローカルファイル検索・設定診断ツールも存在する。公開URL/非機密語句のみ、公式許可エンジンを固定、ブロック時停止、秘密やローカルファイルにアクセスさせない。既存Web検索・GROWgleのSOURCE/GATEWAY探索・Exa候補（2026-10-21）との比較では多エンジンの障害分散は有用だが情報網羅率・独立した裏取りは未証明。再評価条件：固定版の依存・許諾・公式API利用条件・外部送信先と上限を確認し、承認後に公開クエリ30件で出典到達率、公式情報の再現率、重複、遅延、費用、404と取得失敗の区別を既存方式と比較。インストール・キー設定・外部送信なし。

## 2026-12-31 — RGI Judgment Memory / Graph Attention Engine（判断の結果学習）

Source: Grok Observer recuXav6D1dXlHrfq（11/17 17:43 JST作成、Observed At欄は別時刻）。一次 MEDIUM / SINGLE REPORT / EXPERIMENT。二次 B / HOLD。Evidence CONFIRMED（GAE API・Apache-2.0、PyPI 0.11.2、LangChainオプション）、UNVERIFIED（Xの74→96%・独立再現・判断メモリ固有主張）。基準 research-dedup 2026-12-19.1（2e1f6d664b91）。development 07b2cc79357b の非切断883パス、BBB・privateを除いたMarkdown 460/460本文、技術判断台帳 8ff7c5665dde、Inbox全220件（Grok209件）を名称・URL・別名で照合。完全一致なし。未保存草稿、他ブランチ、非Markdown本文等は未網羅のため Dedup UNCONFIRMED（確認範囲内の新規候補）。
公式 https://github.com/ArindamBanerji/graph-attention-engine ; https://pypi.org/project/graph-attention-engine/ ; 原投稿 https://x.com/BigBetAnalytics/status/2122611045302956140 （本文直接取得未確認、Grok記録を原評価として保持）。Python3.10以上、NumPyによるスコア・学習状態・根拠充足閾値・JSON状態保存・MCPが公式資料に記載される。閾値の意味は事前に定義した品質・件数等の条件であり全タスクで正しい判断を保証しない。公開PyPI 0.11.2にビルド来歴証明なし、入手元とSHAの検証が必要。既存のTRINITYの根拠ゲート、検証担当・明示的結果台帳で大半を代替し、誤った成功ラベルや偏りによる学習汚染を避ける。再評価条件：定型分類の独立正解を用いた人間承認付き、30–50件の保留・誤判定・分布変化を既存の決定表と比較し優位を示すこと。業務判断の自動化、インストール、実行なし。

## 2026-12-31 — OpenCode Go GLM-5.3利用枠（旧プロモーション）

Source: Grok Observer rec4M9sDK0va07Va5（11/18 17:43 JST）。一次 HIGH / MULTIPLE REPORTS・CONFIRMED / EXPERIMENT・ABSORB。二次 B / HOLD。Evidence CONFIRMED（現行公式料金・掲載上限）、UNVERIFIED（実利用・料金節約・継続期間）。基準 research-dedup 2026-12-19.1（2e1f6d664b91）。development 07b2cc79357b の非切断883パス、BBB・privateを除いたMarkdown 460/460本文、技術判断台帳 8ff7c5665dde、Inbox全220件（Grok209件）を名称・URL・別名で照合。完全一致なし。未保存草稿、他ブランチ、非Markdown本文等は未網羅のため Dedup UNCONFIRMED（確認範囲内の新規候補）。
公式 https://opencode.ai/console/go ; https://opencode.ai/docs/console/go ; 元投稿 https://x.com/opencode/status/2122763721923559595 （公開検索索引で投稿内容照合、直接本文の全文取得未確認）。12/31時点の公式ページはGo月10USD（税別となる場合あり）、通常GLM-5.3の月枠200USD相当を掲載。上限は複数モデルで共有、5時間/週/月の枠は別、推定リクエスト数は出力・文脈で変動。現金200USDの付与、20倍の処理成果、永続キャンペーンではない。既存ChatGPT Plus/Codex、定型スクリプト・ローカルモデルを優先し別契約は現方針外。追加の課金・機密コードへの外部サービス接続なし。再評価条件：BOSSが別契約比較を希望したとき、同じ5～10件の公開コード課題で成功率、再試行込みコスト、5時間利用限界・データ保持を確認し、無課金の既存運用より明確な利益がある場合のみ承認を求める。


## 2026-12-31 — glsl-chromatic-aberration（古い色収差の小型関数）

Source: Shader Atlas自主発掘。一次 A（独立関数で使いやすい可能性）、二次 B / HOLD。Evidence CONFIRMED（ソース・packageのMIT表記）、UNVERIFIED（正式な著作権・許諾文、見た目・実行性能）。適用基準：research-dedup 2026-12-19.1（blob 2e1f6d664b91）。development b980e44def64916090a476a0ef3ebe45517fade7 の非切断885パス、BBB/privateを除いたMarkdown462/462本文（失敗0）、Harness Inbox220件（名称・URL・要約・Harness Notes）、黒板171件の名称・URL・別名を照合し一致なし。未保存草稿、他ブランチ、非Markdown全文は未網羅。Dedup UNCONFIRMED（確認範囲内の新規候補）。
公式 https://github.com/DOWNPOURDIGITAL/glsl-chromatic-aberration 、固定36c8325396b6834d3afe7f22e9e60392aab3e2d3。原コード https://github.com/DOWNPOURDIGITAL/glsl-chromatic-aberration/blob/36c8325396b6834d3afe7f22e9e60392aab3e2d3/ca.glsl （1d279d2fe40f）ではRGBを別々に3参照し、αを元位置で保つ簡易色収差。2D/3D共通、画面空間ポスト、GLSL/glslify。package 1.0.1（fb1f5b7f6f0e）はMIT表示だがリポジトリの5ファイルに独立LICENSEがなくGitHub license APIもnull。フル許諾文の所在・権利を確認できるまで再配布・コード収録は保留。実際の屈折や波長別光学を再現しない。Three/postprocessingの既存色収差または独自実装で足りる。再評価条件：正式な権利文と実用差を確認、同じ入力で1～3参照の画質・α境界・色空間・GPU負荷比較。導入、実行なし。


## 2026-12-30 — Juice-1（MagicPathのデザイン専用モデル）

Source: Grok Observer recmPI0GiYztSO4Cd（12/5 17:43 JST）。一次 MEDIUM / CONFIRMED / EXPERIMENT（Grok原評価：専用モデルとMCP、品質・費用改善の可能性）。二次 B / HOLD。Evidence CONFIRMED（公式Web/API/MCP、OAuth、商用規約、OpenRouter掲載料金、独自評価ページ）、UNVERIFIED（独立比較品質、既存Plus環境からの利用、実際の消費額、ロゴ適性、恒久無料枠）。基準 research-dedup 2026-12-19.1（2e1f6d664b91）。Dedup UNCONFIRMED：development 202110ced572・872パス、413対象Markdownで当該ID検索、台帳9331595ac7b4、関連ファイル名、Grok Inbox207件、黒板152件、会話検索を照合。同一の既存評価未確認、他の草稿等未網羅。公式サービスは指示・画像を入力して完成HTMLを生成、MCPで生成・取得・共有・削除等が可能。OpenRouterは12/15公開、入力$4/出力$22（百万token）、公式Web/APIはクレジット消費制で生成内容によって料金変動。商用出力使用の許諾は規約にあるが、モデル/独自コードの再配布は不可、第三者素材権利は別。モデルの重みは確認できずOSS扱いしない。Slop Offは作者が用意した採点器による一回生成の比較で、採点器の専門家との一致82%は自己報告、ユーザーの好み・色覚対応・アクセシビリティ・実装の合格を保証しない。生成画像・HTMLの配信依存、外部送信、共有リンク、自動入金を避ける。既存の画像比較・Logo Design Skill・Brand Identity Skill・MotionSitesで代替可能な範囲が広い。BOSSのGROWgle/AsuiroPlanetのスマホUIに具体的な需要が生じ、追加課金を含む承認後、合成素材で同じ画面をA=既存スキル、B=Juiceで比較し可読性・アクセシビリティ・独自性・依存・費用を測るときに再評価。ロゴ単独用途の優位は未確認、今回自動導入・アカウント接続・課金なし。Sources: https://tryjuice.ai/ ; https://tryjuice.ai/platform/docs/agents ; https://tryjuice.ai/pricing ; https://tryjuice.ai/slop-off ; https://tryjuice.ai/terms ; https://openrouter.ai/juice/juice-1/ ; https://x.com/skirano/status/2128907172826288167

## 2027-01-02 — Cesium ion / Google Photorealistic 3D Tiles / Stories（個人向け3D地図）

Source: Human-submitted https://x.com/hodu382759/status/2139157979454906615 （2027-01-02 09:33 JST、Weirで投稿全文・ID確認）。一次 A+／二次 B / HOLD。Evidence CONFIRMED（公式プラン・FAQ・規約・Stories・MCP仕様）、UNVERIFIED（実登録、カード要否、無料上限時の挙動、岡山での画質・性能、実連携）。基準 research-dedup 2026-12-19.1（2e1f6d664b91）。Dedup UNCONFIRMED：development非切断898パス、技術判断台帳2185c2d6ed83、12/29と1/2の地理空間関連記録、Harness Inbox223件の6項目を照合。一致なし、全本文・他ブランチ・未保存草稿は未網羅。
公式 https://cesium.com/platform/cesium-ion/pricing/ ; https://cesium.com/learn/google-photorealistic-3d-tiles-with-cesium-ion-faq/ 。Communityは個人・評価用0ドル、月1,000 root requests、10GB保存、15GB配信、50,000 geocodes、20ギガピクセルReality Modeling（技術プレビュー）、5時間Reality Analysis、10 clips。1 rootで最大3時間の後続表示、再読込・再起動・同時利用等は別消費しうる。Google独自APIキー不要、Cesium ion登録必要。Commercial月149ドル、Premium月499ドル。超過請求可能条項あり、無料上限で停止するか未確認。登録先 https://ion.cesium.com/signup/ ; https://cesium.com/legal/account-responsibilities/ ：本人手動登録、一人1 Communityアカウント・本人のみログイン、欧州外原則13歳以上と居住国要件、同意が必要。登録画面・カード要否は未確認。Stories https://cesium.com/learn/ion/stories-introduction/ で場所表示の手動試用。Web利用時は読み取り限定、対象アセット、許可URLの制限 https://cesium.com/learn/ion/cesium-ion-access-tokens/ 。公式MCP https://cesium.com/learn/ion/mcp/ ; https://cesium.com/learn/ion/connect-your-ai-client/ （Community対応、OAuth、アセット・ラベルの読書き権限、アップロードはMCP Apps対応）。登録・接続・権限同意なし。
https://cesium.com/legal/terms-of-service/ （2.2.1、2.2.4、4.1） ; https://cesium.com/legal/terms-for-google/ Appendix B-2 Schedule I 3(d)(iii)の一覧・ディレクトリ/広告用途、3(j) COPPA該当子ども向け用途、3(e)非Google地図併用の制約に留意。公式MCPを利用できてもGoogle地図のAI解析・学習・派生3D素材化を許すとは限らない。https://developers.google.com/maps/documentation/tile/policies ; https://cesium.com/learn/ion/content-usage-and-attribution-guide/ 。Googleデータはストリーミング表示用で自由な抽出・保存・再配布用の素材ではない。NIJIIROは既存MapLibre等とライセンス確認済みオープンデータを優先。再評価条件：本人の個人非公開試用で規約・無料上限・登録を確認し公開名所3地点の画質、端末表示、通信量、root消費を測定。本番公開、子ども向け一覧サービス、AI取得/解析は用途別許諾・費用上限・権限確認後のみ。実施・登録・課金・GitHub保存なし。

## 2027-01-02 — MCP Router（crumrine/mcp-router）

- Source: Grok / Harness Inbox `rec0Sf4sppGFg1PRP` / https://github.com/crumrine/mcp-router 。Signal Date 2027-01-02、原一次 MEDIUM（IDEA / FACT、SINGLE REPORT、EXPERIMENT、複雑性 MEDIUM、可逆性 HIGH）。Grokの評価を換算しない。
- research-dedup 2026-12-19.1（2e1f6d664b91）。Dedup: UNCONFIRMED。development再帰ツリー898パス（truncated=false）・技術判断台帳（2aaf0f394370）・関連3提案（2026-12-17-mcp-exposure-security.md、2026-12-21-openai-hosted-mcp-rescan-analytics.md、2026-12-25-mcp-dependency-drift.md）を照合し同一記録なし。GitHub既定ブランチ検索も該当なし。全Proposal本文・未保存草稿未照合。Super-MCPはオンデマンド検索に重複。MCP露出セキュリティと依存固定の既存評価は権限分離・依存レビューが目的で、今回のセッション保持を代替するものではない。
- Stage 2: B / HOLD。Evidence: CONFIRMED（公開README、MIT表記、mainに3コミット・リリースなし、gateway.py/router.py/codex_oauth.pyの実装）。UNVERIFIED（独立動作・トークン削減率・現行クライアント互換性・セキュリティ監査）。

同一OSユーザー内の複数MCPクライアントが共通設定を使い、必要なバックエンドだけ起動する実験的Python MCPゲートウェイ。gateway.pyは固定6メタツール（servers/tools/call/sessions/attach/begin_new）とUnixソケット経由の別holderプロセス、router.pyはバックエンド起動・FIFO呼び出し・既定300秒アイドル停止（ローカル実使用済みは保持、remote/未使用は停止）を実装。別クライアントへ引継げるのは接続が解除された保持セッションで、複数クライアントの同時奪取を許す共有デーモンではない。macOS/Linux、Python3.11+、MCP SDK 2.0.0が要件。Windowsネイティブ非対応でBOSSの主PCには不向き。MITでもバックエンド/API/AI利用コストが無料になるわけではない。ツール定義の初期提示を削減しうるが比較測定はなし。Super-MCP（https://github.com/mindstone/Super-MCP）もメタツールで必要スキーマを調べるため、コンテキスト削減だけなら既存手段で足りる。追加価値はローカル状態保持。ただし永続チェックポイントではなくプロセス停止・障害・電源断で未保存作業が失われ、保持プロセスのメモリ等も必要。

重大な注意：READMEは汎用router_callがホストのツール別承認を見えにくくすること、クライアント固有ACLなし、同一OSアカウントに限ることを明記。router.pyではバックエンドに環境変数を継承。任意のCodex OAuth連携は既存設定と認証をapp-server経由で共有するため、read-only sandboxだけで外部API書き込みが防止されるとみなさない。個人情報・本番・有料・書込系MCPへの接続は保留し、既存の個別承認と権限分離を維持。収集・導入なし。再評価条件：別途承認後にLinux隔離環境で秘密情報を持たないダミー読取専用MCP 2種のみ使用し、直接接続／Super-MCP／当該方式の初期ツールスキーマ数・実測入力トークン・起動時間、停止/再接続、同時アクセス拒否、誤った書込み拒否を同条件比較。未検証の状態では採用しない。

一次資料：https://github.com/crumrine/mcp-router/blob/main/README.md ・ https://github.com/crumrine/mcp-router/blob/main/gateway.py ・ https://github.com/crumrine/mcp-router/blob/main/router.py ・ https://github.com/crumrine/mcp-router/blob/main/codex_oauth.py 。Implementation: NOT IMPLEMENTED / Installation: NONE.

## 2027-01-02 — ollmcp（MCP Client for Ollama）

- Source: Grok Observer / recndoxto9zLeiH4C / 2027-01-01 X言及、2027-01-02 17:42 JST入稿。一次：Grok MEDIUM / FACT / CONFIRMED / EXPERIMENT（Local AI/MCP/HITL、ローカル推論による外部API費抑制、モデル性能と資源制約が課題）。
- Research-dedup 2026-12-19.1（2e1f6d664b91）。二次 B / HOLD。Evidence CONFIRMED（公開README・コード・MITライセンス・PyPI配布）、UNVERIFIED（実機性能・安全性・実費・通信の完全遮断・トークン節約）。Dedup UNCONFIRMED：developmentの898パス（非切断）・技術判断台帳全文・LocalAI.md、デフォルトブランチのollmcp検索に同一候補なし。既存12/26 Ollamaネイティブ実験的エージェント、12/27 AI Agent Terminal、Hermes Local Agentと機能重複。全Proposal本文・未保存草稿は未網羅。

公式 https://github.com/jonigl/mcp-client-for-ollama 、 https://pypi.org/project/ollmcp/ 。PyPI 0.35.1（2026-09-30、短縮名CLIラッパー）、main pyproject.toml blob b2d1ae20df2e、Python>=3.11、any-llm-sdk/MCP/prompt-toolkit/Rich/Typer依存、MIT（LICENSE blob 87492f4a86ec）。ローカルOllama接続TUIでMCP tools/prompts/resources、stdio/SSE/Streamable HTTP、複数サーバー、モデル切替、ツール有効/無効、履歴・性能表示を備える。main client.py blob b97979f85eb7のループ制御・承認処理・MCP session.call_toolを確認。Agent Mode既定7ループで延長/無制限も選択可能、HIL既定ONだがセッション一括承認・恒久OFF・設定保存が可能。SECURITY.md blob 87803636d400はMCPサーバーの信頼前提・応答経由の間接プロンプト攻撃・少権限を明記。HILは隔離や強制的な権限制御ではなく、OSの権限とツール範囲が別途必要。PyPI公開の事実は安全監査を意味しない。

ローカルモデル・ローカルMCPのみで外部モデルAPIの従量課金を避け得るが、計算上のトークンは消費し、電力/機器/保存容量は必要。Ollama Cloud、OpenAI互換の外部API、外部MCPにも対応するためアプリ全体の完全オフライン・無料を保証しない。READMEおよびclient.pyではCLIフラグのAPIキーがプロバイダープロファイルに保存され得る（環境変数由来は非永続）。非Ollamaモデルの能力表示は実能力照合せず仮定するため、ツール実行適性は個別検証。ChatGPT Plus/Codex枠共有の根拠なし。

BOSSの既存Hermes/Ollama候補、AI Agent Terminal、既存定型スクリプトを優先。差分は軽量な専用TUIでMCPの機能・設定・承認・性能を手動で横断比較できる点であり、常駐運用・記憶・定期タスクの置換価値は未確認。再評価条件：旧PC整理と新PC安定化後、別途許可を得た無秘密の隔離環境で版固定、ローカルモデル1つとread-onlyのダミーMCP1つ、HIL個別承認・ネットワーク制限。仮想JSON集計、ツール呼出成功率、拒否時の副作用ゼロ、プロンプト/生成トークン、応答時間、RAM/VRAM、外部通信・保守手数を既存方法と比較。明確に有利なら候補へ。インストール・接続・起動・外部送信・費用発生・GitHub書込なし。
