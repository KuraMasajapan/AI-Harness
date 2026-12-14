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
