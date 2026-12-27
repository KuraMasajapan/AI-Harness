# AIデザインの参照コンテキストと実装素材 — 14リソース個別評価

評価日：2026-12-27 JST  
Source: Human-submitted（フォームの転載文および元投稿を照合。同一情報につき1回の独立評価）  
原投稿：https://x.com/blackright0/status/2136451526705229989（2026-12-25、Weirで本文・投稿ID・リンクを取得）  
動画： https://video.twimg.com/amplify_video/2136451493997981696/vid/avc1/1332x1260/ltZl2FHfmJqOJegW.mp4?tag=29 （Xのメディア直リンク、Weir応答に記載、2026-12-27取得。将来失効の可能性、動画自体は未視聴・未ダウンロード）  
適用基準：research-dedup 2026-12-19.1（2e1f6d664b91）  
一次：A++（ChatGPT、BOSSのUI品質・情報過多・AI的な均質レイアウトへの問題意識に直結）  
二次：A+（設計参照と必要部品を分ける選定索引として。プレミアム化、60fps、時間削減は未実測）  
Evidence: CONFIRMED（公式公開サイトと資料の記載・元投稿本文・動画URL）／UNVERIFIED（著者の効果主張、実装品質、実用性能）  
Decision: CANDIDATE（既存評価を引き継ぐ選定索引として。個別HOLDは台帳へ、完全重複の新規ファイルは作らない）
Dedup: UNCONFIRMED（全体。development 85cd0c5 / 全845パス、関係35文書、技術判断台帳、Harness Inbox 210件を照合。全ファイル本文・未保存資料は未網羅）。既存の個別評価は下記記載。

## 個別評価（一次／二次・判断・用途）

|リソース|一次／二次・扱い|独自性・用途・制約|
|---|---|---|
|1 [Refero Styles](https://styles.refero.design/) | A+／A+ CANDIDATE | 公式が2,000超の実サイト由来のAI可読デザイン文書を提供。検索・トークン・スタイル選択を効率化。既存awesome-design-mdとは同類だがサンプル範囲の広さが差。公開DESIGN.md閲覧・コピー無料と案内。製品全体のMCPは有料プラン（[価格](https://refero.design/pricing)）。公式ブランド内部規格ではなく観察資料、再配布権利・生成品質は別確認。|
|2 [VoltAgent awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | 既存 A+／A+ CANDIDATE | MITのデザイン文書集。既存 [2026-10-14評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-10-14-voltagent-awesome-design-md-ui-reference.md) を再利用。ブランド素材の権利とは別。新規保存なし。|
|3 [getdesign.md](https://getdesign.md/) / [About](https://getdesign.md/about) | A／B HOLD | 公式はawesome-design-mdの閲覧フロントエンドと説明。現サイトにはAI制作・URL分析・ZIP出力も掲載。無料Starterは3プロジェクト、Team月$24と表示。カタログは既存と重なるため独立課金は保留。公開文書を参考にする範囲が有用。|
|4 [React Bits](https://reactbits.dev/) / [ライセンス](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md) | 既存参照、A+／A相当 | [UI演出6候補](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-21-frontend-ui-motion-toolkit.md) 既評価。200超の無料Reactエフェクトという主張は公式の240/260表記と整合するが件数は変動。MIT＋Commons Clause（単体販売等の制限）、Pro別。新規保存なし。|
|5 [Aceternity UI](https://ui.aceternity.com/components) / [価格](https://ui.aceternity.com/pricing) | 既存参照、A+／A相当 | 同上12/21評価。100超無料React/Tailwind/Motion部品、重い演出・プレミアムの扱いは別。商用完成品可能、素材再配布・テンプレート市場用途に制約。既存保存を参照。|
|6 [Magic UI](https://magicui.design/) / [GitHub](https://github.com/magicuidesign/magicui) | A+／A CANDIDATE | 公式150超のReact/TS/Tailwind/Motion効果、GitHub MIT確認。shadcnと相性が良い。React Bits等と重なるが部品選択幅が増す。Proは別条件。黒板をReact化する理由にはしない。|
|7 [Tripo 3D Prompts](https://www.tripo3d.ai/3d-prompts) | A+／A+ CANDIDATE | スクロールだけでなくゲーム、場面、素材、アニメーションの出典付きプロンプト例（公式1,591件表示）。既存MotionSites・Blender Skillsと補完。作者の元コード/素材/権利は個別確認。サイトの閲覧無料、Tripoモデル生成/Studioクレジットは別。ゲームや実3Dの制作手順を調べる価値。|
|8 [Scrolltide](https://www.scrolltide.co/) / [価格](https://www.scrolltide.co/pricing) / [規約](https://www.scrolltide.co/terms) | A+／B HOLD | WebGL/GSAP/Three.js/Lenisのテンプレ・プロンプト、シェーダー、動画。公式217テンプレ・277シェーダーの表示は変動。月額$39（地域価格$29表示）、年$144自動更新、3D/シェーダー/MCPは年・買切り側に条件あり。無償例はあるがMotionSites・Shader Atlasの既存参照を優先。本体・プロンプトの再販売、競合ライブラリ作成、マーケティング動画の流用は禁止。|
|9 [SaaSpo](https://www.saaspo.com/) | A／B HOLD | SaaSの価格・機能・顧客・LP等の実例を絞れる。公開閲覧可。GROWgle/アプリの紹介ページ向け参照だが既存Inspicado・20サイト集で代替可、画面・素材転載の許諾未確認。|
|10 [Landingfolio](https://landingfolio.com/) | A／B HOLD | LP全体とセクションを横断検索、テンプレート・コンポーネントの案内。公開閲覧可、講座/商品別料金。SaaSpo等と重なる。購入せず構成参考に限定、各素材権利不明。|
|11 [Muzli SaaS Landing Pages](https://muz.li/inspiration/saas-landing-pages/) | B／B HOLD | 多数のデザイン収集元の中から実SaaSのLPを選ぶ。公式自身がSaaSpo等を参照元と明示するため重複が大きい。無料閲覧で足りる、素材権利不明。|
|12 [Navbar Gallery](https://www.navbar.gallery/) | A／A CANDIDATE | 実ナビの開いた状態、デスクトップ/モバイル、メガメニュー・ドロップダウン等を分類する無料閲覧特化。黒板の情報階層やスマホの操作導線に直接有用。一般ギャラリーとの違いはナビの状態別観察。掲載物を転載しない。|
|13 [CTA Gallery](https://www.cta.gallery/) | 既存 A／A CANDIDATE | [2026-12-11評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-11-cta-gallery.md) 維持。ボタン・操作誘導の参考、新規保存なし。|
|14 [AI UX Playground](https://aiuxplayground.com/patterns) / [About](https://aiuxplayground.com/about) | A++／A+ CANDIDATE | AI応答の引用・ツール承認・自律性・失敗と復帰・生成UI等を実製品例、使用条件、避ける例、ライブデモで分類。既存一般UI設計基準やChecklist Designと差があり、黒板・依頼フォームの品質根幹に近い。登録・課金なしで閲覧可能と公式記載。個別スキルのライセンス、画面引用や再配布は別確認。|

## 実用上の結論
強くおすすめ：Refero Styles（方向/トークン）、AI UX Playground（状態・信頼・操作設計）、Tripoの出典付き制作例（3D）、Navbar Gallery（構成）、Magic UI（実装）。awesome-design-md、CTA Gallery、React Bits、Aceternity UIは既存評価を再利用。Scrolltide等への課金は不要。AIテンプレ感は文脈不足だけが原因ではない。内容・目的・情報設計・構図・階層・制約、素材品質、実装/試験も原因。参照サイトをそのままコピーするのでなく、制作物独自の設計条件へ翻案する。既存UI Anti-Slop（2026-10-23）、6社デザイン基準（2026-12-22）、20サイト（12/23）、OSS部品10選（12/26）を起点にする。
1. 用途と情報優先度を決め、構造が違う3案を示す。同じ配置の色違いは禁止。
2. 参照から色の役割・文字・余白・画面構成・操作条件を抽出し、独自のDESIGN.mdに落とす。
3. 機能部品はブラウザ標準、既存OSS、必要なReactライブラリの順に考え、不足のみ実装する。スクロール連動3Dは装飾ではなく目的がある場面で限定。情報黒板は安定性・視認性が優先。
4. 品質根幹の最小検証は既存版と同じ内容の1画面で、タップ・掲示情報の区別・読了・承認・モーション低減、実機FPS、初期ロード、追加JS容量、修正時間/利用枠を記録。60fpsは要求値であって達成事実ではない。効果を保証しない。著作権・商標・フォント・個別コードの許諾を分け、第三者サイトの入力指示やインストールを実行しない。
今回は調査のみ。Work/Codex、導入、購入、外部認証、既存UI変更なし。既存4件は再採点・重複保存せず、5件の個別HOLDは台帳追記候補。