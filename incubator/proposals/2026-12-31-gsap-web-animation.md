# GSAP — Web制作15選の個別評価

評価日：2026-12-31 JST
Source: Human-submitted（[投稿](https://x.com/Diko6677/status/2138200269473382865)）
評価基準：research-dedup v2026-12-19.1（2e1f6d664b91）
公式：https://github.com/greensock/GSAP
一次評価：A+（ChatGPT、現行用途への関連）
二次評価：A（既存手段との比較、追加価値）
Evidence: CONFIRMED（公式repoの存在・公開説明・ライセンス情報、関連公式資料）；UNVERIFIED（品質改善・実機性能・作業時間）
Dedup: UNCONFIRMED（development 228fcba0e8fdの875パス、関連領域のMarkdown 406/406、Harness Inbox 218件で同一の個別評価を確認できず。全文対象外・別ブランチ・未保存評価は未網羅）
Decision: CANDIDATE

## 使いどころ
スクロール、SVG、タイムラインの演出。宵の泊地の場面遷移、ポートフォリオの限定箇所に利用候補。

## 権利・制約
Standard No Charge（MITではない）。通常の商用Web利用は無償。Webflow競合のノーコード視覚アニメーション構築ツール等に制限、通知保持。[公式ライセンス](https://gsap.com/community/standard-license/)

## 既存手段との差
HyperFrames（2026-10-12）、Scrolltide（2026-12-27）に言及あり。CSS/WAAPIや既存Motion手法で足りれば追加不要。

## 最小検証
同じ1演出のCSS/WAAPI版とGSAP版でJS容量・動き低減・iPhone/PCの処理落ち・実装工数を比較。

## 総合評価への逆リンク
[Web制作15リポジトリ総合評価](./2026-12-31-web-stack-15-repos-workflow.md)。個別評価は技術採用を意味しない。導入、ログイン、実装、公開、課金なし。