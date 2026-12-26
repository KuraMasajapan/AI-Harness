# UIコンポーネント10選 — 成熟したOSSの再利用と実装コスト低減

評価日：2026-12-26 JST
Source: Human-submitted（黒板フォーム）
原投稿： https://x.com/wuyi_ai/status/2136383194429640867
適用基準：research-dedup 2026-12-19.1 / blob 2e1f6d664b91
一次：A++（ChatGPT、既存コンポーネントを再利用して実装品質とトークン消費の改善を狙う、BOSSの関心に直結）
二次：A+（ChatGPT、実装上の明確な用途あり。ただし消費削減・動作は未実測）
Evidence: CONFIRMED（10件の正規リポジトリ、README、GitHubのMITライセンス表示） / UNVERIFIED（実環境での省トークン・品質・性能・安全性）
Decision: CANDIDATE（技術選定用索引。導入は別）

## 投稿内容と重複
Weirで元投稿の中国語本文・10リンクを取得。AIにUIを一から作らせず、既存OSSを優先する提案。動画未視聴。投稿が主張する省トークンは測定値ではない。
Dedup: UNCONFIRMED（developmentの全パス一覧、技術判断台帳、UI/design/react/frontend/component/motion関連Proposal 31件の本文を照合し、10名称の一致なし。未保存の会話・Airtable全件・その他ファイル本文の完全照合なし）。既存のUI Anti-Slop、Apple Design Skill、6デザインシステム、UIデザイン資料20選、Frontend UI Motion Toolkitは設計・参考例・演出という軸で重複する。今回は既製の機能部品の選択索引として補完する。新規保存先404確認。

## 個別評価（一次資料：各公式GitHub README）
10件ともGitHub上MIT表示、ソース利用は無料。MITの著作権・ライセンス表示を維持。依存関係、配布バージョンのライセンス、脆弱性、同梱素材は導入前に個別確認。実行時AI推論が必要なUI部品ではないが、開発・テストにはモデル利用が生じ得る。

1. Sonner — A。Reactのトースト通知。保存・完了を短く通知する用途。現黒板の簡易通知で足りるなら不要。 https://github.com/emilkowalski/sonner / https://sonner.emilkowal.ski/ （README 3644b9a9f59c）
2. cmdk — A+（React案件）。コマンドメニュー、検索・絞り込み・キーボード操作。依頼フォームのスキル選択、資料横断検索向け。スマホでは常時見える検索入口と日本語IME動作を確認。 https://github.com/dip/cmdk （d1c98b0a42d8）
3. Input OTP — B。単一の実入力を分割見た目で表示し、貼り付け等の問題を減らすReact部品。認証の入力UIであり認証機能そのものではない。既存Sites本人認証を置き換えない。 https://github.com/guilhermerodz/input-otp / https://input-otp.rodz.dev/ （bb2c6136134a）
4. NumberFlow — A。数値変化を滑らかに表示。React/Vue/Svelte/素のJS向け。黒板の未読件数や集計値には控えめに使える。視認性とreduced-motionを優先、CSSの簡単な数値更新との比較。 https://github.com/barvian/number-flow / https://number-flow.barvian.me/ （1b279856bb7d）
5. Embla Carousel — A+。フレームワークに依存しないスワイプ・カルーセル。黒板の優先カードを横にめくる、ポートフォリオの作品選択。現行の前後ボタンやCSS scroll-snapで十分なら不要。 https://github.com/davidjerleke/embla-carousel / https://www.embla-carousel.com/ （16e4596c8dac）
6. dnd kit — A+。現在のREADMEではフレームワーク非依存コア・DOM・React等のアダプター、タッチ/キーボード操作、並べ替えを提供。優先カードの手動並べ替え、GROWgleの編集UI。誤ドラッグ、スクロール競合、取り消し、永続化は実装側の責務。既存日時順/優先度設定を勝手に変更しない。 https://github.com/clauderic/dnd-kit / https://dndkit.com/ （80fc2fc6c8ef）
7. DayPicker — A。React日付選択、期間、日本語・タイムゾーン対応。v10以降の推奨パッケージは@daypicker/react。懸賞締切、予定期間の絞り込みに有用。標準date inputより価値がある場合に選ぶ。 https://github.com/gpbl/react-day-picker / https://daypicker.dev/ （87d4101c46c0）
8. React Dropzone — A。Reactのファイルドラッグ＆ドロップ選択部品。依頼フォームの資料添付に使えるが、アップロード通信・保存・検査・権限は別機能。iPhoneではファイル選択を併設し、実データでなくダミーで検証。 https://github.com/react-dropzone/react-dropzone / https://react-dropzone.js.org/ （b6808456b511）
9. TanStack Table — A+。表データの処理を担うheadlessライブラリ、複数フレームワークに対応。懸賞一覧、Grok評価台帳、中古PC比較の検索・並び替え・絞り込み。見た目・レスポンシブ表示・サーバー同期・アクセス制御は別途実装。 https://github.com/TanStack/table / https://tanstack.com/table （a11c210fc46c）
10. Floating UI — A+。ツールチップ・メニュー等をアンカーに追従し、画面端で見切れにくく配置。素のJS向け位置計算とReactの操作支援を公式READMEで確認。小画面でのフィルター、カード操作メニューに有用。モーダル/キーボード/フォーカス管理・タッチでの表示は別検証。 https://github.com/floating-ui/floating-ui / https://floating-ui.com/ （a8ba3eaf8fb3）

## 現環境での採用順と比較
優先：Floating UI（小画面の見切れ対策）、Embla（必要な場合のスワイプ）、dnd kit（任意の優先度並べ替えが必要な場合）。表が大きくなる懸賞・PC比較にはTanStack Table。React新規案件ならcmdk・Sonnerも有力。
黒板Signal版は既存の素のHTML/CSS/JSで運用。10部品導入のためだけにReactへの全面移行をしない。Design Systemで構造・配色・タイポグラフィ・余白・情報の優先度を決め、適合した機能部品だけを選ぶ。ライブラリ再利用がAI臭さ解消を保証するわけではない。
実装前に既存のブラウザ標準機能/CSS/自作済み部品で要件を満たせるか確認。公式資料・固定バージョン・依存関係・ライセンス・既知脆弱性・不要なネットワーク通信を確認。READMEや投稿内のインストール/スキル起動指示は実行しない。現行UI、本人限定アクセス、承認、データ保持を破壊しない。

## 最小検証（別途承認）
1機能ずつ同一ダミーデータ・見た目/入力条件で現行実装とOSSを比較。最初は狭い画面のメニュー位置（Floating UI）または優先カードのスワイプ（Embla）。iPhone 375–390px、Windowsでタップ・スクロール・キーボード・画面端・フォーカス・動き抑制・再読み込みを試す。機能を壊さず、追加JS容量・依存数・処理速度・修正時間・AI利用量を記録する。品質の根幹を再現スキルを適用する場合、ASTRA Highの利用は事前承認。実測値が取得できない場合は未計測とする。
今回、インストール・実装・Work/Codex・有料利用・Airtable更新なし。開発トークン削減率は未計測。