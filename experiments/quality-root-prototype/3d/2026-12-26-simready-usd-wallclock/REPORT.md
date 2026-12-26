# 掛け時計をUSDで読む ｜ Lightwell / Kōshi
2026-12-26 JST　短時間実証

**判定　形状は直接読める。配布時の入口から外観まで自動再現する試験は不合格。** 比較PNG（`Clock.png`、再現ZIP内） 左は幾何レイヤーを指定しただけ、右は同じメッシュに公式の色画像と手動補正を加えたもの。投影、縮尺、向き、照明を共通化。左はピンク単色で文字盤を再現できない。右では木枠、ローマ数字、時分針と小秒針が確認できる。

## 実測
[公式USDLoader](https://threejs.org/docs/pages/USDLoader.html) はUSD・USDA・USDC・USDZを案内。npm three 0.188.0 の正規アドオンで確認。今回の原本はUSDAと拡張子.usdのバイナリUSDC。USDZは仕様確認のみ。GLB化、flatten、USDZへの詰め直しは行っていない。配布ZIPは検証ファイル保管用。

1. root_usds.jsonの入口 sm_decor_wallClock_taiwanese_d01_01.usda をChromiumからloadAsync。完了してもメッシュ0。Nodeのparseでも同じ。base.usda、instances.usdaも個別に0。root → base → instances → geometries / materials という外部参照がある。現行ローダーの単独ファイル処理は空のアセット辞書でcomposeする。今回この参照連鎖は自動合成されなかった。
2. payloads/geometries.usd は PXR-USDC、2,536,552 B。直接5メッシュ（本体・ガラス・針3本）、位置、UV、法線を確認。外形約329 × 328 × 41 mm。ルートは1 m単位、Z上。初回は回転順を誤り側面が写った（Side.png）。ワールドY軸で正面へ修正。
3. materials.usda を個別にparseすると USDAParser.js で TypeError: Cannot set properties of undefined (setting 'custom bool pbr_needs_sync')。UsdPreviewSurfaceとMDL記述が共存する。全材質が読めないとの一般化はしない。
4. 右は本体に公式アルベドをsRGBで接続、ガラスを非表示、針に暗色を設定しbaseの原点差から配置を復元。法線・ORM画像、MDL、物理、可動、GLBとの比較は未検証。表示は静止。箱庭版は右の結果を旧Three.js用バッファにメモリ内でコピーし壁の高さ1.44 mに配置する追加試験。旧HTMLは編集せず複製。色画像は同じ。ブラウザの試験はPlaywrightのローカルファイル応答を使用。
5. 固定版9ファイル計22,033,228 B（色画像19,384,819 B含む、API一覧・ライブラリ別）。Git blobまたはLFSのハッシュを照合。詳細はtree.json、fetch.log、alb.log、probe.log、web2.log、wall.log、SHA256SUMS.txt。ZIPを展開しフォルダ内で python -m http.server 8000 --bind 127.0.0.1 を実行し http://127.0.0.1:8000/ と /wall.html を開く。file直開き不可。初回は画像の展開を待つ。閲覧用ファイルはローカル限定。

## 出典
[NVIDIA SimReady / decor_wallClock_taiwanese_d01](https://huggingface.co/datasets/nvidia/simready-assets/tree/c87614185fef57102b9c9dc1d44b5fa7a2a5d844/decor_wallClock_taiwanese_d01) 固定 c87614185fef57102b9c9dc1d44b5fa7a2a5d844。個別 .metadata/LICENSE.txt の [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) を確認。再利用時は作者、出典、許諾リンク、上記改変を表示し、推奨を示唆しない。Three.js MIT。室内は前作Kōshiの複製、木・壁・HDRIはPoly Haven CC0。既存サイト・GitHub変更なし。
実画面 Wall.png（`Wall.png`、再現ZIP内） で配置を確認。室内のA/Bボタンは前作キャビネット用。


## 関連評価・保存証跡
[SimReady技術評価](../../../../incubator/proposals/2026-12-26-nvidia-simready-assets.md) ／ [先行GLB変換実証](../2026-12-26-lightwell-simready/REPORT.md)。Codex GPT-6.3 Astra High指定、短時間試作（スレッド実行約296秒、素材・表示時間とは別）。開発トークン数は不明（計測不可）。追加購入・課金なし。成果物はClock-USD.zip（31,829,486 B、SHA-256 f32a1c62d79abd0f7f109c645b7fc35ea9a8cb242877b9b61f491c6e0f5bbdc7）、比較PNG、室内PNG、元REPORTとしてLibraryに保存。大容量原本・比較画像・コード・ログはZIP内に保管する。
