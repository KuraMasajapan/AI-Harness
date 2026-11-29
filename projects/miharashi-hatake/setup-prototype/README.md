# 田畑セットアップ試作

`docs/setup-flow.md` のステップ0〜7を動かせる静的プロトタイプ。バックエンド不要。

## 起動

```bash
cd projects/miharashi-hatake/setup-prototype
python3 -m http.server 8000
# → http://localhost:8000
```

## 使っている外部サービス（すべて無料）

| 用途 | サービス | 備考 |
|---|---|---|
| 地図タイル・空中写真 | 地理院タイル | 出典明記で無料 |
| 標高 | 地理院 標高API | 同上。プレビューで高低差確認に使用 |
| 農地候補 | WAGRI 筆ポリゴンAPI | 要アクセストークン（利用者登録で無料発行）。ステップ1の入力欄に設定 |
| 農地候補（補完） | OpenStreetMap Overpass | `landuse=farmland/meadow/orchard`、複数ミラーにフォールバック |

※ 候補取得APIが使えなくても手描き登録だけで全部進められる設計。

## 結果データ

完了時に `console.log` に拠点＋区画（ポリゴン・種類・畝数・面積・標高）をJSONで出力。バックエンド接続は後工程。
