# ゲーム・Web UI制作20選 — 評価と使い分け

評価日：2026-12-23 JST
Source: Human-submitted
紹介投稿：https://x.com/theozguratillay/status/2135314402983526489 （全文を公開X連携で取得）
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）
一次評価：A+（ChatGPT、ゲームと個人向けアプリ開発への関連）
二次評価：A+（個々のツールを一括採用するのではなく、設計・実装・品質監査の参照集合として）
Evidence：CONFIRMED（公式資料で確認した機能・条件）、UNVERIFIED（導入・実際の品質改善）
Decision：CANDIDATE
Dedup：UNCONFIRMED（FontshareはEXISTING、その他の完全重複は確認範囲では未発見）

## 20サイトの評価（右欄は二次評価・使いどころ）

|候補・公式資料|評点・用途・制約|
|---|---|
|1 [CollectUI](https://collectui.com/)|B：UIの視覚参照。旧来の画面別分類の現状と素材再利用許諾は未確認。|
|2 [Interface In Game](https://interfaceingame.com/) / [規約](https://interfaceingame.com/terms-and-conditions/)|A+：実ゲームのHUD・設定・メニューを観察。Game UI Databaseと併用できる別資料。画像転載・スクレイピング禁止に注意。|
|3 [HUDS+GUIS](https://www.hudsandguis.com/about)|A：映画・ゲーム・実際の未来的表示の意匠参照。素材の再利用許諾は未確認。|
|4 [Mobbin](https://mobbin.com/pricing) / [規約](https://mobbin.com/terms)|B/HOLD：実製品UIと操作の流れを参照。無料は限定、検索・MCPなど有料。AIへの素材入力・学習・派生物作成には規約制限。|
|5 [Recent Design](https://recent.design/info)|B：投稿の旧Godly.websiteは公式によれば2026年にRecentへ移行。新旧同一機能を断言しない。素材の権利未確認。|
|6 [Landbook](https://land-book.com/pro)|B：Web・セクションの参考。無料閲覧制限、Proは有料。既存のInspicado等で代替可能。|
|7 [Uiverse](https://uiverse.io/) / [公開コード](https://github.com/uiverse-io/galaxy)|A+：MITのHTML/CSSコンポーネント。ボタン・カード・ローディングを既存Vanilla UIに部分導入。個別の外部素材、ライセンス通知、コード安全性確認。|
|8 [shadcn/ui](https://ui.shadcn.com/docs) / [MIT](https://github.com/shadcn-ui/ui/blob/main/LICENSE.md)|A：React/Tailwindの実装部品。React案件なら有用だが既存のHTML/Three.jsを移行しない。第三者レジストリは別条件。|
|9 [Coolors](https://www.coolors.app/pricing) / [ライセンス](https://www.coolors.app/license)|B：配色参考。無料枠は5色・保存10件、商用完成品利用可だが単体再配布・テンプレート組込・AI学習への制限。|
|10 [Realtime Colors](https://www.realtimecolors.com/) / [出力](https://www.realtimecolors.com/docs/exporting)|A：実際のUIに配色を即反映、CSS等を出力。生成色とサイト素材・コードの権利を区別。|
|11 [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)|A+：可読性を数値検証。通常文字4.5:1、大文字3:1などWCAG基準。無料、ローカル計算でも代替可能。|
|12 [Fontshare](https://fontshare.com/)|既存A+：2026-12-11-fontshare.mdを再利用。商用無料だがOFL/FFL別条件、日本語混植を検証。|
|13 [Fontjoy](https://fontjoy.com/)|B：フォントの組み合わせ参考。配布・商用許諾はフォント個別。公開MITリポジトリはベクトル・メタデータでサービス全体ではない。|
|14 [Typescale](https://typescale.com/)|B：文字サイズ比率の確認。基本機能無料、高度な出力・保存はPro。CSSで代替可能。|
|15 [Lucide](https://lucide.dev/license)|A+：統一したSVGアイコン。ISC、一部MIT。SVGを直接利用でき、React不要、通知条件を保持。|
|16 [SVG Repo](https://www.svgrepo.com/page/licensing) / [MCP](https://www.svgrepo.com/mcp)|A：不足アイコンを補完。素材ごとにライセンス・商標・再配布条件を確認。MCPは読取専用、導入不要。|
|17 [Haikei](https://haikei.app/pricing/)|A：背景・波形のSVG/PNG生成、出力の商用利用案内あり。詳細無料制限とOSS性は未確認。|
|18 [LottieFiles](https://lottiefiles.com/page/license) / [商用利用](https://help.lottiefiles.com/commercial-use-guide)|A：ローダーやアニメーション。無料公開素材の商用許諾と、サービスの商用制作・編集でTeam以上が必要な条件を区別。dotLottieは状態機械にも対応。|
|19 [Rive](https://rive.app/pricing) / [ランタイム](https://rive.app/docs/runtimes/getting-started)|A/HOLD：状態連動型ゲームHUD・アニメ。MITランタイム、無料制作枠、無料出力にスプラッシュ表示。除去には有料。素材個別条件とiPhone負荷は未検証。|
|20 [Checklist Design](https://www.checklist.design/browse) / [公式MITスキル](https://github.com/checklist-design/skills)|A++：112種の画面別チェックリストを同梱する読み取り監査スキル（v3.2.4確認）。画面・コードから不足要素を点検。API不要。品質根幹スキルの補完。導入・監査精度は未検証。|

## 重複確認
developmentの810パス（非省略ツリー）、関連25提案本文、技術判断台帳、Airtable Harness Inboxの名称/URL/要約等205件を確認。Fontshareの保存済み評価は既存参照。Game UI Database、OpenGame GUI、UI演出6候補、Apple/Material等6社デザイン基準、MotionSites、Inspicado、Appllamaと用途重複あり。shadcnは既存Cult UIなどの基盤として言及。残りの全本文・未同期草稿は未確認のため新規性断定なし。

## 優先検証案
1. Checklist Design：AI Request Studioの入力画面を監査。既存版と指摘反映版を同一条件比較し、入力・誤入力・復帰・モバイル表示を確認。
2. Uiverse＋Lucide：既存HTMLで一つのボタン・アイコンのみを比較。外部依存を増やさず、タップ・可読性・動きの負荷を確認。
3. WebAIM＋Realtime Colors：背景/文字/操作要素の配色とコントラストを検証。宵の泊地は夜空ではなくHUD・案内・終了画面に使う。
4. Rive：動的HUDの必要性が出た場合のみ一部品の状態連動を比較。無料出力・ライセンス・性能の制約が解消するまで採用保留。

権利を確認できない画面やイラストを素材として転載・AI学習に使わない。公開素材も導入前にコードとライセンスを精査。実行時AIトークン不要と開発時消費を区別する。今回は週次Work/Codex残量21%、Dot残量不明につき再現実装を保留。実測・端末動作・追加費用なしの実証は未実施。Work/Codex・インストール・既存作品変更なし。

Recall: UI reference, game UI, Checklist Design, UI audit, Uiverse, Lucide, SVG, accessibility, Rive, color contrast
Implementation: NOT_IMPLEMENTED
Installation: NONE