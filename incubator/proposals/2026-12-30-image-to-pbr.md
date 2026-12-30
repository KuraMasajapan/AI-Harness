# Image to PBR — 公開製品の差分評価・MUSAN既存実証

評価日：2026-12-30 JST  
Source: Human-submitted（黒板依頼 req-ba24a1b5-14fa-41f4-aeca-766aa9ec59b8）  
評価基準：research-dedup v2026-12-19.1（2e1f6d664b91）。一次：A+（ChatGPT、既存の毛並み・PBR制作に直接関係し、新公開によって仕様確認が可能）。二次：A（画像→PBR工程の比較候補。製品購入は保留）。Evidence: CONFIRMED（販売ページの公開仕様、構成モデル名、既存独立実証の記録）／UNVERIFIED（実製品の動作、実機性能、品質、配布素材の権利詳細）。Decision: CANDIDATE（研究・比較のみ、製品導入／購入はHOLD）。Dedup: UPDATED（12/27の黒板既存評価と12/28追記に対する新情報。GitHubの専用保存記録は未確認）。

## 1. 今回の新情報
- [CGbox投稿](https://x.com/vtuberkaibou/status/2138108415797006725) 12/30 12:02 JST（Weirで本文とリンク確認、動画未視聴）。[紹介記事](https://cgbox.jp/2026/12/30/news-addon-image-to-pbr/)。
- [Milad Kambari公式商品ページ](https://superhivemarket.com/products/image-to-pbr) の検索取得で、Blender内の画像入力から色・法線・高さ・粗さ・AOの5マップを推定し、金属度は手動設定、マップ保存、強度調整を案内することを確認。写真から立体形状を作る製品ではない。AI Colorによる影除去は推定であり、完全な物理復元ではない。直接openは取得不能、検索取得した販売者公開本文による確認。
- 製品の根幹は独自学習モデルというより公開技術の統合。販売ページに ComfyUI 0.49.0、Comfy Tatami、Marigold V2、Qwen-Image-Edit-2509、Real-ESRGAN、PyTorch、uv、Python が構成部品として明記。内部コードと各機能の正確な対応は未監査。既存OSSと異なる価値はBlender内で画像入力・生成・材質適用・調整・保存を一体化した操作性。
- Windows 64bit、Blender 4.2以降（掲載互換範囲4.2～5.3）、NVIDIA RTX 20/GTX 16以降、モデル19.15GB＋5×1.83GB＋エンジン4.5GB＝約32.8GB。指定GPU世代は充足しても8GB VRAM/16GB RAMでの実際の生成可否・所要時間は不明。BOSSが選んだASUSのRTX 3050 8GBは公称世代要件内、購入・実機動作は未確認。初回通信とローカル推論の分離、通信ログ、重量・ディスク容量、導入時の実行権限にも注意。
- 価格（12/30）：単体18 USD、500素材付き22 USD、1000素材付き24 USD。無料はカタログだけ。商品ページではGPLと表示。個別エンジン・ウェイト・付属素材に同一ライセンスが適用されるとは限らず、商用モデル配布前に素材の個別条件・入力画像の権利・GPLの配布時義務を確認する。

## 2. 過去の評価・検証との関係
12/27の[作者投稿](https://x.com/MiladKambari/status/2136850039565599004)と[返信](https://x.com/MiladKambari/status/2136917746483151174)の評価では、自分の写真からPBRを作る原理、Materialize・StableMaterials・PlaneToPBRによる代替を整理した。価格・生成環境・構成モデル・権利の詳細は当時未確定。黒板の統合記録 20261228-image-to-pbr-evaluation-with-proof、実証 20261228-musan-image-to-pbr 参照。
12/28の独立実証は原製品でもMaterialize実アプリでもなく、低解像の正本毛皮部分（158×132/122×122）をCPUで照明近似補正・周期合成・高さ/法線/粗さ推定したもの。Blender 4.3.2で同一球・UV・2照明を比較。1K・4マップ計D=3,696,523B、E=3,043,289B、旧C=4,863,498B。DはCより約24%小さいが品質改善の保証なし。Dの細かい毛束をBOSSが支持し、Cはモフモフが強すぎると評価、Dを次の適用候補とした。実素体への適用、GLB容量、スマホ性能は当時未検証。入力画像の配布権利未確認のため内部検証のみ。実製品の品質を実証したとは扱わない。
重複範囲：development固定202110ced572aebe5097b2153238f38aceae83a7（872パス、incubator/research/skills/experiments/projectsの463 Markdown全文、失敗0）、Harness Inbox218件、黒板156カードの技術名・URL・作者名・関連語を照合。incubator/proposals/2026-12-28-glsl-studies.md（f3be6ccccdd9）に関連言及あり、専用評価ファイルなし。未保存草稿・全会話は網羅していない。既存評価の更新としてこの1件に統合、原カードは保持。

## 3. 無料代替と二次判断
- [Comfy Tatami公式](https://comfy.org/comfy-tatami/)・[公式モデル](https://huggingface.co/Comfy-Org/Comfy-Tatami)・[公式手順](https://docs.comfy.org/tutorials/3d/comfy-tatami)：Qwen-Image-Edit-2509を基盤に5つの専用LoRAで単一の平面素材画像から同種5マップを推定、Apache 2.0の公開ウェイト。金属度は別設定。画像→材質と、別モデルで画像も生成するテキスト→材質を区別。後者は追加モデルの個別条件を確認。2Kの平面・均一光に向き、シーン全体や毛並みの実立体形状を復元するものではない。Blenderへ取り込める。公式の[ワークフロー](https://comfy.org/hub/workflows/comfy-tatami-image-to-material/)を先に比較候補とする。
- [Materialize](https://boundingboxsoftware.com/materialize/)と既存Dの軽量CPU処理は推論不要で簡単・再現しやすい。明暗由来の凹凸誤認が弱点。Poly Havenの既存PBRで足りるものは再生成不要。Matsynth・GLSL Studiesも検証済み／調査済み候補（用途は異なる）。
- アドオン購入による操作時間短縮・画像品質優位は未実測。まず無料の画像→PBRと既存CPU方式を比較する。画像→PBR手法はA・CANDIDATE、購入導入はHOLD。Blender統合が手作業より明確に速く、RTX 3050 8GBでの実動作、費用、モデル・素材の利用条件が確認できる場合に購入再評価。

## 4. 最小検証（別途承認）
権利確認済みの木・レンガ・布/毛の平坦素材を各1枚、既知のPBR元マップを基準に、CPU既存方式とComfy Tatamiの生成結果を同じ球・平面・UV・照明・1K出力で比較。Tatamiは適正解像で推定後1Kへ変換し、直接1K推定と区別。色はBOSSに確認してから変更。色空間・NormalのY方向（OpenGL/DirectX）・継ぎ目・別角度光・ハイライト・毛束の方向・AOの二重陰影・金属度とGLB再読込を確認。VRAMピーク、推論・操作時間、出力容量、レンダリング速度、品質を記録。毛の輪郭・骨格・リグ・衣装は触らない。生成AI使用は制作時のみ、GLBの実行時に不要な形を優先。アドオン本体は未購入・未導入、今回の新規実証なし。
