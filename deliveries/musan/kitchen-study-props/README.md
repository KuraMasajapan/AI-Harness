# Kitchen-study — props and balance

## 差し替えるもの

`models/kitchen-study-props.glb` は部屋だけです（約8.6 MB、10 MiB未満）。既存の部屋GLBと置き換えてください。
むーさん本体は含みません。キャラクターは [`latest/scene-placement.json`](../latest/scene-placement.json) の指定どおりに重ねます。
プレビューの縮尺確認には元の `musan-butler-detail-v12.glb` を使っています。調整版 `musan-butler-refined.glb` も同じ配置・縮尺です。
配置・縮尺はそのままで使えます。中央の空き領域は維持しています。

ベースは [`latest/models/kitchen-study.glb`](../latest/models/kitchen-study.glb)（refined版、SHA-256 `f9d2ec80…`）です。
部屋の構造・家具・材質・4灯はそのまま残し、小物だけを足しています。
重いマスターはありません。refined版GLBが原本で、`build_props.py` で同じ結果を再生成できます。

## 今回の変更

- **中央:** むーさんの立ち位置に楕円のラグを敷き、空いていた床の中心を作りました。動線の予約領域には家具を置いていません。
- **奥の壁:** 冷蔵庫とベッドの間の空き壁に、収納かご付きの低いサイドボードを追加。上にポトスの鉢、本と蝋燭、ドライフラワーの花瓶を置きました。
- **床と壁:** 冷蔵庫横にモンステラの鉢、その上に壁掛け時計を追加しました。
- **ベッド側:** 壁に額絵2枚、ナイトスタンドに本と蝋燭を置きました。
- **お茶の角:** ティーテーブルに急須、床に低い座布団を置きました。
- **キッチン:** 鍋の横にケトル、壁に調理器具の掛け棒（へら・お玉・木べら）、保存容器3つ、窓辺にハーブの鉢3つを追加しました。
- **書斎:** 机に本の山とお茶の入ったマグ、ペン立てを追加しました。

新しい小物は既存の材質（木・リネン・釉薬・真鍮）を共有し、色は部屋にある紫・セージ・からし色に揃えています。
- **植物:** どれも実在する品種に寄せ、茎と1枚ずつの葉で作っています。床はモンステラ・デリシオーサ（長い葉柄、縁の切れ込みと葉脈沿いの穴、切れ込みのまだない若葉、気根1本）、サイドボードは黄緑の斑が入ったゴールデンポトスが鉢から垂れ、窓辺は対生葉のバジル、ベッド棚は元の部屋の葉の塊と花穂を外して細い茎と粒の花穂のラベンダーに置き換えました。

大きさはむーさん（縮尺1.15）と既存家具に合わせ、下書きで大きすぎた床の植物を縮め、スリッパは外しました。
小物はすべて実メッシュへのレイキャストで天板・床の上に置いています。

## 容量と検証

| 項目 | 値 |
| --- | --- |
| 部屋GLB | 8,645,360 bytes（約8.6 MB） |
| 追加した小物の三角形 | 35,362 |
| 部屋全体の三角形 | 131,579 |
| メッシュ / 材質 / 画像 | 86 / 40 / 26 |
| 外部参照URI | 0 |

小物は区画と材質ごとに結合し、描画呼び出しの増加を抑えています。
実GLBの再取り込み、中央床への家具のはみ出しなし、元v12のバイト一致、4灯の保持を確認しました。
ファイルのSHA-256と検証結果は [`manifest.json`](manifest.json) にあります。

**Museへの反映、iPhoneでの表示・FPS・GPUメモリは未確認です。**
画像は納品GLBを再取り込んだオフラインのCyclesレンダーで、Museのスクリーンショットではありません。

## プレビュー

| 画像 | 内容 |
| --- | --- |
| [wide-room](previews/wide-room.jpg) | 全景 |
| [musan-scale](previews/musan-scale.jpg) | むーさんと小物・家具の縮尺 |
| [interior](previews/interior.jpg) / [evening-interior](previews/evening-interior.jpg) | 室内視点・夕方照明 |
| [floor-clearance](previews/floor-clearance.jpg) | 中央の空き領域 |
| [back-wall-detail](previews/back-wall-detail.jpg) | 奥の壁のサイドボード |
| [bed-tea-corner](previews/bed-tea-corner.jpg) | ベッドとお茶の角 |
| [kitchen-detail](previews/kitchen-detail.jpg) | キッチン |
| [study-detail](previews/study-detail.jpg) / [desk-detail](previews/desk-detail.jpg) | 書斎 |
| [plant-detail](previews/plant-detail.jpg) / [lavender-shelf](previews/lavender-shelf.jpg) | 植物の寄り |

![全景](previews/wide-room.jpg)
![むーさんとの縮尺](previews/musan-scale.jpg)

## 再制作

Python 3.11と [`kitchen-study-wide/requirements-build.txt`](../kitchen-study-wide/requirements-build.txt) の依存を使います。

1. `python build_props.py` で `work/kitchen-study-props.glb` と `work/build-props.json` を作ります。
2. `python review_props.py` でプレビューと検証（`work/verification-materials.json`）を作ります。`--view <名前>` で1枚だけ、`--quick` で低品質の下書きになります。
3. `python package_props.py` で `models/`、`previews/`、`manifest.json` を更新します。
