# Lighthouse — Web制作15選の個別評価

評価日：2026-12-31 JST
Source: Human-submitted（[投稿](https://x.com/Diko6677/status/2138200269473382865)）
評価基準：research-dedup v2026-12-19.1（2e1f6d664b91）
公式：https://github.com/GoogleChrome/lighthouse
一次評価：A++（ChatGPT、現行用途への関連）
二次評価：A+（既存手段との比較、追加価値）
Evidence: CONFIRMED（公式repoの存在・公開説明・ライセンス情報、関連公式資料）；UNVERIFIED（品質改善・実機性能・作業時間）
Dedup: UNCONFIRMED（development 228fcba0e8fdの875パス、関連領域のMarkdown 406/406、Harness Inbox 218件で同一の個別評価を確認できず。全文対象外・別ブランチ・未保存評価は未網羅）
Decision: CANDIDATE

## 使いどころ
性能、アクセシビリティ、SEOなどの機械監査。GROWgleスマホ版の既存Playwrightによる動作テストと組合せ、合格条件の数字を固定。

## 権利・制約
Apache-2.0。点数は環境依存、アクセシビリティ完全保証ではない。実機・キーボード・色覚・スクリーンリーダーを別確認。[公式](https://developer.chrome.com/docs/lighthouse/overview/)

## 既存手段との差
既存Playwrightの操作検証とChecklist Designの静的設計監査を補完。

## 最小検証
同一ビルドをスマホ/PC条件で各3回測定し中央値、LCP/CLS/TBT等、監査失敗項目を記録。実機の操作も別検証。

## 総合評価への逆リンク
[Web制作15リポジトリ総合評価](./2026-12-31-web-stack-15-repos-workflow.md)。個別評価は技術採用を意味しない。導入、ログイン、実装、公開、課金なし。