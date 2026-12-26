# Lightwell II ｜ NVIDIA SimReady Assets の単体観察と箱庭への配置

関連評価：[NVIDIA SimReady Assets](../../../../incubator/proposals/2026-12-26-nvidia-simready-assets.md) ／ 関連実証：[Poly Haven](../2026-12-26-poly-haven-miniature-room/REPORT.md)

**保存証拠**：Libraryの原本・GLB・コード・証拠ZIP（SimReady-Lightwell-source.zip、SHA-256 0f6fb0658c98ae70128cec63c38e67d8e375b7ab3e32186818e6125da702a3e7）。元報告書 SHA-256 b0e5045bc418456f20151274604f915b3ad036a1256f0f8d8ea4c024dd297a22。以下のローカル相対リンクはZIP展開後のファイルを指す。GitHubにはレポートのみ保存し、元データ一式はLibraryで保持。


2026-12-26 JST　•　独立実証 1.0　•　[本人限定デモ](https://lightwell-simready-lab-km26.sunnysole15.chatgpt.site)　•　[前作 Lightwell](https://lightwell-room-lab-km26.sunnysole15.chatgpt.site)

**結論　箱庭の小物として採用候補。物理シミュレーションの本番利用と端末性能は別途検証が必要。** NVIDIAの実物2点を原寸で配置できた。箱は元のベンチの座面と高さがほぼ同じで、部屋の大きさが分かりやすくなった。単体で回すとテープの端、花瓶の口の内側とねじれた側面まで確認できる。単体の描画は軽く、部屋を含む描画はこのCPU環境で遅い。段ボール箱と花瓶の質量・摩擦・反発・衝突方式はUSDで確認し、変換モデルにも記録した。専用エンジンによる挙動は再現していない。

![単体2点と同条件の部屋](SimReady-Comparison.png)

## 操作と確認箇所

- **1 素材単体**　段ボール箱と花瓶を選択。左右ドラッグで何周でも回転でき、上下で口や底を観察できる。ホイールかピンチで拡大、光の向きで陰影を確認。寸法は幅×奥行×高さ。NVIDIA原本のリンクは外部通信を伴う。
- **2 元の部屋 / 3 素材＋部屋**　Lightwellの実素材＋HDRIの状態を共通にし、室内・接写・箱庭それぞれで配置前後を切り替える。光と視点を変えた後にも対応。数字キー1〜3と画面下のボタンを使用。右上のリセットで視点と光を初期化。
- **簡易落下**　単体で選択。高さ15 cmから落とし、4倍に時間を伸ばす。「出典・物理設定」で方式を確認。画面右上のリセットまたは「観察に戻る」で全周観察に復帰。
- PCは別添 Lightwell-SimReady.html をダウンロードしてWebGL 2対応ブラウザで直接開ける。外部取得なしのfile://で確認。iPhoneは本人限定URL推奨。Filesアプリのプレビュー、実機Safari、本人ログイン後の動作は未確認。実証ZIP中の相対リンクは展開して参照。

## 事前条件と判定

[事前計画](PLAN.md) に沿って、前作のコピーに限定して作業した。

|条件|結果|
|---|---|
|固定版、個別ライセンス、2点、目安50 MB・上限100 MB|合格。公式原本44ファイル 12,525,064 bytes、API一覧の保存本文203,337 bytes。プレビューや重複画像、MDLは未取得|
|実データ、欠落・黒潰れや浮きが目立たない、支持面との差1 mm以内|合格。床上の箱の最下点0.000 m、花瓶の最下点0.450 mで座板上面と一致。室内・接写・単体で目視確認。箱底の小さな凹凸や座板間の隙間を含む接触面全体は未計測|
|PCとモバイル幅で全周回転、照明操作、同条件で配置を切替|合格。回転量はPC 8.70 rad、タッチ 7.56 rad。両方とも一周以上。カメラ行列・投影行列・3灯の位置と強度と色・環境マップが追加前後で一致。光を動かした後も一致。描画中HTTP(S)要求0、ブラウザエラー0|
|物理挙動の同等性|未達。元の剛体・衝突レイヤーは調査済み。簡易落下は独自の平面判定。PhysX等を実行していない|
|実機30 fps|保留。CPU描画の代替試験では未達。iPhone実機・物理GPUで再測定が必要|

## 原本の選別と権利

[NVIDIA SimReady Assets](https://huggingface.co/datasets/nvidia/simready-assets) は公式表示506 GB。前回の評価で3,285ディレクトリを確認済み。今回は固定版のルート先頭と6候補の一覧に限定した。取得総量はファイルの本文ベース。ヘッダー・再送・通信圧縮の差や開発ツールは含めない。別途、変換用usd-coreのwheelは配布表示27.4 MB。前作のThree.js、検証用Chromium、Poly Havenの7ファイルを再利用。追加購入・外部生成モデル・代用モデルなし。

固定リビジョン `c87614185fef57102b9c9dc1d44b5fa7a2a5d844`。作者・提供元 **NVIDIA**。[箱](https://huggingface.co/datasets/nvidia/simready-assets/tree/c87614185fef57102b9c9dc1d44b5fa7a2a5d844/box_cube_a06) と [花瓶](https://huggingface.co/datasets/nvidia/simready-assets/tree/c87614185fef57102b9c9dc1d44b5fa7a2a5d844/decor_vase_a01) の .metadata/LICENSE.txt を取得前に個別確認。ともに [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)。本作では縮小・再符号化、座標・形式変換、シーンへの配置を行った。再利用時はNVIDIAの帰属、元URL、ライセンス、改変内容を残す。推奨・公認を意味しない。

|候補|公式パッケージ合計|実取得|判断|
|---|---:|---:|---|
|box_cube_a06|15,439,067 B|6,237,334 B / 23件|採用。3材質と既知の検証課題を確認できる|
|decor_vase_a01|12,312,698 B|6,287,730 B / 21件|採用。卓上に収まる曲面で箱と比較できる|
|decor_vase_b01 / dishware_mug_a01|9.95 / 4.82 MB|一覧のみ|点数を絞るため保留|
|decor_guitar_a01 / decor_plant_potted_g01|680.13 / 386.23 MB|一覧のみ|上限超過。依存の部分取得は追わず小物へ変更|

元ファイルごとの名前、URL、bytes、SHA-256と変換物のハッシュは [sources.json](sources.json)。LFSは公式SHA-256、それ以外はGit blob IDに照合。USD、USDA、JSON、PNG、ライセンスの必要な部分を保存。元パッケージの完全な複製ではない。前作の [Poly Haven](https://polyhaven.com/license) はCC0。Wood Floor、Painted Plaster Wall、Studio Small 03の出所は [manifest.json](manifest.json)。Three.js r160は [MIT](vendor/LICENSE)。

## 変換の再現性

[技術解説](https://developer.nvidia.com/blog/building-simulation-ready-usd-3d-assets-in-nvidia-omniverse/) にある外観・物理・意味情報を分けて調査した。OpenUSD 25.11でルートUSDを合成。RootNode → Geometry → オブジェクト → Mesh の階層を辿り、base.usda、instances系、geometries.usd、materials.usda、Physicsとエンジン別payloadを確認。[使用レイヤーと各バリアント](evidence/layers.json)・[メッシュ調査](evidence/usd.txt)・[原本の物理数値](models/facts.json)

- 両素材とも metersPerUnit=1、kilogramsPerUnit=1、Z-up。ワールド変換を適用し、(x,y,z)を(x,z,−y)へ回転。底面の中心を原点に平行移動。拡大縮小なし。ベンチは幅1.52 m、奥行0.416 m、座面高0.45 m。箱は床座標 (−0.67,0,−0.26)、花瓶は (0.365,0.45,−0.83)。窓光による影に、底面からの距離を使った間接光減衰を加えた。固定位置用の近似。
- export.py で三角形・四角形を三角形化し、面ごとのUV・法線と材質サブセットを維持。UVのVを反転し接線を計算。LODは各1段のみ、形状の間引きなし。指標は描画用GLB。元USDの階層は単一メッシュと材質別プリミティブに集約。
- 箱は T_CubeBox_A01_Tile と T_CubeBox_A01_Trim の Albedo / Normal / ORM の6枚（各1024角）。花瓶は t_miscVase_a01 の alb / nor / orm の3枚（各2048角）。全9枚を512角JPEG、品質92、色差間引きなしで埋込。色はsRGB、法線とORMは非色データ、RをAO、Gを粗さ、Bを金属度とした。USD Preview Surfaceの接続を基に近似。MDL固有の見え方やガラス透過は再現していない。花瓶は原本の不透明材質を使った。
- src/load.js は今回の非圧縮GLB専用。Three.jsの標準PBRに渡す。箱3材質・花瓶1材質。原本の質量、衝突方式、重心、慣性、摩擦、反発、意味ラベルをGLBのnode.extrasに記録。rawUsdPhysicsZUp は原座標の記録であり、新しい座標系への物理変換は行っていない。一般的なGLBビューアではこの情報を使わない場合がある。

|モデル|幅×奥行×高さ cm|USD質量 kg|三角形|GLB|
|---|---|---:|---:|---:|
|[箱](models/box_cube_a06.glb)|41.32 × 41.36 × 41.77|1.524282|7,240|627,656 B|
|[花瓶](models/decor_vase_a01.glb)|12.50 × 12.50 × 25.00|4.827505|17,152|596,020 B|

GLB合計1,223,676 B。原本取得分の9.77%。元の物理情報を含むファイル群との比で、純粋な形状圧縮率には相当しない。自立HTMLは9,530,878 B。前作7,890,813 Bから1,640,065 B増。2点は起動時に両方ロードする。単体モードの起動も部屋の読み込みを含む。

## 物理の判定

|設定|箱|花瓶|
|---|---|---|
|初期合成|PhysX有効、sdf|3エンジン無効、convexDecomposition|
|MuJoCoだけ有効|convexHull|convexHull|
|Newtonだけ有効|none|convexDecomposition|
|PhysXだけ有効|sdf|sdf|

none はUSDの近似方式の値。衝突判定の有無そのものを示す値としては扱っていない。質量は選択を変えても同じ。単体の表示値は現物を量った値ではない。特に花瓶の4.83 kgはこの大きさに対し重く、実機の把持・安全計画に流用できる根拠はない。

- 箱の [physics.usda](data/box_cube_a06/simready_usd/payloads/Physics/physics.usda) はRobotics-Prop 3.1.0、2026-02-12の記録にAA.001、RB.MB.001、GSP.001の不合格。段ボールは密度689、動摩擦0.7、静摩擦0.7、反発0.40。ナイロンテープでは反発0.12。単体テストでは段ボール側を採用。
- 花瓶の [validation.json](data/decor_vase_a01/simready_usd/.simready/validation.json) はRobotics-Prop 3.2.0、2026-11-05。23項目のうち19件合格、FET_004系4件がpassed=false、いずれもblocking_failure=falseでoptional requirementsにRB.MB.001を記載。一方でinstances.usdaに4.0.0のプロファイル表記もあるため同一版として扱っていない。密度2600、動摩擦0.30、静摩擦0.35、反発0.05。以上は配布元の履歴で、公式バリデーターの再実行結果ではない。
- src/tour.js の trajectory は鉛直方向のみの独自計算。底面の最低点を地面と衝突させ、g=9.81 m/s²、初期高さ0.15 m、静止開始。原本の反発係数eで速度の符号を反転し、大きさをe倍にする。初回跳ね上がりの理論値は0.15×e²で箱24.00 mm、花瓶0.375 mm。表示は丸め、0.1 mm以下の跳ね返りで停止。PC・タッチとも2点の着地と床貫通なしを最終状態で確認。質量は参照値のみでこの式に影響しない。摩擦・回転・物体同士の衝突・割れ・把持は対象外。低FPSでは途中の動きが飛ぶ。

## 実測

[測定ログ](evidence/results.json)　Chromium 138.0.7204.0、WebGL 2、ANGLE Vulkan SwiftShaderによるCPU描画、DPR 1。ネットワーク無効。PCは1280×800、タッチは390×844のChromium模擬。各条件1回。同じ機材でもCPU負荷で変動する。

|モード|PC fps / calls / 三角形|タッチ模擬 fps / calls / 三角形|
|---|---:|---:|
|箱だけ|1.39 / 3 / 7,240|2.00 / 3 / 7,240|
|花瓶だけ|1.65 / 1 / 17,152|2.64 / 1 / 17,152|
|元の室内|0.39 / 48 / 11,500|1.16 / 46 / 10,900|
|配置後|0.38 / 52 / 35,892|0.79 / 50 / 35,292|

- 初期化 / 最初の読出し同期までの経過はPC 4.19 / 8.70秒、タッチ4.61 / 8.84秒。配置後→元室内→配置後の切替各1回はPC 2.75 / 2.87秒、タッチ1.11 / 1.12秒。クリックから2回の描画機会と1pxの同期読出しまで。実回線の転送時間は含まない。
- FPSは固定条件で10フレーム強制描画し最終読出しまで。通常は入力時だけ描画。callsは定常時の主描画で初期PMREMや影更新の別パスを含めない。追加コストは4 calls、24,392三角形。前作では比較画像をキャッシュしていたが今回は追加物で影が変わるため再描画方式。前作のキャッシュ切替時間と直比較できない。
- GPUメモリの追加概算は9枚×512²×4 B×ミップ4/3で約12 MiB、頂点・索引はGLB合計1.22 MB未満。落下時の768²影バッファは色と深度8 B仮定で約4.5 MiB。GPU確保量は未測定。次はiPhoneで実測し、影の解像度、描画倍率、低LOD、同視点の比較キャッシュを順に検討する。

[室内追加前](evidence/empty.png)・[追加後](evidence/combined.png)・[接写](evidence/detail.png)・[箱庭](evidence/diorama.png)・[単体の箱](evidence/box.png)・[花瓶](evidence/vase.png)・[底面](evidence/bottom.png)・[箱の着地](evidence/drop0.png)・[花瓶の着地](evidence/drop1.png)・[スマホ幅](evidence/mobile-combined.png)・[スマホ接写](evidence/mobile-detail.png)

## 改善履歴と再構築

- 当初GLBでは法線用の接線が未格納で、検証時に箱3件・花瓶1件の警告。UVから接線と符号を算出して格納した。最終Khronos glTF Validator 2.0.0-dev.3.10は [箱](evidence/box_cube_a06.glb.json)・[花瓶](evidence/decor_vase_a01.glb.json) ともエラー0、警告0。
- 箱は既定のPhysXが残るため、Newtonを追加するだけでは両方が有効となった。layers.pyでは選択外を明示的に無効化して再検証。最初の単体カメラは操作部に下端が重なったため視野を調整した。
- 展開後、Python 3の標準ライブラリだけで `python build.py` を実行すると同梱GLBから自立HTMLを再構築できる。別添HTMLならこの手順不要。SHA-256は `9c5a77f57a9ec8941a57c5ca61e4d460a8ec67b269cebf198a401e4c72abbed4`。
- USDから再変換する場合はコピー先の隔離環境で Python 3.12、usd-core 25.11、NumPy 2.3.5、Pillow 13.0.0を使用。audit.py、layers.py、export.py、build.pyの順。原本は同梱分で足りる。ネットワーク取得用take.pyとindexer.pyは通常不要。MDLは使わず、画像を含むUSD Preview Surfaceを参照した。validate.cjs はNodeと gltf-validator を使用。再計測にはPython版PlaywrightとChromium、必要に応じてCHROME_BINを指定し verify.py、compare.py を実行。測定記録は上書きされる。
- 開発の委任指定はGPT-6.3 Astra High。モデル切替なし。実際のモデル設定の独立照合、トークン実数・内訳・残量は不明（計測不可）。デモ実行時のAI呼出し0。前作の部屋・描画基盤・素材を再利用して再生成を省いた。

## 技術評価と保存案

[既存のNVIDIA評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-26-nvidia-simready-assets.md)（blob 1f9f7128a9c1）を参照。一次A++、二次A+、CANDIDATEを維持。既存記録への追加証拠として扱う。今回CONFIRMEDはこの2件の取得、USDの合成、GLB化、表示、簡易落下。UNVERIFIEDは物理エンジンの一致、iPhone実機、他モデルへの一般化。Poly Havenは面の質感を提供し、SimReadyは実寸の形と物理・意味情報を追加する。単純な箱形状だけなら自作の方が軽い。選別・ライセンス管理・変換の手間を考えると、曲面や材質境界、物理由来の情報が必要な小物から採用する価値が高い。

試作時点ではGitHubには書き込んでいない。以下は試作担当者の保存案であり、今回の承認対象は既存評価への追記と本報告書の2ファイルのみ。

1. 技術評価は development の既存 incubator/proposals/2026-12-26-nvidia-simready-assets.md に日付付きで上記の差分と実証へのリンクを追記。別の重複評価は作らない。
2. 実証は experiments/quality-root-prototype/3d/2026-12-26-lightwell-simready/REPORT.md を中心に、変換・再構築コード、出典、比較画像、計測JSONの最小構成。大きな原本・GLB・スクリーンショット一式はLibrary保管。GitHub用には相対リンクを保存範囲に合わせる。
3. 前作の候補 experiments/quality-root-prototype/3d/2026-12-26-poly-haven-miniature-room/REPORT.md とは相互に関連実証リンクを提案。既存パス確認と差分の承認まで保留。旧LightwellのローカルHTMLと旧配備用HTMLは前作のSHA-256に一致。旧サイト、既存ゲーム、黒板は変更なし。
4. 新規Sitesは所有者1名限定、グループ0、外部訪問者0を配備後に確認。配置URLでの本人セッションは未試験。ローカルの動作試験と同じHTMLを配備した。
