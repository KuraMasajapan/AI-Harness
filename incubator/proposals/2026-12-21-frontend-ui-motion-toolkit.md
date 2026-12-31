# UI演出6候補：既存のWeb作品を磨くための使い分け

評価日：2026-12-21 JST  
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）  
出典：本人が持ち込んだ紹介文。以下は各提供元の資料を確認。

- **一次 A+（ChatGPT、本人持込）／二次 A、CANDIDATE（手法の検証候補、未実装）**。抽象的な品質指示より、部品の見本と「どの操作で、いつ、どの程度動かすか」を渡す。Reactへの移行や6製品の一括導入は行わない。
- **[Animate UI](https://animate-ui.com/docs/components/buttons/ripple)**：波紋や操作反応の第一候補。Reactベースの部品と素のCSSで再現する案を比較する。公開リポジトリは[MIT＋Commons Clause](https://github.com/imskyleen/animate-ui/blob/main/LICENSE.md)。部品自体の再配布には制約がある。
- **[Motion Primitives](https://motion-primitives.com/docs/installation)**：小さな遷移に向くReact＋Motion＋TailwindのMIT部品。既存の[比較記録](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-10-15-ui-design-skill-component-comparison-prep.md)はA+／優先検証。再採点・再保存しない。
- **[React Bits](https://www.reactbits.dev/get-started/introduction)**：タイトル文字、背景、インタラクション。CSS版もReact用。[MIT＋Commons Clause](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md)。JARVISの既存設計資料にOrb・Liquid Etherの参照あり。新規発見とは扱わない。
- **[Aceternity UI](https://ui.aceternity.com/pricing)**：Reactの紹介ページやヒーロー向き。無料部品は個人・商用利用可と公式案内。プレミアムブロックやテンプレートは別で、再配布条件を分けて確認する。
- **[Cult UI](https://www.cult-ui.com/docs)**：shadcn/uiの変わった入力欄、モックアップ、見せ場。無料ライブラリはMIT。関連製品・テンプレートまで一律に同条件とは扱わない。
- **[Libraries.dev](https://libraries.dev/terms)**：光る枠、金属、AI待機オーブなど単体効果。公開npmライブラリはMIT。Studio、Pro素材・スキル、オンデバイスモデルは別条件。低速端末での負荷は未測定。
- **証拠・重複**：CONFIRMED＝上記公式資料の機能・利用条件の記載。UNVERIFIED＝BOSSの端末・Sites・Museでの動作と見た目の改善。Motion PrimitivesはEXISTING、React Bitsは既存のプロジェクト参照。ほか4件はdevelopmentの提案・台帳・関連資料とAirtableの確認範囲で同一記録を見つけていないが、全本文・未同期草稿は未確認（UNCONFIRMED）。
- **最小検証（未実施）**：『宵の泊地』の「飛行開始」だけに、淡い金色の波紋を一度出す案を既存の表示と比較。まず新規依存なし。iPhone Safariで押しやすさ、起動や入力を遅らせないこと、モーション低減時は色の変化だけで伝わることを確認する。潮・桟橋・光源など3D世界そのものは別工程。

## 2026-12-31追記 — ThreadsのUIモーション8件：既存評価の再利用・差分

Source: Human-submitted（黒板依頼、[Threads原投稿](https://www.threads.com/@atul_kudarha/post/Dhk3woLEeg5)）。適用基準 research-dedup 2026-12-19.1（2e1f6d664b91）。一次 A+（UIの操作感向上）、二次 A（既存手法の選定索引として。7件は評価済みで実益に大きな新規性なし）。Decision: UPDATED（本追記のみ、既評価を維持）。Evidence: CONFIRMED＝8件の公式README・LICENSEの記載、UNVERIFIED＝実機性能・省トークン・品質向上。原投稿は冒頭5件を画面で確認できたがログイン画面へ遷移。後半3件は別アカウントの同文投稿の公開検索結果で補完。返信表示8件、本文0件。返信確認は本人の追加指示により今回は省略し、返信内容を評価根拠としない。

重複確認：development 91d6bba45b6e（全883パス、非切断）と関係421 Markdown全文の名称/URL/別名照合、技術判断台帳、Harness Inbox 218件（Title, Summary, URL, Harness Notes, ChatGPT評価ステータス, Source）。7件は保存済み評価を実在確認、Bézier Easingは同名・正規URLの既評価なし（Dedup UNCONFIRMED、全ブランチ・未同期草稿・他形式の全コード本文は未網羅）。Airtable更新なし。

| 技術 | 現行条件・利用場面 | 既存記録／判断 |
| --- | --- | --- |
| [AffectUI](https://github.com/flohoeller/affectui) | MITの公開TSX部品、無料75項目表記、Pro別。AIの履歴・ツール呼出・承認UI。 | EXISTING：[12/19](./2026-12-19-affectui.md)、旧評価維持。 |
| [NumberFlow](https://github.com/barvian/number-flow) | MIT。React/Vue/Svelte/JSの数値表示。黒板の件数など、動きを抑えて利用。 | EXISTING：[12/26](./2026-12-26-ui-component-reuse-ten.md) A。 |
| [Magic UI](https://github.com/magicuidesign/magicui) | MIT、Pro別。公開の[公式Skill](https://github.com/magicuidesign/magicui/blob/main/skills/magic-ui/SKILL.md)（548406eaf80a）で部品選択・固定CLI・依存と差分・型/ビルド・スマホ/アクセシビリティ確認を明示。 | UPDATED：[12/27](./2026-12-27-design-context-resource-workflow.md) の A+／A 維持。Skillの実物確認を追加。 |
| [dnd kit](https://github.com/clauderic/dnd-kit) | MIT、ドラッグ・並べ替え・タッチ/キーボード対応。 | EXISTING：[12/26](./2026-12-26-ui-component-reuse-ten.md) A+。 |
| [Bézier Easing](https://github.com/gre/bezier-easing) | MIT。JSでCSSと同様の三次ベジェ補間曲線を評価する小規模ライブラリ。 | A／B HOLD：[判断台帳](../../research/TECHNOLOGY_DECISIONS.md)。通常はCSSや既存エンジンの補間機能を優先。 |
| [Motion](https://github.com/motiondivision/motion) | MIT、Motion+別。ジェスチャー・画面遷移・配置補間。GSAPなど既存手段と使い分け。 | EXISTING：[12/19](./2026-12-19-motion.md)、旧評価維持。 |
| [React Bits](https://github.com/DavidHDev/react-bits) | MIT＋Commons Clause。商用アプリへの組込可。部品自体・ツール・サウンドの再配布/販売や、ツールの実質同等品のホスティング提供、生成素材の単体パック販売/再配布を制限（[LICENSE.md](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md) 4069ce9d0ef1）。 | UPDATED：本記録・[Shader Atlas棚卸し](../../research/2026-12-26-shader-atlas-inventory.md)の単体再配布保留を維持し、ツール/出力の制限も明文化。 |
| [Animate UI](https://github.com/imskyleen/animate-ui) | MIT＋Commons Clause。Motionベース、Radix/Base UI/React Aria等との組込。原形の部品自体を販売・再配布不可（[LICENSE.md](https://github.com/imskyleen/animate-ui/blob/main/LICENSE.md) 4c99063f5070）。 | EXISTING：本記録の条件維持。 |

8件を一括導入するのではなく、まず現行のCSS/JavaScriptで十分かを見極める。新規React案件ではMagic UI Skillから部品選択・プレビュー・差分・ビルドという手順を参照し、黒板やGROWgleのVanilla UIを部品導入のために全面移行させない。1画面の現行版と候補を同じ内容で比較し、iPhone Safariのタッチ/スクロール、キーボード、フォーカス、prefers-reduced-motion、文字の視認性、追加JS容量・依存・修正時間を検証。Shader Atlasの素材集へReact Bits・Animate UIコードや禁止対象素材を収録しない。実装・インストール・Work/Codex・課金なし。
