# Papercraft — 飛び出す絵本風のゲーム・映像制作

評価日：2026-12-22 JST  
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）  
出典：本人持込／[Papercraft](https://github.com/xikhar/papercraft)／[Papertrails](https://github.com/xikhar/papertrails)／[公開ゲーム](https://xikhar.github.io/papertrails/)  
確認版：Papercraft 0.8.1（d47993ebd53c）

- 一次 A+（ChatGPT、本人持込）／二次 A、CANDIDATE（未導入）。独自の紙工作表現を、画像だけでなく編集可能な3D/2Dシーンや短い映像に展開できる点を評価。
- CONFIRMED（公開コード・資料）：Three.js用の3D、SVG/CSS用の2Dテンプレート、紙の材質・切断面・重なった影・折り目を軸とする動き、歩行や音の部品、比較・計測スクリプトがある。画像生成は必須ではない。動画出力はPython、Chrome、FFmpeg等の環境が必要。両リポジトリはMIT（著作権・ライセンス表示を維持し、別素材・外部サービスは個別確認）。
- UNVERIFIED：ワンクリックで完成ゲームを作れるという意味ではない。iPhone Safariの性能・操作性、制作時間、実行時の安全性、外部素材の権利は未検証。任意の生成サービスには別料金が生じ得る。
- 重複 UNCONFIRMED：development全799パス、提案201件のファイル名、技術判断台帳、Astra 3D Studioの関連提案に同一候補は確認できず。全本文・Airtable・未保存草稿は未照合。HD-2Dは動線検証、Astra 3D Studioは画面比較、UIライブラリは操作演出。Papercraft固有の追加価値は紙の折り構造と一貫した質感。
- 最小検証（未実施）：『宵の泊地』本編から分離した短いタイトル演出で、平面から灯台・家屋が折り起きる構図を試す。単純なThree.jsの板と回転だけの対照案と比較し、iPhone Safariで視認性、FPS、初回表示、操作、動きを抑える設定を測る。既存ゲームのカメラ・物理・進行は変更しない。
- 安全条件：2026-12-21のskills.shランキング汚染を踏まえ、ランキングやSafe表示ではなく作者の正規リポジトリと固定コミットを確認する。取得・導入の前にSKILL.md、実行スクリプト、依存関係、外部通信を静的にレビューし、必要な場合のみ別途承認して隔離環境で検証する。今回インストール・実行・外部送信なし。