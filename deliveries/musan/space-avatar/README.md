# スペース用・執事むーさんの調整

元の軽量版 v12 の Tripo 素体を変形し、お腹・脇・足まわりを絞り、頭の輪郭を丸くしました。目は顔に沿う浅いドームにし、光沢、笑みの曲線、頬のピンクを参照画像に合わせて調整しています。顔の縁と露出した素体には、短い立体毛を高密度に配置しました。燕尾服は黒いウール、丸みのあるショールカラー、体に沿う前身頃、細長い左右の燕尾に仕立て、ウールの織り目を GLB 内の色・法線マップに収録しています。白いタオルは前腕に沿って折り返し、前に垂れる形に調整しました。

| 確認する箇所 | 画像 |
| --- | --- |
| IMG_4941 の正面・IMG_4914 の三面図と調整版 | [三面比較](../latest/previews/space-turnaround.jpg) |
| 同じ照明・カメラでの v12 と調整版 | [前後比較](../latest/previews/space-before-after.jpg) |
| 接地位置と高さを揃えた外形 | [シルエット重ね合わせ](../latest/previews/space-silhouette.jpg) |
| 目・口・頬・毛並み（正面・斜め・側面） | [顔の寄り](../latest/previews/space-face.jpg) |
| 背面の襟・織り目・燕尾の付け根 | [生地の寄り](../latest/previews/space-fabric.jpg) |
| PR #21 と比較した側面輪郭 | [側面輪郭](../latest/previews/space-side-contour.jpg) |
| 目・口・頬の測定値と側面位置 | [顔のランドマーク](../latest/previews/space-face-landmarks.jpg) |

[スペース用 GLB](../latest/models/musan-butler-refined.glb) は 10 MB 以下で、テクスチャはすべて内包しています。v12 と足元原点・配置・縮尺を共有します。着せ替え用モデルと衣装、旧 v12 は変更していません。

正面は [IMG_4941](reference/IMG_4941.webp)、側面と背面は執事服 ZIP 内の `reference/IMG_4914.png` を参照しています。シルエットはタオルなどの小物を含む目安で、顔や生地の一致率ではありません。元絵の密な長い毛と完全に同じではなく、GLB は軽量な短い立体毛とノーマルマップで表現しています。印象は照明とビューアーに依存します。Muse・iPhone 上での表示や歩行リグは未検証・未実装です。

## 再制作

このディレクトリで Python 3.11 と Linux の DejaVu Sans フォントを使用します。

```sh
python -m pip install -r ../butler-outfit/requirements-build.txt
OPENBLAS_NUM_THREADS=1 python build.py
git show 7455486:deliveries/musan/latest/models/musan-butler-refined.glb > /path/to/pr21.glb
python review.py --work /path/to/review-work --samples 20 --merged /path/to/pr21.glb
python verify.py --update-manifest
```

`build.py` は v12 を直接読み込みます。袖・身頃・燕尾は固定点を設けて素体の上で布シミュレーションを行い、結果を静的メッシュとして出力します。`review.py` は配布 GLB を再インポートしてレンダーします。`--merged` は側面輪郭と顔の測定画像を生成するための比較元です。`verify.py` は容量、自己完結性、元の素体の三角形数、新しい毛の三角形数、マテリアル、配置、マニフェストを検査します。マニフェストを更新せず検査する場合は `python verify.py` を実行します。
