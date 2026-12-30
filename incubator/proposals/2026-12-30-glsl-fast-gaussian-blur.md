# glsl-fast-gaussian-blur — 小型の分離型ぼかし関数

評価日：2026-12-30 JST  
Source: Shader Atlas 自主発掘（GitHub公式）  
一次：A+（ChatGPT、2D/3D共通のポスト処理・UI）  
二次：A / CANDIDATE  
Evidence: CONFIRMED（ソースの命令数・ライセンス。実時間・見た目は未実証）  
適用基準：research-dedup 2026-12-19.1（blob 2e1f6d664b91）。重複照合：development 202110ced572aebe5097b2153238f38aceae83a7 の全872パス、incubator/research/skills/experiments/projectsのMarkdown463件（取得失敗0）、Harness Inbox218件、黒板154件の名称・URL・旧名を照合し一致なし。未保存の別会話・索引案全文は今回再走査していないため全履歴網羅ではない。Dedup: NEW（確認範囲内）。

公式：https://github.com/Experience-Monks/glsl-fast-gaussian-blur （旧Jam3名も確認）  
固定コミット：5dbb6e97aa43d4be9369bdd88e835f47023c5e2a、package.json 1.0.2（blob 0f9030a8ded8）  
分類：ぼかし・UI・光の前処理／2D・3D共通／画面・テクスチャ空間、フラグメント・ポスト処理／GLSL・WebGL。  
LICENSE：https://github.com/Experience-Monks/glsl-fast-gaussian-blur/blob/5dbb6e97aa43d4be9369bdd88e835f47023c5e2a/LICENSE.md （MIT、blob 9b10ce2a8968。著作権・許諾表示を維持）。実行時package依存は空、旧デモの開発依存は別扱い。

## 仕組み・差分
5/9/13タップのGaussian近似を、線形フィルタ補間による隣接2点のまとめ読みでそれぞれテクスチャ参照3/5/7回に縮約する。9タップ版は中心1回、オフセット左右各2回。2Dぼかしは水平・垂直の2パスが通常必要。固定コード：
- https://github.com/Experience-Monks/glsl-fast-gaussian-blur/blob/5dbb6e97aa43d4be9369bdd88e835f47023c5e2a/5.glsl （17944524fffa）
- https://github.com/Experience-Monks/glsl-fast-gaussian-blur/blob/5dbb6e97aa43d4be9369bdd88e835f47023c5e2a/9.glsl （faa967dc1fef）
- https://github.com/Experience-Monks/glsl-fast-gaussian-blur/blob/5dbb6e97aa43d4be9369bdd88e835f47023c5e2a/13.glsl （5cd61868ceb2）
線形フィルタと解像度・テクセル方向を正しく設定する必要がある。色・透明境界は線形光とプリマルチプライドアルファを考慮。テクスチャ参照削減=GPU時間削減ではない。2016年に更新停止した小型関数。古いglslify pragmaとデモの依存をそのまま導入しない。

## 既存代替・活用
Three.js r160のHorizontalBlurShaderは1パス9参照（https://github.com/mrdoob/three.js/blob/r160/examples/jsm/shaders/HorizontalBlurShader.js 、blob 8b479c5e7d76）。既存postprocessingのぼかし等で目的が達成できれば追加しない。標準シェーダーと重み・分散が異なるため既製関数同士の見た目/速度をそのまま等価比較しない。UIのガラス背景、宵の泊地の光芒の補助、2Dゲームや箱庭の発光前処理として関数単体の価値あり。実際の透過ガラス物理、DOF、bloom完成形ではない。CSS blurも通常DOMの単純UIなら先に検討。

## 検証案（未実施・別承認）
透明境界を含む同一テスト画像に、同一カーネル重みの素朴な9点サンプルと5参照版（水平・垂直各1回）を並べる。解像度、サンプル方向、色空間、LINEAR、CLAMP_TO_EDGEを統一し画素誤差・境界・GPU時間測定可能性、フレーム時間のp50/p95を確認。CPU/GPUの環境差とDPRを記録。iPhone16実機未確認。GPU時間を取得できなければ未測定、描画速度倍率は断定しない。小さなサンプルを独立して試し既存作品を変更しない。コード実行・導入・保存はしていない。
