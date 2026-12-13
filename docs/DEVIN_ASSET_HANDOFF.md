# Devin資産ハンドオフ（Codex / ローカル作業用）

確認日: 2026-12-13。対象: `KuraMasajapan/AI-Harness`。期限: **2026-12-20までにローカル退避を完了する**。

この文書は、GitHub上のブランチ・PR状態を実際に確認した結果だけをまとめた引き継ぎインベントリです。AG2.2調査報告は `docs/reports/AG2.2_調査報告.md` に原文のまま保存しています（SHA-256: `b82fff08436df6dcaecb5ddc85ad65c82c07cc69e81a7ca134685f1b7d22b8c3`）。ゲーム本体や素材zipはこのリポジトリには入っていません。

## 最重要の結論

1. 3D資産の最新本流は **`codex/musan-summary-20261127`** です。`development` には `deliveries/` 自体がなく、**同期されていません**。
2. 両ブランチは分岐しています。確認時点で `development` 側に67コミット、`codex/musan-summary-20261127` 側に35コミットの互いに入っていない差分があります。
3. 3D作業をCodexで続ける場合は、`development` ではなく **`codex/musan-summary-20261127` または各オープンPRのブランチ** をチェックアウトしてください。
4. 2026-12-20前に、後述の mirror clone と branch ZIP を両方ローカルに保存してください。

## ブランチとPRの状態（2026-12-13確認）

| 対象 | 状態 | 確認済みの内容 |
|---|---|---|
| `development` (`0bd3aa2`) | 基幹作業ブランチ | 3D `deliveries/` は無し。今回の保存文書はこのブランチへのPR |
| `codex/musan-summary-20261127` (`91007c9`) | 3D資産の統合ブランチ | PR #19/#20/#21 マージ済み。`development` には未同期 |
| PR #22 | **Open / ready / conflictなし** | `devin/1796824451-musan-reference-fit` → `codex/musan-summary-20261127`。むーさん顔・横シルエット・布シミュ調整 |
| PR #18 | **Open / ready / conflictなし** | `devin/1796821921-musan-outfit-variations` → `codex/musan-summary-20261127`。執事服バリエーション3種 |
| PR #9 | **Open / draft** | `repomix/pilot-snapshot` → `development`。Repomix pilot設定と手動workflowのみ |
| みはらし畑 | 別PRで保全中 | この文書では内容を重複管理しない。別PRの完了を優先して確認すること |

## マージ済み3D資産（`codex/musan-summary-20261127`）

### PR #19 — ツキ motions / eyes（merged 2026-12-09 21:04 UTC）

主なファイル:

- `deliveries/tsuki/Tsuki_Rigged_Owl_2026-11-28.zip` — 8,297,772 bytes
- `deliveries/tsuki/build_motions.py`
- `deliveries/tsuki/motion_eyes.py`
- `deliveries/tsuki/preview/motions/tilt-curious.mp4`
- `deliveries/tsuki/preview/motions/tilt-large.mp4`
- `deliveries/tsuki/preview/motions/tilt-small.mp4`
- `deliveries/tsuki/preview/motions/feather-puff.mp4`
- `deliveries/tsuki/preview/motions/turn-90.mp4`
- `deliveries/tsuki/preview/eyes/compare-eye-closeup.png`
- `deliveries/tsuki/preview/eyes/compare-side-profile.png`
- `deliveries/tsuki/preview/eyes/compare-three-quarter.png`
- `deliveries/tsuki/references/three-view.webp`
- `deliveries/tsuki/references/IMG_5234.jpeg`

内容: 首かしげ3種、羽ふわっ、振り向き±90°、まばたき、瞳の光。space用GLBは約3.4MBとPR本文に記載。実機space再生は未確認。

### PR #20 — 部屋 props / plants（merged 2026-12-09 21:02 UTC）

主なファイル:

- `deliveries/musan/kitchen-study-props/models/kitchen-study-props.glb` — 8,645,360 bytes
- `deliveries/musan/kitchen-study-props/build_props.py`
- `deliveries/musan/kitchen-study-props/review_props.py`
- `deliveries/musan/kitchen-study-props/package_props.py`
- `deliveries/musan/kitchen-study-props/previews/wide-room.jpg`
- `deliveries/musan/kitchen-study-props/previews/musan-scale.jpg`
- `deliveries/musan/kitchen-study-props/previews/plant-detail.jpg`
- `deliveries/musan/kitchen-study-props/previews/kitchen-detail.jpg`

内容: ラグ、サイドボード、モンステラ、ポトス、バジル、ラベンダー、時計、額絵、机・キッチン小物。`latest/` は差し替えていない。Muse/iPhone実機表示とFPSは未確認。

### PR #21 — むーさん体型・表情・燕尾服（merged 2026-12-09 13:52 UTC）

主なファイル:

- `deliveries/musan/latest/models/musan-butler-refined.glb` — 9,945,908 bytes（PR #21時点の統合ブランチ）
- `deliveries/musan/latest/models/musan-butler-detail-v12.glb` — 7,948,280 bytes
- `deliveries/musan/latest/models/musan-bare-shape.glb` — 5,478,364 bytes
- `deliveries/musan/latest/models/kitchen-study.glb` — 7,365,788 bytes
- `deliveries/musan/latest/scene-placement.json`
- `deliveries/musan/latest/manifest.json`
- `deliveries/musan/latest/previews/space-turnaround.jpg`
- `deliveries/musan/latest/previews/space-before-after.jpg`
- `deliveries/musan/latest/previews/space-face.jpg`
- `deliveries/musan/latest/previews/space-fabric.jpg`
- `deliveries/musan/space-avatar/build.py`
- `deliveries/musan/space-avatar/tailoring.py`
- `deliveries/musan/space-avatar/verify.py`

内容: Tripo既存ボディを編集し、ぬいぐるみ質感、表情、黒ウール燕尾服、タオルを三面図に寄せた版。シルエットIoUは正面0.913 / 側面0.865 / 背面0.937。実機確認は未実施。

## 未マージ資産

### PR #22 — むーさん顔・横シルエット・布シミュ精調（Open / conflictなし）

ブランチ: `devin/1796824451-musan-reference-fit` (`32543df`)

主な差分:

- `deliveries/musan/latest/models/musan-butler-refined.glb` — 9,705,896 bytesに更新
- `deliveries/musan/space-avatar/reference/IMG_4941.webp` — 正面の高解像度参照
- `deliveries/musan/latest/previews/space-face-landmarks.jpg` — 新規
- `deliveries/musan/latest/previews/space-side-contour.jpg` — 新規
- `deliveries/musan/latest/previews/space-turnaround.jpg` / `space-face.jpg` / `space-fabric.jpg` など更新
- `deliveries/musan/space-avatar/{build.py,tailoring.py,review.py,verify.py}` 更新

PR本文の検証値: 側面IoU 0.933、正面0.887、背面0.935。GLBは10MB以下、`verify.py` PASS、テスト149件PASS。残課題はフード量、顔まわりの毛の厚み、襟の硬さ、実機未確認。

### PR #18 — 執事服バリエーション3種（Open / conflictなし）

ブランチ: `devin/1796821921-musan-outfit-variations` (`a333b8d`)

主な追加ファイル:

- `deliveries/musan/latest/models/musan-butler-midnight-service.glb` — 7,949,272 bytes
- `deliveries/musan/latest/models/musan-butler-garden-reception.glb` — 7,949,276 bytes
- `deliveries/musan/latest/models/musan-butler-ivory-gala.glb` — 7,949,240 bytes
- `deliveries/musan/latest/previews/butler-outfit-variations.png`
- `deliveries/musan/outfit-variations/build.py`
- `deliveries/musan/outfit-variations/review.py`
- `tests/test_musan_outfit_variations.py`

内容: ボディと顔は変えず衣装マテリアルだけ差し替え。テスト150件PASSとPR本文に記載。Muse実行環境は未確認。

### PR #9 — Repomix pilot（Open / draft）

ブランチ: `repomix/pilot-snapshot` (`06a7694`)

追加ファイルは `.github/workflows/repomix-snapshot.yml` と `repomix.config.json` のみ。3D資産とは無関係。手動workflowなので、初回実行確認はマージ後という注意がPR本文にあります。

## ローカル退避コマンド

以下をそのまま実行すると、全ブランチのmirror backupと、各ブランチごとのZIPを作れます。GitHub認証が必要な場合は先に `gh auth login` またはSSH設定を済ませてください。

```bash
mkdir -p "$HOME/ai-harness-backup-2026-12-13"
cd "$HOME/ai-harness-backup-2026-12-13"

# 1) 完全退避: 全ブランチとタグをmirror clone
git clone --mirror https://github.com/KuraMasajapan/AI-Harness.git AI-Harness-complete.git

# 2) 作業用clone（全ブランチのremote-tracking refを持つ）
git clone https://github.com/KuraMasajapan/AI-Harness.git AI-Harness
cd AI-Harness

# 3) 全ブランチをZIP化（ファイル名の / は - に変換）
git ls-remote --heads origin \
  | awk '{print $2}' \
  | sed 's#^refs/heads/##' \
  | while IFS= read -r branch; do
      safe=$(printf '%s' "$branch" | tr '/ ' '--')
      git archive --format=zip \
        --output="../AI-Harness-${safe}.zip" \
        "origin/${branch}"
    done
```

最低限この3本だけは個別に確認してください:

```bash
cd "$HOME/ai-harness-backup-2026-12-13/AI-Harness"

git archive --format=zip --output="../AI-Harness-development.zip" origin/development
git archive --format=zip --output="../AI-Harness-codex-musan-summary-20261127.zip" origin/codex/musan-summary-20261127
git archive --format=zip --output="../AI-Harness-musan-reference-fit-pr22.zip" origin/devin/1796824451-musan-reference-fit
git archive --format=zip --output="../AI-Harness-musan-outfit-variations-pr18.zip" origin/devin/1796821921-musan-outfit-variations
```

確認コマンド:

```bash
ls -lh "$HOME/ai-harness-backup-2026-12-13"/AI-Harness-*.zip
git --git-dir="$HOME/ai-harness-backup-2026-12-13/AI-Harness-complete.git" for-each-ref --format='%(refname:short)' refs/heads | sort
```

## Codexで作業を再開する最短手順

### むーさん最新顔・体（PR #22の続き）

```bash
cd "$HOME/ai-harness-backup-2026-12-13/AI-Harness"
git checkout -b codex/musan-continue origin/devin/1796824451-musan-reference-fit
python3.11 -m venv .venv-bpy
source .venv-bpy/bin/activate
pip install -r deliveries/musan/kitchen-study-wide/requirements-build.txt
```

主な編集場所は `deliveries/musan/space-avatar/`、確認画像は `deliveries/musan/latest/previews/` です。

### 衣装バリエーション（PR #18の続き）

```bash
cd "$HOME/ai-harness-backup-2026-12-13/AI-Harness"
git checkout -b codex/musan-outfits-continue origin/devin/1796821921-musan-outfit-variations
python3.11 -m venv .venv-bpy
source .venv-bpy/bin/activate
pip install -r deliveries/musan/kitchen-study-wide/requirements-build.txt
python3 -B -m unittest discover -s tests
```

### 統合済み3D資産だけを見る場合

```bash
cd "$HOME/ai-harness-backup-2026-12-13/AI-Harness"
git checkout -b codex/musan-assets origin/codex/musan-summary-20261127
ls deliveries/musan/latest/models
ls deliveries/tsuki/preview/motions
ls deliveries/musan/kitchen-study-props/models
```

## 注意

- `codex/musan-summary-20261127` を `development` に雑にマージしないこと。両方とも多数の独立コミットがあり、用途が違います。3D資産の統合はPR #18/#22の扱いを決めてから設計してください。
- Muse/iPhone実機確認は、PR #18/#19/#20/#21/#22のいずれでも未確認と明記されています。ローカル作業ではGLBの表示・FPS確認を最優先してください。
- 重いBlenderマスターは一部`work/`やignore済み領域に分けられているため、Git上のZIP/GLBと生成スクリプトが一次資産です。
