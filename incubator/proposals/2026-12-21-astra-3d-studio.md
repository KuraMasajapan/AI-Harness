# Astra 3D Studio — 同じ条件で描画を見比べる制作手順

評価日：2026-12-21 JST  
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）  
出典：[Movezの投稿](https://x.com/0xMovez/status/2133949526553567667)／[記事](https://x.com/i/article/2133215250677669889)／[公開リポジトリ](https://github.com/0xCodez/astra-3d-studio)／[書き出し仕様](https://github.com/0xCodez/astra-3d-studio/blob/main/docs/capture.md)

- **一次 A+（ChatGPT、本人持込）／二次 A、CANDIDATE（手順のみ・未実装）**。具体的な利点は、同じ時刻・カメラで修正前後を比べ、見た目の改善を検証できること。ツール一式は導入しない。
- **CONFIRMED（公開コードと資料）**：ひな型作成はモデルを呼ばない。公開版の画像書き出しはChromium＋WebGL 2で、完成画・材質なしの形状確認・ワイヤーフレームのPNGと計測JSONを出す。Three.jsの比較にBlenderやUnrealは不要。GLB等を扱う両エンジンの工程は別。
- **UNVERIFIED**：記事のWebGPU・4Kをこの書き出しの標準機能とは扱わない。「Astraが最強」、工数・消費枠・人気等の一般化は不可。こちらでの実行、iPhone性能、商用再利用許諾は未確認。公開リポジトリにライセンス表記を確認できず、コード移植・再配布は保留。
- **重複 UNCONFIRMED**：developmentの提案199件のファイル名、技術判断台帳、関連提案、GitHub検索、Airtableで同一記録は見つからず。全本文・未同期草稿は未確認。Astra長時間実行、Blenderスキル、Hangfireのリプレイ、Game Feel Toyboxとは部分重複。新しい用途は、3Dシーンの同条件の画像比較を成果物として残すこと。
- **最小検証（未実施）**：『宵の泊地』の点灯前・進水・花火を同じカメラと時刻で記録し、照明など1要素だけ変えて比較。iPhone Safariで暗部・進行の視認性と操作感も確認する。既存構成を維持し、新規エンジン・有料素材・長時間実行は不要。