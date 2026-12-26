# Sculta × Qwen4 — ローカル3D制作ハーネス評価

評価日：2026-12-26 JST
一次評価：A+（Human持込、ChatGPT）
二次評価：A+（Sculta単体の優先検証）／B（Qwen4 35B完全ローカル構成）
Evidence: CONFIRMED（公開仕様・モデルファイルサイズ・既存記録）／SINGLE REPORT（記事の造形品質・速度）
Decision: CANDIDATE（Sculta）／HOLD（35B構成の全面導入）
Dedup: UNCONFIRMED（Scultaの単独評価は確認範囲で未検出。Qwen4とSuperpowersはEXISTING）

## 1. 何ができるか

[X原投稿](https://x.com/bebuu_ai/status/2135744599734010044)（2026-12-23、FxTwitterでID・著者・記事全文確認）はQwen4 35Bのローカル推論、Piハーネス、Sculta、Superpowersの完了前検証を組み合わせ、のび太の家を制作した事例。コードから実際のGLB/OBJモデルを生成するため、ブラウザ上の見た目だけのデモとは異なる。ただし動画実演は未視聴、記事の成果・品質は独立再現していない。

[Sculta公式GitHub](https://github.com/wrong-nebula/sculta) はAI向けの軽量なRust製3D形状エンジン。確認したmainのCargo.tomlはv0.5.1、GPL-3.0-or-later。README blob 66e4b9847709e94e7d6e280b1d5b42dd5175c93e。CLI、4ツールMCP、WASM、CPUでのプレビュー、GLB/OBJ/STL/STEP等の入出力、寸法・接触・形状の機械的検査を案内。ソースからビルドする場合Rust 1.82以上。公式の現行READMEではMCPスキーマ約1,265トークン（o200k）とされるが、これは毎回の推論消費量ではない。

得意分野は建物、家具、小物、機械部品など、形や寸法をコードで組み立てられるもの。毛並み、自然物、キャラクターの柔らかな造形、手作業で調整した最高品質のPBRは別途検証。ScultaはShader Atlasのシェーダーそのものではなく、3Dモデル生成・検査の周辺技術。

## 2. 実行環境

| 構成 | 必要環境・評価 |
|---|---|
| Scultaだけ | Windows x64、Linux x64/ARM64、macOSの公式バイナリ、またはNode.js/WASM。CPUプレビューはGPU不要。実用に必要なRAM・処理速度はモデル規模依存。現在のDotクラウドはRAM約9.7GiB、空きディスク18G、9 CPU、NVIDIA GPU確認不可。Sculta単体の小規模な検証は候補。 |
| 記事と同じQwen4＋oMLX | oMLX本体はApple Silicon、macOS 15以降。記事ではQ4、512Kコンテキスト、Piを使用。機種・RAM不明。Windowsでは同一構成は不可。 |
| Macで近い構成 | 4bit text版の公開ファイル合計約31.26GB。48GB以上、長コンテキストを狙うなら64GB以上を計画目安とする（公式最低要件ではない）。512K動作は未確認。 |
| Windowsで近い構成 | Qwen4対応llama.cpp等に変更。公式系GGUF Q4_K_Mの3分割合計約32.90GB、画像用mmproj約0.61GB。NVMe空き50GB以上、余裕を見て100GB、RAM64GB推奨目安。RTX 3060 12GBでは全部をVRAMに載せられないためCPU/RAM/SSD分散が必要。32GB RAM＋12GB GPUで短いコンテキストを試す余地はあるが速度と動作は未検証。RTX 3090 24GB等＋32〜64GB RAMはより余裕のある候補、全載せ確約なし。 |
| クラウドGPU | 24〜48GB VRAM級＋十分なRAM/NVMeで検討。無料枠の空き・時間制限・ストレージ・通信を個別確認。PC不要にできるが完全オフラインではなく、料金ゼロ・無制限も保証されない。 |

Qwen4-35B-A3Bは35B主モデル＋20B n-gram等を持ち、3Bだけが活性化しても3B相当の容量で済むわけではない。GGUFの既定lazy modeではn-gramテーブルをディスクから遅延読み込みできるため、上記のファイルサイズはそのままRAM/VRAM必須量ではない。長コンテキスト、推論方式、キャッシュ、画像入力でメモリが変わる。[モデル公式](https://huggingface.co/Qwen/Qwen4-35B-A3B)／[GGUFと容量](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF)／[MLX 4bit text版](https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text)／[oMLX公式](https://github.com/jundot/omlx)。容量は2026-12-26 HF APIのファイル情報を照合、実機測定なし。

## 3. 投稿で見逃してはならないこと

記事の自己申告は合計約378,000トークン、約62 tok/s、約1時間半、モデルのプレビュー約3秒。38万トークンには検証・反復も含まれ得るので速度と単純換算して総時間を確定できない。3秒はAIが家を設計し終える時間ではなく描画時間。ローカルなら外部APIのトークン従量課金・5時間枠から離れられるという説明は成り立つが、電気代、機器、時間、ストレージは必要。ChatGPTやMuseを接続した場合はそれぞれの利用枠が残る。

[Superpowersのverification-before-completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md) は完了主張を実際の検証結果に結びつける。自動的な高品質保証ではない。Harness既存の品質根幹プロトタイプ、独立検証・読み戻しに重複する部分があり、丸ごと新規導入する理由にはならない。

## 4. 既存評価と新しい価値

- [Qwen4の既存判断](https://github.com/KuraMasajapan/AI-Harness/blob/development/research/TECHNOLOGY_DECISIONS.md) 2026-12-04、Grok原評価HIGH/CONFIRMED/EXPERIMENT、二次B/HOLD。RTX3060 12GB運用の不確実性は残るため維持。
- [Superpowers比較評価](https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-10-16-superpowers-vs-existing-skills-trinity.md) 2026-10-16、比較候補。再保存・一括導入不要。
- Sculta独自の価値：軽量CLIにより実行と形状検査をスクリプトへ移し、AIは設計・修正判断に集中できる。Three.jsの手書き造形やBlender Pythonに対する代替候補。既存Poly Haven/PBRの質感技術と組み合わせられるが置き換えとは異なる。
- 重複調査：developmentの決定台帳、過去322件の評価索引（未承認の調査用スナップショット）、既定ブランチ検索、Harness InboxのSculta全文検索（0件）。別名称・全本文・未保存草案までは網羅していない。
- 適用ルール：research-dedup 2026-12-19.1（2e1f6d664b91）。HARNESS、core/RULES・WORKFLOW・ACCESS、skills/README確認。

## 5. 推奨検証（未実施）

まずは35Bを導入せず、Sculta単体を別環境で同じ寸法の小型のベンチまたは建物の一部として既存手法とA/B比較。GLBを別のビューアで開いて全方向、寸法、接触、穴・面の破綻、材質、処理時間、ファイル容量を検査。設計・検証のトークンは計測できる範囲で分離し、未計測は明記。36GB級のモデルをいきなり取得しない。現行のGPL-3.0-or-laterは商用利用禁止ではないが、コードの組込み・再配布時のライセンス義務を確認し、生成物や外部素材の権利も別に確認する。公式リリースと固定SHAを確認し、最小権限の隔離環境でのみ試す。

初期調査時の状態：Qwen4の既存HOLDは変更なし。調査のみ、インストール・モデルのダウンロード実行・有料利用・Work/Codex・GitHub書込みなし。以下は別途承認された試作の追記。

## 6. 追加実証：Kōshi（2026-12-26 JST）

Codex GPT-6.3 Astra Highの使用を承認済み。Sculta v0.5.1原本GLBを使用し、同一形状・照明・視点で標準材質AとPoly Haven木材PBR Bを比較。幅650×高さ750×奥行380mm、53部品、7,948三角形、立体格子20本、脚4本の接地誤差0mm。Khronos Validatorはエラー・警告0。Dot代替CPU環境で5回の生成時間中央値188.50ms、出力ハッシュ一致。原本969,912B、PBR派生2,556,200B。接写で質感向上、床板由来の継ぎ目が残る。iPhone実機・開閉・耐荷重は未検証。

Colabノートブックは準備・保存済み。無料GPUの利用を保証できず、自動承認審査でT4実行を停止し、接続なし・CPU設定に戻した。代替環境でCPU全セル経路、不正入力7件の拒否、手入力JSONの再開を確認。Qwen2.5-Coder-1.5B-Instructの実推論およびColab CPU/GPU実測は未実施。35Bは対象外。追加費用なし。開発トークンは不明（実測取得不可）。

判断：Sculta A+・CANDIDATEを維持。無料GPUとAIの組合せは保留。詳細は [実証REPORT](../../experiments/quality-root-prototype/3d/2026-12-26-sculta-cabinet/REPORT.md)。元ノートブック・原本・画像・ソースZIPはLibraryに保存済み。個人用Colab URLは公開資料から除く。
