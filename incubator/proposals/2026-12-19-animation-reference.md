# アニメーション技術14件 — 用途別リファレンス

評価日：2026-12-19（JST）  
Source: Human-submitted（[Maxの紹介投稿](https://x.com/maxinspo/status/2133856551832093171)）  
一次評価：A++（投稿全体）  
二次評価：A++（投稿全体）  
Evidence: CONFIRMED（公式リポジトリで主要機能を確認。実機性能とAIによる品質向上は未検証）  
Dedup: UNCONFIRMED  
Decision: CANDIDATE

個別評価はAI-Harnessでの活用優先度。Sは今回の優先検証枠。技術名から公式リポジトリへ、評価のリンクから個別Proposalへ移動できる。

## 用途から選ぶ

- AIの処理状況を見せるならaffectUI。Web画面の配置変更にはMotion、連続するゲーム演出にはAnime.jsを検討する。
- 物語動画の定型制作にはRemotion Skills、技術解説にはMotion Canvas、数式の説明にはManimが候補になる。
- 2Dの部品を指で編集するならKonva、図形の描画を中心にするならTwo.jsを検討する。描画結果をGIFにまとめる段階でgifencが使える。

## 投稿順の一覧

| 技術 | 個別評価 | 用途 | 使い方 |
|---|---|---|---|
| [affectUI](https://github.com/flohoeller/affectui) | [S](./2026-12-19-affectui.md) | AIの操作履歴・承認画面 | Reactでツール呼び出し、失敗、引き継ぎを表示する。 |
| [Remotion Skills](https://github.com/remotion-dev/skills) | [S](./2026-12-19-remotion-skills.md) | 動画制作の手順 | Reactで字幕や映像の時間を管理するためのエージェント向け指針。 |
| [Motion](https://github.com/motiondivision/motion) | [S](./2026-12-19-motion.md) | Web画面の操作感 | ReactやJavaScriptでドラッグ、画面遷移、並べ替えを表現する。 |
| [Lottie Web](https://github.com/airbnb/lottie-web) | A+ | 既存アニメーションの再生 | After Effectsから書き出した対応データをWebで再生する。 |
| [Anime.js](https://github.com/juliangarnier/anime) | [A++](./2026-12-19-anime-js.md) | 演出の時間制御 | HTMLやSVGで複数の動きを順番に実行する。 |
| [Motion Canvas](https://github.com/motion-canvas/motion-canvas) | A+ | 技術解説動画 | TypeScriptでナレーションに合わせて図形やコードを動かす。 |
| [Manim](https://github.com/ManimCommunity/manim) | A+ | 数学・科学の解説 | Pythonで数式やグラフの変化を動画化する。 |
| [Two.js](https://github.com/jonobr1/two.js) | A | 2D描画 | SVG、Canvas、WebGLを共通の描画APIから使う。 |
| [Konva](https://github.com/konvajs/konva) | [A++](./2026-12-19-konva.md) | 操作できる2D編集画面 | Canvas上の図形を選択・移動し、レイヤー別に管理する。 |
| [TweenJS](https://github.com/CreateJS/TweenJS) | B | CreateJSの演出 | 既存のCreateJS作品でプロパティの変化をつなげる。 |
| [LUME](https://github.com/lume/lume) | A+ | Webの3D表現 | HTML要素で立体やカメラを配置する。 |
| [gifenc](https://github.com/mattdesl/gifenc) | A+ | GIF出力 | 描画済みフレームを減色し、アニメーションGIFにまとめる。 |
| [Shifty](https://github.com/jeremyckahn/shifty) | B+ | 独自の描画処理 | 数値の補間を独自の描画ループに組み込む。 |
| [Ola](https://github.com/franciscop/ola) | A | 変動する数値の表示 | 連続して変わる目標値に表示値を滑らかに追従させる。 |

## 評価の範囲

affectUIとMotionにはAI向けの検索・導入支援があり、Remotion Skillsは制作指針を提供する。ほかの候補も描画、補間、再生、出力など用途に応じて個別に利用できる。投稿には14件を使った場合の品質向上を示す統一条件での比較結果はない。

Recall: アニメーション14選, 動くUI, 動画生成, ゲーム演出, 補間, 2D編集, GIF, maxinspo, 2133856551832093171

Implementation: NOT_IMPLEMENTED  
Installation: NONE
