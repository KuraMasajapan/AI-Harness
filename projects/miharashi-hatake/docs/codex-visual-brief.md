あなたはフロントエンド担当のCodexとして、みはらし畑パイロット版の「場面ごとの画面ビジュアル」を設計してください。

## 背景
- 仕様: /home/ubuntu/repos/AI-Harness/projects/miharashi-hatake/docs/spec-v0.md（§8 決定事項、§10 採択UX改善を必ず読むこと）
- 現状の実装: /home/ubuntu/repos/AI-Harness/projects/miharashi-hatake/app-private/（index.html, app.js, app.py を読むこと）
- メイン画面は生成ジオラマ画像（static/farm.png）+ SVGホットスポット + ドラッグ移動・ホイールズームのワールドキャンバス
- 対象ユーザー: 小規模兼業農家本人と家族。畑ではスマホ、自宅ではPC

## 依頼
パイロット版で見せるべき場面（例: メイン画面・区画詳細・作業記録入力・区画一覧・機具/点検・設定/画像追加）について、各場面の画面レイアウトを**自己完結したHTMLモック1ファイル**として設計し、各場面に「この画面に何が表示されているか」の説明文（Japanese, ユーザーに見せる丁寧な注釈）を吹き出し/キャプションとして付けてください。

- 画像は `file:///home/ubuntu/repos/AI-Harness/projects/miharashi-hatake/app-private/static/farm.png` を <img> で参照してよい
- スマホ表示（幅420px想定）を基本に。PC差異があれば注記
- 架空データでよいが、田んぼ/畑/竹やぶ・畝・作付け・水管理など実態に合った内容にする
- 完成したHTML全文をそのまま標準出力に出してください（あなたはファイルを書けないため）。コードフェンス不要、DOCTYPEから出力
