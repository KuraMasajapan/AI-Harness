# Lightwell ｜ Poly Havenで小さな部屋の質感をどこまで作れるか

2026-12-26 JST　•　独立試作 1.0　•　評価と実証の一体記録

[関連する技術評価（Poly Haven）](../../../../incubator/proposals/2026-12-26-poly-haven-pbr-assets.md)

**判定　素材は採用候補。スマホ向けの本番採用は改善して再検証。** 1Kの素材でも、最初の部屋から床板の継ぎ目や木の繊維、塗り壁のむらが見える。木らしさの大部分は色画像から来た。家具の重みや自然な奥行きには、実寸の形、角の丸み、窓の開口、脚元の影、環境の反射が効いた。全体が実写と見分けられないという判定はしていない。Aにも同じ造形と影が入るので、素材を加えたときの差だけをA→Bで確かめられる。

[本人限定で開く](https://lightwell-room-lab-km26.sunnysole15.chatgpt.site)　｜　[比較画像](Lightwell-ABC.png)　｜　[計測ログ](evidence/results.json)　｜　[事前計画](PLAN.md)

![同アングルの室内と接写](Lightwell-ABC.png)

## 試し方

1. PCでは別添の Lightwell.html を保存し、WebGL 2対応ブラウザで直接開く。file:// で外部通信なしの起動を確認。プレビューでスクリプトが動かないときはダウンロードして開く。スマホは本人限定URLをブラウザで開く方法を推奨。iOSのファイルプレビューでの動作は未確認。
2. 初期表示はC。まず「接写」でA→Bを交互に押し、右前の脚の左側にある床板を見る。次にCで座面の照りと床の反射を見る。PCの1・2・3にも対応。切替時にカメラ、ズーム、光の角度は維持される。
3. 「斜光」を左に動かすと日が低くなる。12〜56°の範囲で、窓の影が床から奥の壁へ移る。「箱庭」で開口と厚みを確認。ドラッグで回転、ホイールかピンチで拡大。右上の回転矢印で初期化。

## 事前条件と結果

|事前に決めた条件|結果|
|---|---|
|CC0原本と照合可能、原本10 MB以内、できれば5 MB|7件ともAPI記載のバイト数とMD5が一致。5.390 MBで必須合格、希望値を0.390 MB超過|
|同じ造形、同じカメラ、A/B同照明。1操作で切替、再取得なし|合格。両画面幅でカメラ行列16要素一致。A/Bの3灯の位置、色、強度一致。各6回の切替と全操作でHTTP(S)リクエスト0、ブラウザエラー0|
|木目と目地、斜光の凹凸・反射差、脚の接地、Cの光の差を確認。欠損・浮き・明瞭なUV破綻は失敗|指定視点で合格。床は明瞭、壁の凹凸は控えめ。脚直下と桟の下に影あり。斜光の法線差は小さい。極端な回転・倍率ではセット外も見える|
|モバイル幅とPCで入力確認|合格。PCのマウス・ホイール・キー、390×844のタップ・ドラッグ・2点ピンチ、光の調整、視点とリセットを確認|
|操作性は実機30fps以上・切替200ms以内|実機は判定保留。代替環境は初期位置の全12回が200ms以内。連続再描画は30fpsに未達|

## 実験の読み方

- **A 単色**　床は #806043、壁は #aba3a0、粗さは0.471と0.919。原本の色を約2.2乗で線形近似して平均し、粗さはGの平均。座面の色補正は全段階で共通。金物と窓枠は通して無地。
- **B 実素材**　同一の太陽光、半球光、窓際の補助光の下で、床・壁・座面だけにPoly Havenのマップを適用。Aからの差が素材の寄与。
- **C 実素材＋光**　Bに実写HDRIを加え、太陽の強度を3.85から6.5へ、色を暖色に調整。半球光は1.18から0.78、窓際の点光源は1.95から2.25。環境反射の係数は0.09。B→Cは複合効果。HDRI単独の寄与は下の個別テストで確認した。

### 見た目の差を数値で確認

元画像は1280×800のPNG。座標は左上原点、右と下の端を含まない。8bit輝度はPillowのL変換。値は画面上の変化量で、リアルさの点数ではない。

|比較対象|測ったもの|観察|
|---|---|---|
|接写 A / B / C|床 x200–630、y555–640 の水平方向の隣接画素差の絶対値平均|0.27 / 2.37 / 2.20。A→Bで縦に走る木目・目地が鮮明。領域平均は71.59 / 69.39 / 107.24で、AとBの明るさは近い|
|B と法線だけ無効|接写の床周辺 x150–1100、y500–650 の画素ごとの絶対差平均|0.45 / 255。目立つ溝の輪郭を変えるほどではない|
|B と色画像だけ|同上。法線とAOを無効、粗さを定数化|1.31 / 255。低い斜光の別領域 x150–1100、y460–650 では1.74 / 255。負荷を下げるときはこの簡略版が有力|
|C と同じ照明でHDRIだけを無効|同じ接写領域|48.40 / 255。床の反射に強い差。明るさ調整でも値は動くため、この値だけで優劣は決めない|

[室内A](evidence/A.png)・[B](evidence/B.png)・[C](evidence/C.png) ／ [接写A](evidence/CloseA.png)・[B](evidence/CloseB.png)・[C](evidence/CloseC.png) ／ [低い斜光A](evidence/LowA.png)・[B](evidence/LowB.png)・[C](evidence/LowC.png)・[色のみ](evidence/LowDiffuseOnly.png) ／ [法線なし](evidence/NoNormal.png)・[色のみ](evidence/DiffuseOnly.png)・[HDRIなし](evidence/NoHDR.png) ／ [箱庭](evidence/Diorama.png)・[スマホ幅](evidence/Mobile.png)

## 仕組みと限界

- 1単位を1mとした幅3.6、奥行3.2、高さ2.7mの2壁。窓の開口1.70×1.68m。ベンチは幅1.52、奥行0.416、座面高0.45m。小口を面取りした座板5枚、深緑の脚と真鍮色の金物を一つの家具にまとめた。床と座板の木目は異なる軸に合わせた。座板は床材の一部を再利用したため、本来の家具の木口・繊維とは異なる。
- [Three.js r160](https://github.com/mrdoob/three.js/tree/r160) の MeshStandardMaterial。src/room.js の pair・panel と床のUV処理で1タイルを木1.70m、塗り壁2.00mに設定。色はsRGBで解釈し、法線GLとARMは非色データ。ARMのRをAO、Gを粗さに共用。木と石膏の金属度は0に固定。GL法線はY反転なし、強さは床1、壁0.52、座面0.8。変位や視差で実際の形状を変えていない。[材質仕様](https://threejs.org/docs/pages/MeshStandardMaterial.html)
- [RGBELoader](https://github.com/mrdoob/three.js/blob/r160/examples/jsm/loaders/RGBELoader.js) で実写HDRを線形半精度として読み、[PMREMGenerator](https://github.com/mrdoob/three.js/blob/r160/src/extras/PMREMGenerator.js) で粗さ別の環境反射に変換。ACES Filmicで表示。窓外の白い面は露出した空を表す簡略表現。スタジオHDRIと窓の物理配置は一致しない。
- 実開口と窓桟の投影は1536角のPCF影。箱庭の外へ続く壁を影だけの形状で補う。surface のシェーダーで脚・壁際からの距離に応じ間接光を減衰し、接触影を補った。家具を動かす場合は座標の連動が必要。多重反射や室内の物理的な光輸送は未計算。
- 初回にA/B/CをすべてWebGLで描画。render は視点・光・解像度を変えると3枚のキャッシュを無効化する。変更後の各モード初回は再描画し、同じ条件での再表示は1 draw call。待機中は連続描画しない。画像生成、代替テクスチャ、外部CDN、ライブAPIは使わない。

## 実測と容量

Chromium 138.0.7204.0、WebGL 2、ANGLE Vulkan SwiftShader、4×MSAA、DPR 1。ネットワーク無効でfile://から実行。モバイル列はタッチ対応の同じChromiumによる幅の模擬。**iPhone、Safari、物理GPU、発熱、実回線経由の初回表示は未測定。**

|計測項目|1280×800|390×844|
|---|---:|---:|
|初期化完了 / 読出し同期までの経過秒|2.86 / 4.98|2.22 / 2.91|
|初期条件での切替中央値と範囲 ms|82.2（61.5〜112.1）|42.0（37.6〜63.3）|
|A / B / C 再描画 fps|2.86 / 2.25 / 1.17|8.64 / 5.69 / 3.03|
|室内の再描画 calls / 三角形数、3段階共通|48 / 11,500|41 / 9,400|
|同条件のキャッシュ表示 calls|1|1|
|推定GPU常駐量|約104 MiB|約72 MiB|

時刻はperformance.now基準。ロードは各1回、開始から初期化と最初の同期readPixelsまで。切替は実ボタンのclickから2回のrequestAnimationFrameと1pxの読出しまでをABC順で2周。パネル自体の表示遅延を含まない。FPSは各モード固定条件で12回強制再描画し、最後に読出し同期。新しい視点や角度で最初に開くモードにキャッシュの数値は適用できない。影更新・起動時のPMREM処理は定常描画のdraw callsに含めない。計測値は実機への換算不可。

GPU概算は6枚×1024²×RGBA8×ミップ4/3で32 MiB、PMREM 768×1024×8で6 MiB、影1536²×色深度計8で18 MiB、形状約1 MiB。さらに画素あたり4倍MSAA色深度32 B＋解決先4 B＋比較3枚12 Bを加算。初期のHDR展開約4 MiBと一時PMREM、ブラウザやドライバの複製、CPU上の画像とBase64は別。上限2.30M画素では同式で約162 MiB。実機の確保量は形式や中間バッファ次第。

原本 **5,390,242 bytes**、自立HTML **7,890,813 bytes**。HTMLは原本をBase64化しThree.js等を同梱。ZIPの原本・検証画像・ソースは実行時に別途転送されない。実行時のAI呼出し0、従量APIなし。追加の有料購入なし。開発側は委任指定 GPT-6.3 Astra High、モデル変更なし。実行モデル・推論レベル・呼出し回数の独立照合、入力・出力・キャッシュ・推論と合計トークン、残枠は不明（計測不可）。実行時の値とは区別した。一室と家具1点に限定し、追加素材とモデル生成を省いた。

## 失敗と対処

1. スタジオHDRIの係数0.66で座面と床が白く飛んだ。0.09に下げ、補助光と窓からの直射を分離。壁を越えた三角形の光漏れは影用の形状と影カメラ範囲で修正。
2. 分割した壁で窓下に筋が出た。穴付きの単一面と厚さを持つ外壁に変更。狭い画面でボタンが重なったため操作部を2段にした。
3. 全モードを毎回再描画した版の切替中央値は557 ms / 198 ms。3面の保持で改善したが、容量と初期化負荷が増えた。次は実機で解像度上限・影・マップ枚数を一つずつ減らす。機器差があるためこの測定だけで本番採用を決めない。
4. 環境のChromium本体が欠け、標準テスト配布先からも取得できなかったためテスト用の @sparticuz/chromium 138.0.2 を使用。デモに検証ブラウザは含めていない。

## 技術評価と保存の扱い

[research-dedup](https://github.com/KuraMasajapan/AI-Harness/blob/development/skills/research-dedup/SKILL.md) 運用版2026-12-19.1、blob 2e1f6d664b91。一次 **A++**（Mr.Dotsが直接持込の調査優先度として評価、Codex試作担当の独立所見A+）。ブラウザの小部屋に直結し、配布条件と実寸を先に確かめられる。二次 **A+ / CANDIDATE**（素材調達）。根拠は **CONFIRMED** が原本・条件・実描画、**UNVERIFIED** がiPhone実機と本番統合。現状の描画負荷を含む構成は改善して再検証。

単色は小容量だがAの床に木目が出ない。色のみの対照は床の外観をかなり保つので、端末の負荷が厳しいなら候補になる。自作なら反復と汚れを調整できるが、対応する法線と粗さを揃える制作工数が増える。Poly Havenは同じ位置の複数マップと実寸を無料で揃えられる。広い部屋では反復が見え、今回の屋外用の壁はきれいな新築内装に不向き。量産時は仕上げを選別し、縮尺・色管理・出所を素材ごとに保持する。隣接する別の無料素材集との画質優劣は未検証。

重複 **UNCONFIRMED**。development の research/TECHNOLOGY_DECISIONS.md で街並み制作の代替としてPoly Havenへの言及を確認。既定ブランチの名称検索、保存ファイルのタイトル検索も実施。Mr.Dotsは過去44ブランチの322件索引案、現行台帳、既定ブランチ検索、Airtable Harness Inboxの名称検索も確認。開発ブランチ全ファイル本文・未保存草稿の網羅照合は未実施。新規扱いは確定していない。GitHub書き込みなし。既存ゲーム、黒板、本番サイトは変更なし。本人限定の別サイトでowner 1件、外部訪問者0、グループ0を配備後に再確認。配備成功とURLはSitesで確認。本人のログイン環境での再生は未検証。

評価と実証は別々に保存し、評価は development の incubator/proposals/2026-12-26-poly-haven-pbr-assets.md、実証は experiments/quality-root-prototype/3d/2026-12-26-poly-haven-miniature-room/REPORT.md。大容量の原本、ソース、計測、比較画像は検証済みLibrary ZIPに残す。GitHub保存は本文・保存先のBOSS承認後に読み戻し検証。

## 原本とライセンス

[Poly Haven](https://polyhaven.com/) の [Wood Floor](https://polyhaven.com/a/wood_floor)（Dimitrios Savva）、[Painted Plaster Wall](https://polyhaven.com/a/painted_plaster_wall)（Amal Kumar）、[Studio Small 03](https://polyhaven.com/a/studio_small_03)（Greg Zaal）。[公式ライセンス](https://polyhaven.com/license) で素材本体は [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)。商用利用、加工、再配布可。サイトのロゴや紹介画像は対象に含めず、同梱なし。[API規約](https://github.com/Poly-Haven/Public-API/blob/master/ToS.md) に沿い、LightwellRoomLab/1.0 (private material study) をUser-Agentとして各IDの /info と /files を参照し必要な7ファイルだけ取得。ウェブページのスクレイピングなし。ライブAPIで表示する場合は提供元表示も必要。Three.jsと付属2モジュールはMIT。再配布時に vendor/LICENSE を維持。独自実装は本件の再利用用。第三者のライセンス表示を残す。

各リンクは配布原本。数値はbytes、ハッシュはSHA-256。[manifest.json](manifest.json) にMD5も記録。

- [painted_plaster_wall_diff_1k.jpg](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/painted_plaster_wall/painted_plaster_wall_diff_1k.jpg)　686,726　`440310f05af089f2c93353167573403cbc3f805948203237b5d26431eeb9e19c`
- [painted_plaster_wall_nor_gl_1k.jpg](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/painted_plaster_wall/painted_plaster_wall_nor_gl_1k.jpg)　900,461　`8eb01647d126eb5341e2c325821ad48c8ca11349dbef53447c95422c5d91cc9d`
- [painted_plaster_wall_arm_1k.jpg](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/painted_plaster_wall/painted_plaster_wall_arm_1k.jpg)　511,105　`2f13ed444e3e8f13087bca0890969d30795ed074bcfb11737d1ad6f5f0b53992`
- [studio_small_03_1k.hdr](https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/1k/studio_small_03_1k.hdr)　1,686,299　`30933d55e45f0795daf49f3cbefbe0e5ebcb821ee04fb0a2818c02ffc3938817`
- [wood_floor_arm_1k.jpg](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/wood_floor/wood_floor_arm_1k.jpg)　447,855　`a84d9457fa35a76cf8a41da8bcef55387230c6b236819de878799585eda76059`
- [wood_floor_diff_1k.jpg](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/wood_floor/wood_floor_diff_1k.jpg)　734,493　`2a1c07687b6dbb214c4b9213739c6d92d425f1f0fc8ab3ac157f105d78240789`
- [wood_floor_nor_gl_1k.jpg](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/wood_floor/wood_floor_nor_gl_1k.jpg)　423,303　`452247f0d0d1b7fc7f8324ff3b6ed60bcc6de1405f4284eeb8d9bce90d4939c2`

## 再現

ZIPを展開したフォルダで Python 3 の `python build.py` を実行するとオフラインで Lightwell.html を再作成できる。同一性照合用のHTML SHA-256 は `e5de36dbcd72875b007baf6f3c6fd7c3adf061b8e92650e9f6ed046c2e36e4a0`。別添HTMLをそのまま使う場合、ビルドもPythonも不要。

再測定は別コピーで行う。Python版PlaywrightとChromium、Pillow、NumPyを用意し、必要ならCHROME_BINに実行ファイルを指定する。verify.py、isolate.py、sheet.pyの順で実行。既存の検証結果を同名で更新する。比較画像の日本語にはNoto Sans CJK JPを使用。evidence/results.json は最終版、before-cache.json は改善前。元画像とコードを含むZIPでは相対リンクから証拠を参照できる。REPORT単体では別添の比較画像かZIPを参照。

## 原本保管・再現用アーカイブ（Mr.Dotsによる照合）

試作モデルは GPT-6.3 Astra、推論Highでタスク開始が確認されている。実行中の推論・トークン計測は未取得。元の報告書・原本・再構築ファイル・失敗証拠・比較画像・計測JSONはLightwell-source.zipに保管し、ZIP整合性テストに合格。本文中の相対リンクは同ZIPを展開したファイルを参照する（GitHubに画像や大容量原本を重複保存しない）。

- Lightwell-source.zip：21,128,732 bytes、SHA-256 `9fb5b9bef0671fde05b5a49d7d31cc202313645ff4dff88ff4157aec1df36c9e`
- Lightwell-ABC.png：1,126,202 bytes、SHA-256 `6a9c9c8c868faafbc1e06fac321da14635ff5ae5c55df6b085c5db2c8474d35d`
- Lightwell.html：7,890,813 bytes、SHA-256 `e5de36dbcd72875b007baf6f3c6fd7c3adf061b8e92650e9f6ed046c2e36e4a0`
- 元REPORT.md：16,552 bytes、SHA-256 `c80295a4ad244acdea0524312c54af8b0114c806ded3a874957173d06016a3a8`

いずれもLibrary保存済み。本人限定の実証サイトを確認し、比較PNGを目視確認した。一般公開や既存ゲームへの変更は行っていない。
