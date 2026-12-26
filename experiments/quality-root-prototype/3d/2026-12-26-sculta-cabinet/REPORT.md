# Kōshi ｜ Sculta製の格子棚をLightwellで試す

2026-12-26 JST　／　独立試作　／　[評価](#decision) ・ [形状実証](#proof) ・ [木材比較](#wood) ・ [Colab](#colab) ・ [再現](#build)

<a id="decision"></a>
## 評価

**寸法を指定できる家具にはScultaを採用候補とする。無料GPUで設計まで省力化できるかは保留。** この棚では設計済みの数値とテンプレートから、CPUだけで約0.19秒でGLBを出力できた。再生成ごとの推論APIは不要。棚を設計した時間、検査、木材の加工、画面表示は別工程。非力なPCでの速度、他の家具での成功率、手作業や従量料金の削減率は未測定。

Aの段階で格子越しに棚板が見え、つまみと面取りに光が当たる。Bでは横桟の年輪と縦格子の繊維が分かれ、窓際の床やベンチとの質感の差が縮まった。**手元で回す商品見本にはB、遠景専用なら軽いAも選択肢。** 今回は部屋で使う画像を共用できるのでBを初期表示とした。既存の評価草案のSculta優先検証 A+ を支持する限定的な実証。35B構成の評価を上げる根拠は得ていない。

自立HTML（`Koshi.html`、実証アーカイブ内） ・ 比較画像（`Koshi-Comparison.png`、実証アーカイブ内） ・ 周囲8方向と上下（`evidence/turntable.png`、実証アーカイブ内） ・ 配置前（`evidence/empty.png`、実証アーカイブ内） ・ 配置後（`evidence/roomB.png`、実証アーカイブ内） ・ 事前基準（`PLAN.md`、実証アーカイブ内）

比較画像：Koshi-Comparison.png（実証アーカイブ内）

### 試し方

HTMLをダウンロードし、WebGL 2対応のChrome等で直接開く。プレビューでスクリプトが制限される場合は保存したファイルをブラウザで開く。サーバーや外部素材読み込みは不要。「単体」でドラッグして底まで回し、「室内」「接写」「箱庭」で距離を変える。下部ボタンかA/Bキーで材質を切り替える。ホイールまたはピンチで拡大。光の角度を調整した後も同条件で比較できる。「家具を隠す」で追加前の室内に戻り、右上の矢印で現在の視点と光を初期化する。iOSのファイルプレビューとiPhone実機は未確認。

<a id="proof"></a>
## 形状実証

原本GLB（`Koshi.glb`、実証アーカイブ内） ・ 入力（`Koshi.sculta`、実証アーカイブ内） ・ Sculta内蔵CPUプレビュー（`evidence/Sculta-CPU.png`、実証アーカイブ内） ・ CLI記録（`sculta.log`、実証アーカイブ内） ・ 検査値（`metrics.json`、実証アーカイブ内）

設計は本試作用に作成。ミリメートルで板・角材・円柱を定義し、各部材に面取りと材質を指定。Linux x86-64の隔離ディレクトリで公式CLIの eval --strict --no-fs --scene --out Koshi.glb Koshi.sculta を使用。GLBはメートル単位、Yが上。原本は後処理をしていない。

| 判定項目 | 実測と評価 |
|---|---|
| 外寸・接地誤差1 mm以内 | 幅650 × 高さ750 × 奥行380 mm（取っ手を含む）。脚4本の最下点はすべて0 mm。合格 |
| 格子と金具 | 厚さ12、幅11、高さ514 mmの独立した縦格子20本、横桟6本、両扉のつまみ2個と軸、蝶番位置の金具4個。静的モデル |
| 角・面 | 天板4 mm、格子1.1 mmの面取り。53部品に斜めの法線。7,948三角形、退化0。CLIで各部品WT=ok、NM=0、B=0。組立後の単一閉曲面、開閉、耐荷重、実製造は評価外 |
| 構造と向き | 原本（`evidence/validator.json`、実証アーカイブ内） と 木材版（`evidence/validator-wood.json`、実証アーカイブ内） のKhronos glTF Validatorはエラー・警告各0。周囲45°刻みと上下で欠落・浮きは見当たらない。背板と底は暗く、木目は正面より読み取りにくい |
| 同一性 | 5出力でSHA-256一致。別途ノートブックのCPU出力も一致。2種類のGLBで法線、三角形順、部品別材質番号一致。座標成分の最大差は変換丸めの0.000030 mm以下 |

### 時間・環境・消費

Dot側の代替環境でLinux x86-64、Xeon Platinum 8573C、Python 3.12.16。CLI起動から出力終了まで5回、188.50 / 189.24 / 153.62 / 102.86 / 259.73 ms、中央値 **188.50 ms**。毎回別プロセス、ダウンロードとPython検査を除く。初期49部品案の値は採用していない。ノートブックは別にCPU3回で中央値215.32 ms、内蔵プレビュー98.4 ms。開発担当は依頼指定のCodex GPT-6.3 Astra High。実行基盤上の詳細なモデル識別値と開発の入力・出力・キャッシュ別トークン数は、この環境から取得できず不明。CPUのGLB生成とHTML再生はAIを呼び出さない。Qwen推論は未実行。追加購入、有料APIの利用、常駐サービス、新規公開はなし。

<a id="wood"></a>
## 木材比較

木材版GLB（`Koshi-Wood.glb`、実証アーカイブ内） ・ 差分処理（`finish.py`、実証アーカイブ内） ・ UV方向（`evidence/grain.json`、実証アーカイブ内） ・ 原本との照合（`evidence/audit.txt`、実証アーカイブ内） ・ ブラウザ試験（`evidence/web.json`、実証アーカイブ内）

- **A** はSculta入力で指定した色、粗さ、金属度を保持。無指定時の既定色や内蔵レンダラーの画像を意味しない。HTMLでは原本の位置を展開し、A/Bで同じThree.jsメッシュとカメラを共用する。
- **B** は木部に1K Wood Floorを加えた派生物。DiffuseはsRGB。OpenGL法線とARMは非カラー。RはAO、Gは粗さ、Bは金属度係数0の木部なので無効。別の粗さ画像は重ねない。オークを基準に縁材や内側の色の差を残す。真鍮は共通。変位なし。1辺1.7 mの平面投影で部材ごとに開始位置をずらし、格子、脚、扉縦枠、側板、背板は縦、棚と横桟、天板は幅方向。面ごとにUVと接線を付与。床板由来の切れ目が側板や縦枠の途中にも出る。木口の連続性を求める製品写真には専用木材が望ましい。
- 旧Lightwellの部屋・ベンチ・窓と環境光を複製し、左奥に原寸で配置。足元の近似接触影と影マップを併用。室内の太陽高度33°、Studio Small 03、ACES。単体は専用背景と補助光。各画角内でA/Bのカメラ行列、投影、光源、形状ID、描画数が一致。単体と室内は別の照明。
- 比較PNGは実際の画面から左右同じ範囲を切り出したもの。元の矩形内でRGBいずれかが8/255以上変わった画素は単体25.37%、接写35.39%、室内3.35%。画面占有率に依存する差の範囲で、品質の向上率ではない。色・凹凸・粗さ・AOを一括で比較し、個別の寄与は未分離。

| 配布物 | バイト | 内容 |
|---|---:|---|
| 原本 | 969,912 | 標準材質と立体形状 |
| 木材版 | 2,556,200 | +1,586,288。3画像1,605,651 Bを埋め込み、頂点・索引の持ち方も変更 |
| 自立HTML | 9,160,928 | 部屋、HDRI、Three.js、家具、両材質。木材画像は部屋と共有し追加取得0 B |

PC 1100×720と模擬タッチ390×844のChromium 138 / SwiftShaderで file:// をオフライン起動。描画要求後のreadyまで各1回4.394秒、3.845秒。画面への表示完了時刻とは異なる。HTTP要求・ページエラーとも0。PCでは単体54 calls / 7,950三角形（影受け面込み）、室内102 / 19,460、追加前49 / 11,512。描画本体のみ。連続12回の微小な視点変更は単体55.0、室内6.34回/秒。短時間の要求処理速度で実機の持続FPSには使えない。室内の滑らかさは要改善。待機時は連続描画しない。マウス回転、ホイール、キー、タップ、1指回転、2指拡大、照明、リセットを確認。モバイル室内（`evidence/phone-roomB.png`、実証アーカイブ内） ・ 全景（`evidence/allB.png`、実証アーカイブ内）

<a id="colab"></a>
## Colabと小型モデル

Colabに保存済みのノート（個人用URLは非掲載） ・ 配布用ノート（`Koshi-Sculta.ipynb`、実証アーカイブ内） ・ ローカル全セル試験（`evidence/notebook-local.txt`、実証アーカイブ内） ・ 手入力の復元試験（`evidence/restore-local.txt`、実証アーカイブ内）

**Colab実測はCPU、GPUともなし。** 無料アカウントの表示で残り0コンピューティングユニット、無料資源の保証なし。T4を選択して全セルを実行する操作は、有料または利用不可の計算資源に接続する可能性があるため自動承認審査で拒否。未接続を確認しCPU設定へ戻した。0ユニットという表示だけで無料GPUが使えないとは断定できない。[利用条件と変動する割当](https://research.google.com/colaboratory/faq.html)

1. 無料CPUのまま順に実行。初回は公式CLIアーカイブ約6.75 MBを取得して照合する。ローカルでは検証済みアーカイブを配置して全コードセルを実行。ノート形式も検証済み。PyTorchなしのため NO_TORCH で推論をスキップした。
2. 無料GPUを利用できる場合だけGPUランタイムで再実行。PyTorch、Transformers、CUDAが必要。空きVRAMとディスク各5 GiB以上を事前確認。公式 [Qwen2.5-Coder-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/tree/2e1fd397ee46e1388853d2af2c993145b0f1098a) の固定リビジョン、約3.09 GBのsafetensors、trust_remote_code=False。未ダウンロード。35Bは対象外。モデル読込時間、推論時間、入出力トークン数、結果を実行時に記録する。ライブラリの版差やGPU割当、JSON生成成功は未確認。
3. 生成可能なのは格子幅9〜14 mm、脚高100〜135 mm、各扉の横桟2〜4本、つまみ半径11〜14 mmの4整数。最大96生成トークン、256文字以内、重複や余分なキーも拒否する。固定テンプレートだけがSculta構文を組み立てる。モデル出力のコード、パス、指示は実行しない。不正入力7件をローカルで拒否。不正な推論は失敗として保存し、基準版で置き換えない。
4. 最後の koshi-results.zip を保存。接続中は検査済み出力を再使用。再起動後は保存した qwen-params.json を /content に置けば再推論なしで復元できる。手入力の9 / 128 / 2 / 12で復元と再実行を確認し、51部品の別形状ができた。これは検査データ。Qwenの生成品質を示す結果ではない。

<a id="build"></a>
## 再構築と失敗の記録

ZIPを別ディレクトリに複製して実行。計測ログが更新されるため配布原本を残す。既存GLBからなら下の2行目からでよい。再構築試験（`evidence/rebuild.txt`、実証アーカイブ内） ではアーカイブを事前配置し、入力スクリプト・両GLB・HTMLのSHA-256がすべて一致。記録した容量はこの試験ログを含める前のZIPの値。Linux x86-64、Python 3.12、NumPy 2.3.5。CLIは同梱せず初回に固定版だけ取得。

```sh
python run.py
python finish.py
python build.py
python audit.py
```

audit.py はPillowも使用。Khronos検査はNode環境で gltf-validator@2.0.0-dev.3.10 を用意し node verify.cjs と node verify.cjs Koshi-Wood.glb evidence/validator-wood.json を実行。画面試験はPython PlaywrightのChromiumを用意し、必要なら CHROME_BIN を指定して python qa.py、続けて python compare.py。ノート試験はnbformatとIPython、取得済みの公式アーカイブをtoolsに置き python ntest.py と python restore_test.py。再ビルド時のSHA-256照合対象は ファイル一覧（`SHA256SUMS.txt`、実証アーカイブ内）。

- 失敗した出力（`evidence/failure-no-scene.png`、実証アーカイブ内） は --scene を省き最後の棚板だけを出力した。--scene にファイル名を直接続けても出力指定にならず、--out を併用。寸法検査で節点の平行移動を無視した誤判定も修正。
- 初案では扉と側板の間に隙間があり、金具4個を追加した。固定表示専用。初期の室内構図はベンチが扉を隠すため視点を正面寄りに調整した。接写ではUIが脚元にかかるため接地は単体と室内で確認する。
- 原本と木材版でGLB内の画像と材質を分離。HTMLは原本の材質係数と共通形状を埋め込み動的に切り替える。汎用ビューアの光やトーン処理の違いでGLB単独の見え方は変わる。

### 出典と保存方針

[Sculta v0.5.1](https://github.com/wrong-nebula/sculta/releases/tag/v0.5.1) ・ [GPL-3.0-or-laterの宣言](https://github.com/wrong-nebula/sculta/blob/v0.5.1/Cargo.toml) ・ [言語仕様](https://github.com/wrong-nebula/sculta/blob/v0.5.1/docs/reference/language-and-formats.md) ・ 公開チェックサム（`tools/sculta-linux-x86_64-musl.sha256`、実証アーカイブ内）。アーカイブのSHA-256は 21dab1a66b001a521b266c1b82877d50501f5e684f0ff15185d5ae989104d10d、抽出CLIは d3bc1158380f010875fdbbeee04011630f69a3f8369b557be520b28473fac797。エンジンのライセンスを生成モデルのライセンスとして記載していない。

[Wood Floor](https://polyhaven.com/a/wood_floor)（Dimitrios Savva）、[Painted Plaster Wall](https://polyhaven.com/a/painted_plaster_wall)（Amal Kumar）、[Studio Small 03](https://polyhaven.com/a/studio_small_03)（Greg Zaal）。[Poly HavenのCC0素材](https://polyhaven.com/license) を前作から再利用。新規一括取得なし。素材名、元URL、容量、ハッシュ（`manifest.json`、実証アーカイブ内） ・ Three.js r160 MIT（`vendor/LICENSE`、実証アーカイブ内）。

前作Lightwell とSimReady版は変更せず、別HTMLで納品。旧HTMLのハッシュ一致を確認。GitHubへの書き込みなし。評価重複の網羅確認は未了。関連する技術評価は [Sculta × Qwen4](../../../../incubator/proposals/2026-12-26-sculta-local-3d-modeling.md)。前作の関連記録：[Poly Haven箱庭](../2026-12-26-poly-haven-miniature-room/REPORT.md)、[SimReady箱庭](../2026-12-26-lightwell-simready/REPORT.md)。元GLB、木材版GLB、比較PNG、ノートブック、コード、検査ログは保存済みの Kōshi 実証アーカイブ（Koshi-source.zip）に収録し、個人用URLと大きなファイルは公開リポジトリへ掲載しない。
