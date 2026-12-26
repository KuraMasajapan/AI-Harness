# NVIDIA SimReady Assets — 物理情報付き3D素材ライブラリ

評価日：2026-12-26 JST
Source: Human-submitted / フォーム
適用：research-dedup 2026-12-19.1（blob 2e1f6d664b91）
一次評価：A++（ChatGPT・ゲーム、工場DX、3D実証に横断的な価値）
二次評価：A+（優先検証候補。素材の選別と変換が必要）
Evidence: CONFIRMED（公式公開・規模・ライセンス・ファイル構造・サンプルの検証記録）
Dedup: UNCONFIRMED
Decision: CANDIDATE

## 結論
無料で公開されるNVIDIA製のOpenUSD素材コレクション。通常の見た目だけの3D素材と違い、シミュレーション用の物理・分類情報を伴う。工場内の備品や製造設備、店内の小物、倉庫などを一からモデリングする工数を減らせる可能性がある。ただし、ゲーム用に軽量化されたGLB素材集ではなく、全素材が目的の物理要件を満たす保証もない。AI-Harnessに素材検索先として登録し、必要なものだけ選ぶ方針を推奨。

## 一次情報と規模
- 投稿（本文確認）：https://x.com/0x0SojalSec/status/2136567709618053632
- NVIDIA公式データセット：https://huggingface.co/datasets/nvidia/simready-assets
- 公開リビジョン：c87614185fef57102b9c9dc1d44b5fa7a2a5d844（公式APIの更新日時2026-12-11 UTC）。アクセス制限なし。
- 公式表示：3,285 assets、506 GB、CC BY 4.0。上記固定リビジョンのルート一覧を全ページ取得し、3,285個の重複なしのモデルディレクトリを確認。ファイル数ではない。
- 公式API：https://huggingface.co/api/datasets/nvidia/simready-assets/tree/main
- NVIDIAの技術解説：https://developer.nvidia.com/blog/building-simulation-ready-usd-3d-assets-in-nvidia-omniverse/
- 標準と検証の解説：https://developer.nvidia.com/blog/5-steps-to-create-simready-assets-for-robotics-with-frontier-ai-models/

## 素材カテゴリ早見表
公式ファイル名の最初の区切りを集計すると168種類の接頭辞。以下の日本語分類は用途別に整理したもので、公式の上位カテゴリ名ではない。括弧内は該当する接頭辞の正確なディレクトリ数。用途別の総数ではなく代表例を掲載。

| 用途 | 代表的な素材・検索語（件数） |
|---|---|
| 飲食・スーパー | 食品 food (567)、食料品 grocery (90)、食器 dishware (111)、調理器具 cookware (35)、台所用品 kitchenware (180)、utensil (110)、utensils (10) |
| 倉庫・物流 | 箱 box (154)、保管 storage (29)、木枠・コンテナ crate (29)、container (42)、パレット pallet (64)、棚 rack (22)、倉庫 warehouse (82)、コンベア conveyor (6)、手押し台車 handTruck (4) |
| 工場・整備 | 設備 equipment (60)、工場 factory (17)、手工具 handTool (97)、電動工具 powerTool (20)、整備工具 serviceTool (57)、hardware (26)、検査器具 testingTool (25)、機械 machine (2) |
| 自動車・部品 | 外装 bodyPart (67)、エンジン部品 engineComponent (52)、駆動系 drivetrain (15)、サスペンション suspension (22)、ブレーキ brakeSystem (12)、冷却系 coolingSystem (14)、車両 vehicle (13)、車両支持具 vehicleSupport (23) |
| 住宅・店舗・オフィス | 装飾 decor (104)、家具 furniture (18)、戸棚 cabinet (17)、什器 fixture (44)、家電 appliance (27)、ブラインド blinds (10)、パソコン computer (12)、照明 lighting (19)、文具 stationery (49) |
| 建築・施設 | 建設 construction (8)、構造 structure (15)、モジュール modular (26)、階段・はしご ladder (13)、空調 hvac (6)、換気 ventilation (3)、施設設備 facilityEquipment (1) |
| 医療・研究 | X線装置 Xray (4)、包帯 bandage (3)、実験用具 labware (5)、計器 instrument (15)、病院用ベッド bed (1)、車椅子 wheelChair (1)、超音波 ultrasound (1) |
| 清掃・安全・案内 | 清掃 cleaning (65)、消耗品 consumable (78)、塗装 paint (68)、保護具 ppe (13)、安全 safety (12)、掲示 signage (50)、標識 sign (25)、柵 barrier (5) |
| 日常小物・玩具 | 雑貨 misc (95)、玩具 toy (11)、toys (1)、書籍 book (1)、アクセサリー accessory (1)、紙 paper (7)、個人用品 personal (4) |

公式の各素材ページは https://huggingface.co/datasets/nvidia/simready-assets/tree/main/素材名 で参照できる。実在確認済み例：
- https://huggingface.co/datasets/nvidia/simready-assets/tree/main/box_cube_a06
- https://huggingface.co/datasets/nvidia/simready-assets/tree/main/storage_crate_plasticBlack_a01
- https://huggingface.co/datasets/nvidia/simready-assets/tree/main/appliance_kettle_electric_a01

## どこまで使えるか
OpenUSDは場面・形状・材質・物理設定等を階層に分けて扱える。サンプル3点のファイル一覧で、USD/USDA、材質や形状のpayload、プレビュー、ライセンス・パッケージ情報を確認。box_cube_a06 はMuJoCo/Newton/PhysXの有効化に関するレイヤーを持つ。ルートUSDは simready_usd/sm_box_cube_a06_01.usd。物理レイヤーにはRobotics-Prop 3.1.0の検証記録があり、一部要件は未合格（AA.001、RB.MB.001、GSP.001）。したがって「SimReady」という名称だけで全用途・全素材の物理精度を保証してはいけない。実際の形状品質、衝突、重量、材質、各エンジンでの互換性は未実機検証。

## BOSSの開発環境との適合性
- 工場DX・教育：倉庫の配置、作業手順の3D説明、工場の見える化。製造設備を一から描かない利点。実寸・実機対応は別途確認。
- ゲーム・ポートフォリオ：倉庫や造船所の備品、現代の建物内装、棚・箱・台車・食品など。宵の泊地の時代設定に合わない現代設備は使わない。
- Three.js/iPhone：USDをそのまま全機能付きで読めるとは限らない。必要なオブジェクトを選んでGLB等に変換・軽量化し、物理情報・セマンティックラベルは対応の可否を確認して別途引き継ぐ。既存素材と同じライト・カメラで比較する。
- 既存Free Game 3D Assets（2026-12-25）は汎用素材を探す入口として有用。SimReadyは現実の備品・機器と物理メタデータが強み。Matsynthは材質生成、PBRは質感、TreeGenは植物形状であり、代替ではなく補完。
- 費用：素材無料（通信・保管・変換の計算資源は別）。506GB一括取得は不要。3サンプルのツリー上の全ファイル合計：箱15.44MB、収納ケース74.92MB、電気ケトル1.065GB。容量差が大きいため、選別・依存関係確認・必要ファイルのみ取得を徹底。
- 権利：CC BY 4.0は商用改変・再配布を条件付きで許容。出典、適切なクレジット、ライセンスリンク、変更の表示を残す。素材ごとのLICENSE、商標等別権利も確認する。箱の個別LICENSEはCC BY 4.0を確認。全素材の確認は未実施。https://creativecommons.org/licenses/by/4.0/

## 最小検証案（未実施）
別途承認後、箱・パレット・収納ケースなど安全な小物を最大3点選び、既存素材との同一画角・照明でA/B比較。外観（全方向）、ポリゴン数・テクスチャ、GLB容量、読み込み時間、iPhone表示、衝突設定の保持/再設定工数を測る。素材取得→変換→配置の時間を、既存素材の方法と比較する。推定・実測トークンは区別し、現時点では未計測。ライセンスの確認も合格条件とし、素材の取得、実装、Codex/Work、課金は今回行わない。

## 重複確認
手元の322評価の歴史的索引案（全44ブランチのファイル名・一部見出し等から作成、現行全本文検索ではない）、developmentの技術判断台帳、Free Game 3D Assetsの既存提案、Harness InboxのSimReady・OpenUSD・nvidia/simready-assets検索を照合。同一候補は見つからず。AirtableのOpenUSD検索結果は別案件。索引作成後の追加評価・全ファイル本文・未保存会話は網羅していないためUNCONFIRMED。保存直前に同一記録とパス競合を再確認し、重複が判明すれば既存記録へ統合案を提示する。

保存案：development / incubator/proposals/2026-12-26-nvidia-simready-assets.md
保存は採用・素材ダウンロード・インストール・実装・外部接続の承認ではない。

## 2026-12-26 追試：Lightwell II（実証済みの範囲）

- [実証報告](../../experiments/quality-root-prototype/3d/2026-12-26-lightwell-simready/REPORT.md) ／ [本人限定デモ](https://lightwell-simready-lab-km26.sunnysole15.chatgpt.site)。前作Lightwellは変更なし。
- NVIDIA公式固定版の箱 box_cube_a06 と花瓶 decor_vase_a01 を個別CC BY 4.0確認後、合計44ファイル・12,525,064 B取得。USD合成からGLBへ変換、合計1,223,676 B。実寸・材質・形状を維持し、全周観察、元の部屋と配置後の同カメラ・照明比較を確認。三角形24,392追加、描画4 calls追加。原本・GLB・変換コード・計測証拠はLibraryのZIPに保存。
- GLB検証は両方エラー0・警告0。質量・摩擦・反発・衝突設定等はメタデータとして保存。簡易鉛直落下のみ独自計算で検証、PhysX等の実挙動・摩擦・回転・破損の再現ではない。
- CPU描画（SwiftShader）の配置後0.38fps（PC幅）、0.79fps（スマホ模擬幅）。実GPU／iPhone実機の性能・他素材への一般化は未検証。開発指定GPT-6.3 Astra High、トークン消費未計測、実行時AI呼出し0。
- 一次A++／二次A+、CANDIDATE維持。外観・Web表示への再利用は実証済み、物理シミュレーション本番採用は保留。素材単位のライセンス・出典・改変内容保持が条件。前作の[Poly Haven実証](../../experiments/quality-root-prototype/3d/2026-12-26-poly-haven-miniature-room/REPORT.md)と補完関係。

## 2026-12-26 追試：掛け時計のUSD直接読み込み

[実証REPORT](../../experiments/quality-root-prototype/3d/2026-12-26-simready-usd-wallclock/REPORT.md)。

- NVIDIA固定版の壁時計 decor_wallClock_taiwanese_d01、個別CC BY 4.0、9ファイル22,033,228 Bを照合。Three.js r188公式USDLoaderを使用。
- 原本入口USDAは外部参照を自動合成できず0メッシュ。バイナリ幾何USDCを直接指定すると5メッシュ（本体・ガラス・針3本）、UV、法線、外寸を取得。原本USDから直接幾何を読めることは確認。
- 材質USDAが解析エラー。公式アルベドの手動接続、ガラス非表示、針位置補正によってKōshi箱庭の壁への配置を確認した。GLB変換、flatten、USDZ再包装はなし。配置では旧Three.jsへメモリ内でバッファをコピー。完全な材質・外部参照の自動再現は不合格、GLB比較・完全PBR・物理・可動・iPhone実機は未検証。
- 判断：SimReady素材候補A+を維持するが、原本入口を直接読んで質感まで自動再現する用途はHOLD。現行のWeb実装では依存参照、材質補正又は変換を要する場合がある。短時間試作の失敗条件も保持。既存サイト・本番は変更なし。開発トークン未計測。

## 2026-12-27 訂正：公式USDビューアによる外部参照解決

前節のHOLDはThree.js標準USDLoader r188による掛け時計の試験結果であり、USD自体の制約ではない。[Hugging Face公式告知](https://huggingface.co/changelog/openusd-viewer-and-simready-asset-previews)および[公式API](https://huggingface.co/docs/huggingface.js/usd-web-viewer/README)によれば、MITの @huggingface/usd-web-viewer はRust製openusdをWASM・Web Workerで実行し、Three.js上で外部参照・payload・テクスチャを解決する。確認版0.2.3のThree.js対応範囲は >=0.162.0 <0.188.0。r187を独立環境で使用した。

- 赤いレトロ三輪車（vehicle_tricycle_red_a01）：原本入口USDAから6レイヤー、1メッシュ、165,493三角形、4材質を解決。標準ローダーでは0メッシュ。GLB事前変換・flatten・USDZ再包装・手動材質補正なしで表示できた。
- Beverage Station（facilitySystem_beverageStation_breakArea_a01）：原本入口USDから2メッシュ、67,196三角形、5材質を解決。標準ローダーでは0メッシュ。Fullの取得量234,907,347 B。物理エンジン固有の参照は未検証。
- 固定版：NVIDIA SimReady Assets revision c87614185fef57102b9c9dc1d44b5fa7a2a5d844。両素材とも個別CC BY 4.0を確認。ブラウザ内部のメモリ上で描画用変換は行われる。完全なUSD/MDL/物理対応や全素材への一般化、iPhone実機性能は未確認。
- Beverage Stationの材質最適化では形状・UV・インデックス・配置を保持し、Full 234.9MBを1K/8bit PNGの8.82MB（96.25%削減）へ縮小。Poly Havenへの材質置換は4.58MB（98.05%削減）だが外観も変化した。[公開実証記事](https://zenn.dev/kuramasa/articles/f0f8f6e143fce8)。

結論：公式ビューアの対応条件内で、外観を目的とするUSD直接表示はCANDIDATE。掛け時計の標準ローダー失敗は比較証拠として保持する。先に既に動作する公式プレビューの実装・対応版・依存関係を確認し、代替手段は必要時のみ選ぶ。個別の実証全文・利用枠計測・成果物は別途保存承認の対象とする。
