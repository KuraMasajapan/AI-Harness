# Web制作15リポジトリの個別＋総合評価 — 設計から運用まで

評価日：2026-12-31 JST／Source: Human-submitted
[元投稿](https://x.com/Diko6677/status/2138200269473382865)（2026-12-30 18:07 JST、公開X連携で本文・15件のリンク確認。動画未視聴）
適用：research-dedup v2026-12-19.1（2e1f6d664b91）
一次 A++（サイト設計・実装・検証・公開運用を一連の制作手順へ統合）
二次 A+（15件全部の導入ではなく、工程ごとの選定索引として有用）
Evidence: CONFIRMED（各公式GitHub repoの実在、公開説明、GitHubライセンス識別子・追加公式資料）；UNVERIFIED（無料で全工程を運用できるという投稿の主張、制作品質、工数、端末性能）
Decision: CANDIDATE（索引として保存、個別の導入は未承認）
Dedup: UNCONFIRMED（全体。development 228fcba0e8fdの875パス非省略、incubator/proposals・research・skills・projectsの300kB未満Markdown 406/406本文、技術判断台帳、Harness Inbox 218件のTitle/URL/Summary/Notes/Source/評価状態を照合。対象外のファイル・別ブランチ・未保存草稿は未網羅。既存技術の再保存を避ける）

## 15件の個別評価・総合への紐付け
一次/二次、判断、独立文書へのリンク。既存記録の当初評価を無断で上書きしない。

|No|対象・一次資料|一次／二次|扱い・実用価値|
|---|---|---|---|
|1|[Penpot](https://github.com/penpot/penpot)|A+／A+|CANDIDATE：[個別](./2026-12-31-penpot.md)。MPL-2.0、デザイン元の固定。|
|2|[Anthropic skills](https://github.com/anthropics/skills)|A+／A|CANDIDATE：[個別](./2026-12-31-anthropic-agent-skills.md)。スキルの設計例、個別ライセンスとCodex適合を確認。|
|3|[Astro](https://github.com/withastro/astro)|A+／A+|CANDIDATE：[個別](./2026-12-31-astro-web-framework.md)。MIT、静的ページと必要な対話部品。|
|4|[Tailwind CSS](https://github.com/tailwindlabs/tailwindcss)|A／B|HOLD：[台帳](../../research/TECHNOLOGY_DECISIONS.md)。MIT、React/Tailwind採用済み案件なら利用。既存CSSの置換は不要。|
|5|[shadcn/ui](https://github.com/shadcn-ui/ui)|既存総合A+／個別A|EXISTING：[12/23個別行8](./2026-12-23-ui-design-resource-workflow-20.md)。MIT。React案件のUI部品、第三者レジストリ条件は別。既存評価を保持。|
|6|[Google Fonts](https://github.com/google/fonts)|A／A|CANDIDATE：[個別](./2026-12-31-google-fonts.md)。個別ライセンス。日本語・英語混植。|
|7|[Lucide](https://github.com/lucide-icons/lucide)|既存総合A+／個別A+|EXISTING：[12/23個別行15](./2026-12-23-ui-design-resource-workflow-20.md)。ISC/Feather由来MIT。SVG直接利用、アイコンをブランドロゴと混同しない。|
|8|[GSAP](https://github.com/greensock/GSAP)|A+／A|CANDIDATE：[個別](./2026-12-31-gsap-web-animation.md)。無償Standard License、MITでない。必要な演出のみ。|
|9|[Three.js](https://github.com/mrdoob/three.js)|既存運用参照、今回A+／A+|EXISTING（利用実績）：[Shader Atlas](../../research/2026-12-26-shader-atlas-inventory.md)、[JARVIS実証](../../projects/JARVIS_Soul_UI/experiments/v0.3/RESULTS.md)。MIT、3Dが必要な画面だけ。追加実証なし。|
|10|[Lenis](https://github.com/darkroomengineering/lenis)|A／B|HOLD：[台帳](../../research/TECHNOLOGY_DECISIONS.md)。MIT、スクロールは標準を優先。|
|11|[Supabase](https://github.com/supabase/supabase)|既存運用参照、今回A+／A+|EXISTING（利用実績）：[みはらし畑](../../projects/miharashi-hatake/docs/vercel-supabase-setup.md)。Apache-2.0 repo、SaaS費用は別。無料2 active projects、DB 500MB、1週間休止。子供向けサービスならRLS・最小公開・管理キー保護。|
|12|[Playwright](https://github.com/microsoft/playwright)|既存利用参照、今回A++／A+|EXISTING（利用手順参考）：[UI Anti-Slop](./2026-10-23-ui-anti-slop-structure-before-copy.md)、[software factory](./2026-12-25-software-factory-20-repo-workflow.md)。Apache-2.0、ブラウザ操作の再現・回帰検証。実機のタッチや支援技術は別。|
|13|[Lighthouse](https://github.com/GoogleChrome/lighthouse)|A++／A+|CANDIDATE：[個別](./2026-12-31-lighthouse-web-audit.md)。Apache-2.0。性能・アクセシビリティ・SEO監査。|
|14|[Cloudflare Workers SDK](https://github.com/cloudflare/workers-sdk)|A+／A|CANDIDATE：[個別](./2026-12-31-cloudflare-workers-sdk.md)。Apache-2.0。Wrangler、静的配信と小さなAPI。無料枠条件・ドメイン別。|
|15|[Umami](https://github.com/umami-software/umami)|A／B|HOLD：[台帳](../../research/TECHNOLOGY_DECISIONS.md)。MIT、Node/Postgresが必要。子供向けサイトは最小収集を優先。|

既存の5件は既存文書を参照し、個別文書を複製しない。関連への言及だけの候補は「以前の正式評価」があったと断定しない。新規個別7件から本総合評価へ逆リンク、HOLD 3件は同じ台帳節から本総合評価へリンク。既存記録は総合評価から直接参照（原記録を変更しない）。

## BOSSの環境に合わせた工程（15件全部は不要）
1. **設計を固定**：Penpotまたは現在のHTMLモック＋既存DESIGN.md。GROWgle v0.8の色・ロゴの一貫性、情報の順番、子ども・大人・色覚配慮、日本語/英語を設計基準に。Anthropic Skillsは必要な手順の参考。
2. **最小の実装**：既存のHTML/CSS/JS維持。静的イベント詳細等ではAstroを比較、Reactを選んだ案件だけTailwind/shadcn。OS標準・Google Fonts・Lucideで可読性。情報サイトに3D、過剰演出、Lenisを無理に使わない。Three.js/GSAPは独立したゲーム・景観・演出場面。
3. **データ・公開**：小規模な静的公開、必要時のみSupabase/Cloudflare SDK等。無料枠、地域データの更新、バックアップ、API/鍵・権限・費用を検証。[Supabase料金](https://supabase.com/pricing)／[Workers料金](https://developers.cloudflare.com/workers/platform/pricing/)。
4. **品質ゲート**：同じ既存画面でPlaywright（操作、狭幅、キーボード、言語切替、検索・詳細・戻る）、Lighthouse（LCP/CLS/TBT等、3回中央値、アクセシビリティ指摘）を実施。視覚QA、iPhone実機、色覚・読みやすさの人間の確認を追加。Lighthouse満点で完全アクセシブルとは言わない。
5. **運用後**：Umami等は公開目的と必要性が確立してから。児童・保護者の個人情報収集を避け、必要な集計だけに限定。OSSであってもDB、サーバー、ドメイン、AI利用枠、メンテは費用になり得る。

推奨順：まずLighthouse×Playwrightの品質ゲート、Penpotの設計固定、Astroの一部ページ比較。新フレームワーク一括移行や15件のインストールは不要。既存UIの色や情報構造が変わらないこと、画面差と数値、費用・安全性を合格条件にする。
今回の調査はOSSの説明・公式条件・保存記録照合まで。動画未視聴、インストール・アカウント接続・実機・GitHub書込み・Airtable更新・課金なし。2投稿共通でX連携無料枠3クレジット使用。正式技術採用は別承認。