# Cloudflare Workers SDK — Web制作15選の個別評価

評価日：2026-12-31 JST
Source: Human-submitted（[投稿](https://x.com/Diko6677/status/2138200269473382865)）
評価基準：research-dedup v2026-12-19.1（2e1f6d664b91）
公式：https://github.com/cloudflare/workers-sdk
一次評価：A+（ChatGPT、現行用途への関連）
二次評価：A（既存手段との比較、追加価値）
Evidence: CONFIRMED（公式repoの存在・公開説明・ライセンス情報、関連公式資料）；UNVERIFIED（品質改善・実機性能・作業時間）
Dedup: UNCONFIRMED（development 228fcba0e8fdの875パス、関連領域のMarkdown 406/406、Harness Inbox 218件で同一の個別評価を確認できず。全文対象外・別ブランチ・未保存評価は未網羅）
Decision: CANDIDATE

## 使いどころ
WranglerによるWorkerローカル開発と公開、Pages/Workersを用いた小規模API・静的サイト。

## 権利・制約
Apache-2.0。SDK無料と運用無料は別。公式無料枠は動的リクエスト10万/日、CPU 10ms/回。有料プラン月$5以上、他製品別。ドメイン取得費用別。[公式料金](https://developers.cloudflare.com/workers/platform/pricing/)

## 既存手段との差
既存Vercel/Supabase、Cloudflare関連既存評価（2026-10-12および10-26）には用途重複。静的配信と軽いAPIの比較に絞る。

## 最小検証
既存GROWgleの小規模静的情報+読み取りAPIをローカル検証し、CPU時間、更新手順、公開制御、費用条件を比較。公開は承認後。

## 総合評価への逆リンク
[Web制作15リポジトリ総合評価](./2026-12-31-web-stack-15-repos-workflow.md)。個別評価は技術採用を意味しない。導入、ログイン、実装、公開、課金なし。