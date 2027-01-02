# Open Geospatial Stack — 地域体験検索と独立した地図基盤

評価日：2027-01-02 JST
Source: Human-submitted
Original: https://x.com/awe0_io/status/2138848505007608159
投稿者：@awe0_io、2027-01-01 13:03:16 JST
適用基準：research-dedup 2026-12-19.1（blob 2e1f6d664b91）およびquality-root-prototype。
Stage 1：A+（ChatGPT、地域体験検索の改善との直接的関連）
Stage 2：A+ / CANDIDATE（地図基盤の段階的改善を優先検証）
Dedup：UNCONFIRMED
Evidence：PARTIAL（確認済：投稿の列挙、映像の視覚表現、各OSSの公式README・LICENSE、現行アプリのソース。未確認：投稿の実装構成、描画性能、現行サイトへの統合、地図データの精度・費用、トークン削減）
Installation: NONE
Implementation: NOT IMPLEMENTED

## 投稿と再現対象

公開FxTwitter API https://api.fxtwitter.com/awe0_io/status/2138848505007608159 から200応答、投稿ID・投稿者・本文・公開動画の対応を確認。X直接表示、検索、oEmbedは取得できなかった。

映像36秒、公開532×360 H.264映像のみのストリームを5秒刻みで7フレーム確認。昼から夕景・夜景への変化、3D都市視点の移動、発光道路、目的地カードと経路表示、立体ヒート柱、数字付きクラスタ、地図上の円状選択範囲が確認できる。

表示結果は視覚的な参考例であり、列挙された十技術すべての利用、リアルタイム交通情報、経路の実在性、料金、速度、精度は証明しない。著者のコードは未確認。映像・素材・UIはコピーせず独自設計に活用する。

## 技術評価

公式リポジトリのREADMEとLICENSEを10件確認した。以下は単一地図基盤の構成候補としての評価で、全ライブラリの一括導入を推奨するものではない。

| 技術・公式リポジトリ | コードライセンス | NIJIIROでの用途・判断 |
|---|---|---|
| [MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js) | BSD-3-Clause | A+、優先。ベクトル地図、独自スタイル、ズーム、建物押出、内蔵クラスタ。地図データは別途必要 |
| [react-map-gl](https://github.com/visgl/react-map-gl) | MIT | B。MapLibre等のReact用コンポーネント。現行の素のHTML/JSには不要 |
| [deck.gl](https://github.com/visgl/deck.gl) | MIT | A。GPUを活用した大量地理データ表示、ヒートマップ、立体柱。全国展開・分析画面の候補 |
| [Supercluster](https://github.com/mapbox/supercluster) | ISC | A。近接地点のズーム別集約。MapLibre内蔵のクラスタで十分なら独立導入しない |
| [Terra Draw](https://github.com/JamesLMilner/terra-draw) | MIT | A。範囲を描いて体験を探す。現行対象件数では半径ボタンで代替可能、対応MapLibre版を確認 |
| [Turf.js](https://github.com/Turfjs/turf) | MIT | A+。距離計算、範囲内検索、境界処理。必要モジュールだけ利用 |
| [ngraph.path](https://github.com/anvaka/ngraph.path) | MIT | B。道路グラフの探索アルゴリズム。道路データ・交通規則・旅行時間データを別に整備しなければ経路案内にならない |
| [h3-js](https://github.com/uber/h3-js) | Apache-2.0 | A。六角形セルによる地域密度・情報不足地域の分析。市町村単位の集計で十分なうちは不要 |
| [PMTiles](https://github.com/protomaps/PMTiles) | 参照実装BSD-3、仕様CC0等 | A+。静的ストレージの地図タイルをHTTP Rangeで部分読込。データの権利、保管容量、リクエスト・転送費、更新全体の書替えを確認 |
| [Overture Maps Python CLI](https://github.com/OvertureMaps/overturemaps-py) | MIT | A+。地域を限定して公開施設・道路等の地理情報を取得。イベントの主催者確認や開催情報の代替にはしない |

根幹は特定の視覚効果ではなく、表示レイヤー、地理検索、座標データ、配信を分離すること。MapLibreの内蔵クラスタ：https://maplibre.org/maplibre-gl-js/docs/examples/create-and-style-clusters/ 。Turfの距離計算：https://turfjs.org/docs/api/distance 。PMTilesは https://docs.protomaps.com/pmtiles/ および https://docs.protomaps.com/pmtiles/cloud-storage を参照。

## 現行サイトとの比較

NIJIIRO PLANET v0.8.4β のmap.html、assets/app.js、assets/data.jsを確認。概略SVG地図、27市町村の概略中心マーカー、地域一覧と選択操作が存在する。map.htmlに外部の地図ライブラリ読込はなく、app.jsのLeaflet条件分岐は現行では概略図表示へ遷移する。データの90体験は市町村を持つが会場座標を持つ項目は0件。既存座標は会場位置ではない。

第一段階は地域と確認済み会場の区別を維持した実地図。淡色の地図にNIJIIROの色とカテゴリ文字・アイコンでマーカーを表示し、地図で選んだ項目と体験一覧を連動する。スマホでは下部カードまたは一覧表示を併用。位置情報許可に頼らず、市町村や任意地点の選択からも検索可能にする。

第二段階は選択地点から5km・10km等の直線距離検索、県外展開時のマーカー集約。Turfによる直線距離を車や徒歩の所要時間と誤表示しない。

第三段階はPMTiles等で背景地図を独立配信し、必要になれば行政区・H3・deck.glによる体験分布や未発掘エリアの分析を追加する。3D建物や昼夜変化は検索上のメリットと実測負荷が確認された場合の任意表現に限定。

Overtureの施設情報は調査対象の候補補完に使用。公開施設名・座標があっても募集・対象年齢・公開範囲などは主催者の一次情報で確認し、既存のSOURCE/ACTIVITY分離と掲載条件を維持する。

## 費用・権利・プライバシー

OSSのライセンス上の利用可能性と、地図配信・データの無料利用条件を区別する。

- MapLibre自体は地図データを提供しない。背景地図、フォント、スプライト、地物データの条件を個別確認。
- OSM公開タイルは https://operations.osmfoundation.org/policies/tiles/ に従い、帰属表示・利用量・キャッシュに注意。無料で無制限の配信やオフライン一括取得が認められるわけではない。
- PMTilesは独自タイルサーバーが不要になり得るが、保管・Rangeリクエスト・転送の費用は残る。プロジェクトの無料枠、CORS、206部分応答、キャッシュを実証してから選ぶ。PMTilesで既存公開タイルを無断収集しない。
- Overture CLIのMITとデータライセンスは別。https://docs.overturemaps.org/attribution/ に基づきテーマ・由来別のライセンスと帰属を確認。OSM由来データのODbL等に注意し、体験データと地図データを独立レイヤーとして管理する。
- 日本の実地図に限定した簡易版なら地理院タイルも比較： https://maps.gsi.go.jp/development/ichiran.html 。リアルタイム表示と複製・加工で適用条件が異なる。対象タイルの出典・利用条件を確認して選ぶ。
- 現在地は必須にしない。家庭の住所・子どもの位置や検索履歴を外部地図サービス、解析サービスに送信しない。位置検索は必要な範囲でローカル処理する案を優先。

## 最小実証設計（未実施）

既存ZIPを保存し、別の実証環境で比較する。Codex Astra Highによる実装は事前承認後。

A：現行概略地図。
B：独立したMapLibreの2D地図＋既存27地域＋位置の確かな少数の公開施設。
C：Bに必要なTurf機能から半径検索を追加。PMTilesはホスティング選定段階で別実証。

同じデータ、条件、視点において検索結果、地図と一覧の選択連動、配色、表示速度、通信量を比較。

合格目標：
- 27地域が欠落・重複せず選択できる。
- 会場座標が不明のイベントに偽のピンまたは距離を表示しない。
- 半径検索の境界を既知の座標テストで100%正しく判定。
- 320/390/430/768/1440pxで横スクロールなし。キーボード・タッチ・文字による選択経路と44px相当の主要操作対象を確保。
- 色だけでカテゴリや選択を区別しない。地図不読込/WebGL不成立でも全件一覧で同じ検索ができる。
- 比較機器でp95フレーム時間33.3ms以下を初期目標とする。初回表示時間、追加JS/CSS容量、地図データ転送量、メモリ、ネットワーク要求数を計測し、現行との増加が機能上のメリットに見合うか判定。
- iPhone16実機の滑らかさは実機確認まで未確認扱い。
- 追加課金・有料API・会員登録不要の構成のみ事前検証。外部配信条件に問題があれば現状維持。

トークン削減効果は未計測。検証はアクセス可能な実トークン値があれば入力・出力・推論・キャッシュを区別し、なければ不明と記録。ライブラリ活用による実装トークン削減と実行時負荷・地図通信費を別々に判断する。

## 重複確認と保存判断

AI-Harness developmentの非切断ファイルツリー896パスを名称・用途で照合、research/TECHNOLOGY_DECISIONS.md全文（blob 2185c2d6ed83）、関連three-geospatial評価（blob 8ea14fd43caa）、Harness Inbox223件の名称・URL・概要等6項目を照合した。同一名称・正規URLの直接一致は今回の範囲では確認できなかった。Three Geospatialは大気散乱・立体雲の評価であり、本件の地図レンダリング・検索基盤とは用途が異なる。全Proposal本文・全ブランチ・未保存過去草稿は未照合のため新規断定はしない。

個々の10技術を独立採用するのではなく、関連する設計候補として本資料にまとめる。保存前に対象と既存記録を再確認する。GitHub保存には正確な保存先と全文の承認および読み戻し検証が必要。実証・公開・費用発生・追加導入は未承認。

## English Summary

A modular open-source geospatial stack is a promising candidate for NIJIIRO PLANET. The reference video and official repositories were verified, but the original implementation and its performance were not. The current beta contains 90 experiences and 27 municipality-center coordinates, but no individual venue coordinates. Prioritize an accessible 2D map with verified locations and synchronized list search; consider MapLibre, Turf, Overture Maps and PMTiles progressively. Distinguish open-source software licenses from data rights and hosting costs. All implementation, installation and performance testing remain pending.
