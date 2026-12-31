# Astro — Web制作15選の個別評価

評価日：2026-12-31 JST
Source: Human-submitted（[投稿](https://x.com/Diko6677/status/2138200269473382865)）
評価基準：research-dedup v2026-12-19.1（2e1f6d664b91）
公式：https://github.com/withastro/astro
一次評価：A+（ChatGPT、現行用途への関連）
二次評価：A+（既存手段との比較、追加価値）
Evidence: CONFIRMED（公式repoの存在・公開説明・ライセンス情報、関連公式資料）；UNVERIFIED（品質改善・実機性能・作業時間）
Dedup: UNCONFIRMED（development 228fcba0e8fdの875パス、関連領域のMarkdown 406/406、Harness Inbox 218件で同一の個別評価を確認できず。全文対象外・別ブランチ・未保存評価は未網羅）
Decision: CANDIDATE

## 使いどころ
静的HTMLを主に配信し、必要なUI部品だけ対話機能を動かすIslands設計。公開イベント詳細や地域一覧・特設ページに適合。

## 権利・制約
MIT（公式LICENSEとpackage.json）。既存v0.8 HTMLの全面移行は不要。検索・地図の状態管理や多言語のルーティング、ビルド・ホスティングは別検証。[公式Islands](https://docs.astro.build/en/concepts/islands/)

## 既存手段との差
既存HTML/JS、Vercel、GROWgle現行UIを基準に、初期JS削減と静的配信の更新効率が差分。

## 最小検証
イベント詳細1ページを既存HTMLと同内容にして初期JS容量、Lighthouse、ビルド時間、検索・地図リンクを比較。

## 総合評価への逆リンク
[Web制作15リポジトリ総合評価](./2026-12-31-web-stack-15-repos-workflow.md)。個別評価は技術採用を意味しない。導入、ログイン、実装、公開、課金なし。