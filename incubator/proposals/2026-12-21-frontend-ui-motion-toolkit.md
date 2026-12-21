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