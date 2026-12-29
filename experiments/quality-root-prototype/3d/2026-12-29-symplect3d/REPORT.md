# symplect3d v0.3.0 ｜ CPU 実証記録

2026-12-29 JST ｜ [技術評価](../../../../incubator/proposals/2026-12-29-symplect3d.md) ｜ 判定は静止画の材質検証に限り合格

## 対象と実行環境

[公式 v0.3.0](https://github.com/tuzuminami/symplect3d/tree/02f20da7fcde552f25ce2145ee712f163c59c13a) と [公式 v0.2.0](https://github.com/tuzuminami/symplect3d/tree/ad3ac76308cbbfdf837d1a359b6087886e584108) のタグをコミットまで照合。Dot クラウドの独立領域、Linux x86_64、AMD EPYC 9V74、Rust/Cargo 1.85.1、既定 CPU/Rayon。Rust 未導入のため公式配布物の SHA-256 照合後に専用領域に展開した。両 Cargo.lock の差は本体版のみ。直接依存は crc32fast、glam、png、rayon。ルート build.rs はなく、v0.3.0 の別ベンチ用 build.rs は対象外。依存のビルドスクリプトと対象経路を点検し、通信処理は見当たらず、取得後は Cargo オフラインでビルドした。完全な安全監査は行っていない。

## 実行と判定基準

CPU で実画像が得られ、QA 合格、同条件比較と再現手順があること。スレッド比較は PNG と状態の一致、濡れ比較は形状・状態・Clay の一致と Beauty の変化を確認する。

~~~bash
export CARGO_NET_OFFLINE=true
RAYON_NUM_THREADS=1 cargo run --release --locked --example garden_slug -- 1 320 180 1 out/smoke
RAYON_NUM_THREADS=1 target/release/examples/garden_slug 1 640 360 4 out/wet1
RAYON_NUM_THREADS=2 target/release/examples/garden_slug 1 640 360 4 out/wet2
~~~

各版のルートで cargo build --release --locked --bin symplect3d を事前実行。版間は RAYON_NUM_THREADS=1 で target/release/symplect3d render --scene pole --width 640 --height 360 --samples 1 --frame 0 --frames 1 --fps 30 --pass both --out DIR --qa-json DIR/qa.json を毎回別の DIR へ出力。初回以外の壁時計は起動から終了、CPU 秒は wait4 の user＋system、最大 RSS は KiB。初期化、QA、PNG 保存を含み、ビルドを除外した。

## CONFIRMED ｜ 実測

320×180・1 spp の公式例を目視確認。内部描画 3,551 ms、形状 34c71bbffbbbbba3。全 10 実行で QA 合格、geometry_parity_mismatch_px と clay_max_chroma_diff は 0。以下は 640×360、フレーム 0。上 3 行は各 1 回、下 2 行は旧→新を 3 組交互に実行した指標別中央値。

| 場面 | spp | スレッド | 壁時計秒 | CPU 秒 | 最大 RSS |
|---|---:|---:|---:|---:|---:|
| garden_slug 濡れ 0.8 | 4 | 1 | 69.463178 | 69.102788 | 5,788 |
| garden_slug 濡れ 0.8 | 4 | 2 | 31.749084 | 62.830318 | 6,060 |
| garden_slug 濡れ 0.0 | 4 | 2 | 30.756951 | 61.014072 | 5,784 |
| pole v0.2.0 | 1 | 1 | 0.350759 | 0.350025 | 5,284 |
| pole v0.3.0 | 1 | 1 | 0.210022 | 0.209128 | 5,964 |

### 形状を固定した質感比較

[Garden::wrinkles と skin](https://github.com/tuzuminami/symplect3d/blob/02f20da7fcde552f25ce2145ee712f163c59c13a/examples/garden_slug.rs#L64-L116) は体表座標のノイズから法線をずらし、組織の散乱と光沢を重ねる。背中に縦筋と白い艶が見え、Clay では細かい筋が消える。微細な凹凸をすべて実形状で作った証拠ではない。

[石の設定 177 行目](https://github.com/tuzuminami/symplect3d/blob/02f20da7fcde552f25ce2145ee712f163c59c13a/examples/garden_slug.rs#L165-L203) の wet_sand_material(p, 0.8) を別名の例で 0.0 に変更した。石の色は呼び出し側で上書きされるため、[材質関数](https://github.com/tuzuminami/symplect3d/blob/02f20da7fcde552f25ce2145ee712f163c59c13a/src/material.rs#L276-L287) で有効な差は粗さ 0.244→0.82 と鏡面反射 0.08→0.04。皮膚と粘液の設定、照明、視点、サンプル位置を固定。乱数シード引数はなく、[4 spp は固定 2×2](https://github.com/tuzuminami/symplect3d/blob/02f20da7fcde552f25ce2145ee712f163c59c13a/src/render.rs#L689-L705)。左下の石の明るい反射が弱まり、Beauty の 214,747／230,400 画素が変化した。石が皮膚に映るため変化は石の画素に限らない。粘液の筋は残る。

3 条件で [形状](https://github.com/tuzuminami/symplect3d/blob/02f20da7fcde552f25ce2145ee712f163c59c13a/src/render.rs#L1562-L1586) f4a8c4f1e40f58a6、[液膜](https://github.com/tuzuminami/symplect3d/blob/02f20da7fcde552f25ce2145ee712f163c59c13a/src/film.rs#L382-L397) ce54da315b1137d0、移動距離の生ビット 3fc477cdaa9f23fd が一致。形状は表面 ID と 0.1 mm 刻みの深度。公式例の 1／2 スレッドで Beauty と Clay の PNG は各々同一。濡れ変更でも Clay は同一。壁時計の 54.3% 短縮は単発の観測。

### 版間の差

pole の全 6 回で形状 d3ae9c45d33a497d が一致し、版内では両 PNG が毎回同一。版間は Beauty が 5,004 画素（最大 88 階調）、Clay が 6 画素（最大 1 階調）異なる。壁時計 40.1% 短縮、CPU 秒 40.3% 短縮、最大 RSS 12.9% 増。光沢・影に物理修正があり、同画質の速度保証や他場面への外挿はできない。

## 限界と再利用

**SINGLE REPORT**　[作者報告](https://github.com/tuzuminami/symplect3d/blob/02f20da7fcde552f25ce2145ee712f163c59c13a/CHANGELOG.md#L11-L15) は Mac、Rust 1.101.0、2 場面、1／2／4 スレッド、各 11 回で CPU 時間 47～52% 短縮。この条件と数値の再現は未確認。

**UNVERIFIED**　[参考投稿](https://x.com/tuzuminami/status/2137811906979397814) の木板上の雨、水滴、被写界深度、動画の一致。4K、GPU、Windows、GLB 連携、他機種での一致、長時間運用も未測定。指定は Codex Astra High。実行モデル詳細、推論レベルと消費トークンは独立計測不可。

同時作成の symplect3d-cpu-evidence.zip に生 PNG、QA、全 SHA-256 付き measurements.csv、差分、再現手順、MIT 表示を収録。比較シート symplect3d-comparison.png の SHA-256 は ebe98e132ccda24c04e2db02c687ae35340c84d9f57517a864eb60f35a9fecd6。取得時の Python 依存不足と旧版ファイルの取得待ちを解消し、両ビルドの完了をログと実行で確認した。
