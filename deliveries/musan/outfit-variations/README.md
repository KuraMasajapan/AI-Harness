# むーさん — 執事服バリエーション

[比較プレビュー（元の v12 と新作 3 種）](../latest/previews/butler-outfit-variations.png)

| 衣装 | デザイン | スペース用 GLB |
| --- | --- | --- |
| Midnight Service | 紺の燕尾服、シャンパン色の蝶ネクタイ、銀のボタン | [ダウンロード](../latest/models/musan-butler-midnight-service.glb)（7.95 MB） |
| Garden Reception | 深緑の燕尾服、琥珀色の蝶ネクタイ、真鍮色のボタン | [ダウンロード](../latest/models/musan-butler-garden-reception.glb)（7.95 MB） |
| Ivory Gala | アイボリーの燕尾服、チャコールの襟、ボルドーの蝶ネクタイ | [ダウンロード](../latest/models/musan-butler-ivory-gala.glb)（7.95 MB） |

元の v12 の Tripo 素体・顔・毛並み、白いタオル、インカムを維持した衣装違いです。比較用 v12 の蝶ネクタイは元データどおり黒で、Ivory Gala で依頼のボルドーを使用しています。
各 GLB は素体込みで、そのまま [既存の v12 と同じ配置・縮尺](../latest/scene-placement.json)で使えます（静止姿勢、リグなし）。Muse 実機での表示は未確認です。

## 再制作

リポジトリのルートで実行します。GLB は素材データだけを更新し、元のバイナリチャンクはそのままコピーします。比較 PNG は出力された GLB を Blender で読み込んでレンダリングします。

```sh
python3.11 -m pip install -r deliveries/musan/butler-outfit/requirements-build.txt
python3.11 -B deliveries/musan/outfit-variations/build.py
python3.11 -B deliveries/musan/outfit-variations/review.py
python3.11 -B -m unittest discover -s tests -p 'test_musan_outfit_variations.py'
```
