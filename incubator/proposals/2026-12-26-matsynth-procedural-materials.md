# Matsynth — 形成過程・構造データで生成するPBR素材

評価日：2026-12-26 JST
Source: Human-submitted（黒板フォーム）
原投稿：https://x.com/studio_yebisu/status/2136629072973430791
引用元：https://x.com/andreasxirtus/status/2136524711190282720
公式：https://github.com/xirtus/Matsynth
確認版：Cargo 0.1.0 / main 43de6b6ff9ce85756360b4a750c2d28e41ec39f0
適用基準：research-dedup 2026-12-19.1 / blob 2e1f6d664b91、quality-root-prototype
一次：A++（ChatGPT、BOSSの3Dゲームの質感・巨大素材・トークン節約に直結）
二次：A+（ChatGPT、制作時の素材生成・再利用の有力候補。ただしユーザー環境での再現性能未測定）
Evidence: CONFIRMED（公開実装・公式A/B画像・ライセンス・作者の測定記載） / UNVERIFIED（独立測定、実機、移植工数、ゲーム全体容量）
Decision: CANDIDATE（素材制作の選択肢。全面導入・常時実行は保留）
Dedup: UNCONFIRMED。developmentの全ファイルパス、技術判断台帳、PBR Surface Library、One Square Metre、TreeGen Studio、Water Shader Labの本文照合でMatsynth同一記録は未発見。既存資料と用途の重複あり。未保存会話、Airtable、全ファイル本文などの網羅照合なし。

## 結論：革命的なのは「画像データから素材の生成レシピへの転換」
従来からBlenderのプロシージャル素材・ベイクは存在し、数式テクスチャ自体は新発明ではない。Matsynthの具体的価値は、成長・風化・堆積のモデル、スキャンに合わせた小さなレシピ、3D内部の素材関数、トレースの解像度選択、A/B評価をひとつのRustライブラリにまとめた点。

公式README記載：4素材の1K JPEGスキャン11MBと生成コード・カーブ92KBの比較（約120倍）。4CPUコアで1024²生成約2.8秒は作者測定。石畳4Kスキャン28MB→85KBの.trace（約329倍）は特定素材の比較で、再展開後のテクスチャ、ランタイム、Rust/WasmやGPUライブラリ、VRAMを含む総容量ではない。一般のゲームが100GB超になる原因をテクスチャだけと断定できない。READMEはCC0スキャンに適合した92プリセットを説明するが、確認したツリーでは.presetファイル120件。追加分を含め全件の適合品質や有効数は未検証。

## 何が品質の根幹か
- src/bark.rs grow（187行付近）：幹の成長による割れ・溝などの表面状態からPBRの色、法線、粗さ、高さを生成。種で変種を作る。tests/grow.rsに決定性・継ぎ目のテストがあるが実行未確認。
- src/trace.rs Stone/Tracing/trace/pack/unpack（84/105/595/757/787行付近）：石ごとの輪郭、色、粒状感などを抽出し保存する。src/trace_gpu.rs Press::bake/grain と src/shaders/trace.wgsl trace_look/trace_extra/trace_grainに展開・近接再計算がある。通常の圧縮テクスチャとして描く、詳細を足す、毎ピクセル計算の3段階。生計算が必ず高速とは言えない。草・苔・樹皮のような輪郭の不明瞭なものはトレース方式に不適。
- src/solid.rs（Matter・At・look）：木材/建材の物体内座標を関数にする。27素材の説明、土壌6種類、雪・氷等のWGSLあり。切断面の木目を揃えるには物体座標・面情報の保持が必要。形状や掘削・衝突・破壊の実装を自動で提供する意味ではない。tests/solid_gpu.rsにCPU/WGSL比較テスト。未実行。
- 作者の樹皮A/B画像を確認。右の生成画像も凹凸や色は十分表現されるが、左の写真に比べ細長い割れの反復・輪郭の規則性が目立つ。石畳の距離別画像は目地や粒状感が残る様子を確認。作者自身も近接距離で合成感が残ると明記。静止画像は実機・独立再現の証明ではない。

画像：https://github.com/xirtus/Matsynth/blob/43de6b6ff9ce85756360b4a750c2d28e41ec39f0/docs/reports/matsynth/ab_bark.jpg
https://github.com/xirtus/Matsynth/blob/43de6b6ff9ce85756360b4a750c2d28e41ec39f0/docs/trace/near-and-far.jpg
実装：https://github.com/xirtus/Matsynth/blob/43de6b6ff9ce85756360b4a750c2d28e41ec39f0/src/trace.rs
https://github.com/xirtus/Matsynth/blob/43de6b6ff9ce85756360b4a750c2d28e41ec39f0/src/solid.rs
https://github.com/xirtus/Matsynth/blob/43de6b6ff9ce85756360b4a750c2d28e41ec39f0/tests/grow.rs

## 開発の手数は増えるか減るか
短期：環境整備、素材マップの接続、解像度・サイズ・色空間・法線向き確認、A/B調整が増える。
長期：石畳や樹皮を多数作ると、良いレシピを再利用し種を変え、繰り返し生成と素材検索を減らせる可能性。生成処理自体にAI推論は不要だが、初期開発のトークンやCPU/GPU時間は未計測。制作時にCPUでベイクし、生成マップを既存Three.jsのMeshStandardMaterialに渡す方法が最小変更。生成済み画像を配布する場合は配布容量削減が自動成立するわけではない。端末生成/WebGPU移植は後段で別検証、GPU負荷や初回読み込みと交換関係。既存のWebGLゲームへWGSLをそのまま貼れない。Rust 1.95・image等、GPUはオプションwgpu 30.0.2。iPhone/Windows実機性能未確認。

TreeGen StudioとOne Square Metreは幹・枝・葉の造形や動きが主。Matsynthは表面・断面・材質の補完で、モミの木の針葉一本ずつの動きそのものを改善しない。PBR Surface Library/Poly Havenは即時使えるスキャン素材で参照・近接部に残す。Blender等の既存プロシージャルとの比較も必要。
https://threejs.org/docs/pages/MeshStandardMaterial.html
https://docs.blender.org/manual/en/latest/render/shader_nodes/introduction.html

## 運用方針・最小実証
常に基礎に加えるべきなのは「生成可能な素材はプログラム化・種・版・物理スケールを記録し、同条件で品質確認する」という選定原則。Matsynth本体を全アプリへの必須依存にしない。ゲーム内の適用は汎用の繰り返し素材から、人物・ロゴ・固有の模様・至近距離の重要物には必要に応じてスキャン/手作りを残す。

優先実証（Astra High、Work/Codex利用は別承認）：宵の泊地で使う石畳1面だけ。現行PBR、同種のCC0スキャン、Matsynth 1K CPUベイクを、同じメッシュ・光源・カメラ・距離でA/B/C。近接と中距離で目地・反復・色・継ぎ目・法線を比較。同一種で再生成一致、別種の差、解像度別生成時間、生成コード/素材/実際の配布総量、初回ロード時間、Windows/iPhone FPSとメモリを測る。合格基準：見た目同等以上（BOSS確認）、破綻なし、ロード/FPSが現状を大幅に悪化させず、実配布量又は再利用工程が改善。目安として同条件で配布量20%以上減又は再制作工程30%以上減、FPS悪化5%以内を仮の判定基準とし、実測前の保証ではない。成功後に木材断面・土壌・植生との併用を別実証。
ライセンス：MPL-2.0。外部配布ではMPLの対象ファイルのソース提供・表示等が必要になる場合があり、ゲーム全体に一律同じライセンスが必要という意味ではない。生成アセットとコード配布は分けて確認。Poly Haven参照素材はCC0だがサイト規約・API条件も別確認。
https://www.mozilla.org/en-US/MPL/2.0/FAQ/
https://polyhaven.com/license

今回：一次ソースコードと作者画像を読取り、起動・実装・インストール・課金・Airtable変更なし。使用トークン実数未計測。実証の実装はBOSS承認後、成功/失敗含め別の品質実証フォルダに保存する。