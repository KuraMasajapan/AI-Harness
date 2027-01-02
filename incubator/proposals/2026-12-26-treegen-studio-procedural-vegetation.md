# TreeGen Studio（ProcThreeTree）— 3D植生生成・風・局所接触

評価日：2026-12-26 JST
Source：Human-submitted（黒板依頼 req-4fa7a92a-28b2-4344-ba03-0672e15d3458）
元投稿：https://x.com/vtuberkaibou/status/2136315749744640163
記事：https://cgbox.jp/2026/12/25/cgnews-treegenstudio/
公式：https://github.com/SamG-Coder/ProcThreeTree/tree/v2.24.0
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）
一次評価：A++（ChatGPT、過去に難航した3D樹木の造形と局所動作に直結）
二次評価：A+（ChatGPT、具体的な機構・実装の根拠があるが、端末や既存作品での比較未実施）
Dedup：UNCONFIRMED（development aea9889、再帰ツリー824パス・台帳・関連植生提案と実証記録・Harness Inbox 207件の名称/URL/関連要約等を照合。正確な名称・リポジトリの既存記録を発見せず。全保存文書の全文、未同期草稿は未照合）
Evidence：CONFIRMED（元投稿全文、公式v2.24.0リリース・MITライセンス・仕様と一部ソースの存在）、UNVERIFIED（本環境での動作、画質、自然な接触反応、性能）
Decision：CANDIDATE／優先実証候補。Implementation：NOT IMPLEMENTED／Installation：NONE。

## 一次資料と特徴
- v2.24.0（2026-12-24 06:41 JST公開）、タグのツリーffd1b960b3c9f81afe7bac006042e3b5f5ddf658。公式READMEは2,137モデル（うち樹木958）、日本語、シード付きレシピ、季節/成長形態、樹皮・葉・枝の変更、地形/植栽、LOD・impostor、GLB/FBX/OBJなどを案内。実際の全モデル品質・数は独立計数未実施。WebGL2、オフライン版あり。ソースbuildはNode.js 22.12+または24、Three.js moduleのpeerは^0.187.0。既存SkyportのThree.js r180との互換は未確認。
- 公式エディタ：https://samg-coder.github.io/ProcThreeTree/
- 公式リリース：https://github.com/SamG-Coder/ProcThreeTree/releases/tag/v2.24.0
- 公式README：https://github.com/SamG-Coder/ProcThreeTree/blob/v2.24.0/README.md
- Blender静的メッシュ：CGboxはBlenderへの取り込みを報告。公式ガイドは静的メッシュと風重みの属性保持を明記。静的GLB/OBJだけで枝葉の揺れが付くわけではない。
- 比較対象：One Square Metre（草の一本ごとのGPU描画としなり）、yomotsu/vegetation（FirTreeMeshとLOD）、既存のモミの木v10/11/12、Free Game 3D Assets（固定素材）。TreeGenは種・成長・枝構造の編集、再現可能なシード、複数形式への出力、局所接触用骨格を一体化する点が追加価値。既存のモミはv11画面空間揺らぎが不合格で、構造上の接触が改善課題。
- 重要：公式ガイド https://github.com/SamG-Coder/ProcThreeTree/blob/v2.24.0/docs/guides/skeletal-wind.md と src/rig.js・src/skin-motion.js・src/leaf-wind.js・src/wind.js・test/leaf-wind.test.js を確認。枝の親子・付着点を使う骨格（8〜256骨）、接触点・インパルス・半径を渡すpush、固定根・減衰復元、葉の根元から先端の重み・位相・柔軟性・長さをRGBA8属性に格納し頂点シェーダーで変形する方式。骨格は枝と付く葉、局所flutterは葉の先端を動かす。接触の衝突判定はゲーム側。葉の風が個別に変形することと接触で針葉一本ずつ独立に動くことは別。LODのカード/遠景impostorは個葉の形状を省略しうる。コードとテストの存在は確認、実行は未実施。
- Three.js API：https://github.com/SamG-Coder/ProcThreeTree/blob/v2.24.0/docs/reference/threejs.md 、Blender：https://github.com/SamG-Coder/ProcThreeTree/blob/v2.24.0/docs/engines/blender.md

## 費用・権利・安全性
MIT、READMEは生成した樹木・テクスチャ・シーンの商用利用を案内し、ファイルにMITライセンス同梱を求める。外部インポート素材・データ・依存物は別条件、内蔵英語モデルのBERT-TinyはApache 2.0。ソース・ロックファイルは存在するが、全依存の脆弱性・通信・配布物の安全性は未監査。生成は原則ローカルとの公式説明、オフライン版あり。専用API料金・ランタイムAI推論が必須とは確認されない。制作・検証のAI消費は別、未計測。ライブbridgeはローカルの他プログラムから呼べるため、最初は接続・外部プラグイン導入なし。リリースのSHA256SUMSで検証してから個別承認のサンドボックスへ。無断インストールや実装は行わない。

## 最小検証案
1. 公式エディタでBlue Spruceまたは実在するモミの候補を1本、seed固定・四方向比較。葉を1本ごと識別できる近接と遠景を既存v10/12と同条件比較する。
2. 同じ木で風を0にし、骨格の実際の枝へ局所pushを与え、固定根、接触外の安定、複数視点で枝と付着葉が自然に動くか、元へ戻る時間を評価。針葉単位の触覚反応を追加検証し、画面空間の揺らぎを合格としない。
3. PC・iPhone実機で1本→10本、三角形・draw calls・FPS・フレーム時間・読込サイズ、LOD切替による見た目と負荷を測定。Three.js r187の隔離デモで当初検証し既存r180へ統合しない。必要な場合だけ、ソース監査後にASTRA HIGHによる互換検証・本編採用判断を別途承認。失敗も残し、トークン実測可否を記録。
評価・候補保存のみ。Airtable変更、パッケージ実行、実装、課金なし。

## 2027-01-02 JST 追加検証 — v2.34.0 の構造とLOD・成長

Source：Human-submitted（黒板依頼 req-5fa29c1e-d19f-422b-a069-dc175c8bbe0c）
元投稿：https://x.com/Kumo_saerr/status/2139180292808249846
Dedup：UPDATED（既存TreeGen Studio評価の正規repoと完全一致。別Proposalを作らない）
既存一次A++／二次A+／CANDIDATEを維持。新たなGrok評価なし。Evidence：CONFIRMED（投稿全文、公式v2.34.0公開仕様・コード・作者比較画像）；UNVERIFIED（本環境の実行、輸出入結果、描画負荷、針葉単位の接触、トークン削減）。動画未視聴。実装・試作未実施。

### v2.24.0からの差分
- v2.34.0（2027-01-02 07:42 JST公開、commit cd8dfc89f6025c0b14b83dc206132b7f8542a41c、公式ツリー3795パス非省略）。READMEの掲載数2,290モデル（樹木958、その他1,332）で、旧2,137から153増。全数・全品質の独立実証未実施。樹木数自体は旧版と同じ。
- [v2.34.0公式 release](https://github.com/SamG-Coder/ProcThreeTree/releases/tag/v2.34.0)／[CHANGELOG](https://github.com/SamG-Coder/ProcThreeTree/blob/v2.34.0/CHANGELOG.md)。13種の大規模な岩地形、遠景葉束カード、骨格付きGrowthアニメーション出力、Godotの遠景impostor。v2.33.1で一部FBX/USDZ/OBJの色保持とBlender bridge同梱改善。v2.33.0で参照写真との木・葉・輪郭ヒートマップ照合など。
- [package.json](https://github.com/SamG-Coder/ProcThreeTree/blob/v2.34.0/package.json)：MIT、threejs-tree-gen 2.34.0、Three.js peer ^0.187.0（Skyport r180との互換未確認）。Viteビルド、WebGPU別export、ブラウザ/オフラインStudio。READMEは生成のローカル処理を説明。配布物や外部インポートの条件は別。コードやプラグインを実行・インストールしていない。

### 構成（なぜ少ないモデルで森ができるか）
1. 種・seed・高さ・枝のレシピを数値固定し、樹木の幹/枝/葉/テクスチャを生成する。生成設定JSONを保存し、同じ版で再現して編集できる。
2. [src/forest/plan.js](https://github.com/SamG-Coder/ProcThreeTree/blob/v2.34.0/src/forest/plan.js) の planForest で種、グループ、サイズ、向き、地形・道を計画。[src/forest/render.js](https://github.com/SamG-Coder/ProcThreeTree/blob/v2.34.0/src/forest/render.js) はモデルごと・セルごとの配置をまとめ4×4行列と色を配列化し、atlas/通常メッシュに応じ InstancedMesh 等を使用。木1本ずつAI生成する方式でない。
3. [src/lod.js](https://github.com/SamG-Coder/ProcThreeTree/blob/v2.34.0/src/lod.js) と [src/leaf-clusters.js](https://github.com/SamG-Coder/ProcThreeTree/blob/v2.34.0/src/leaf-clusters.js)：遠景LODで枝葉のメッシュを削減し、葉束の画像をアトラス化したカードを使う。近景は個別の立体葉を残す。作者のテスト test/leaf-clusters.test.js は同等三角形数（差1%未満）・カード6索引/束・有限頂点・アトラス幅2倍を検査するコード、未実行。
4. 出力：[LODガイド](https://github.com/SamG-Coder/ProcThreeTree/blob/v2.34.0/docs/guides/levels.md) は最大6メッシュレベル＋任意遠景impostor、GLB共有テクスチャ、lod.jsonに画面占有率閾値・境界・三角形数、recipe.jsonに編集設定。GLBを出すだけではすべてのThree.jsシェーダーや個別接触が再現されるわけではない。骨格Growth/Wind は追加出力、局所pushはゲーム側で接触を渡す。test/growth-clip.test.js は親子階層の縮尺・成長終点・風への関数連続性・seed再現性を検査するコード（未実行）。

### 実画像と数値（作者の比較資料、独立ベンチマークではない）
- [葉束LOD比較画像](https://raw.githubusercontent.com/SamG-Coder/ProcThreeTree/v2.34.0/docs/images/leaf-clusters.webp)を取得して目視。English Oakのfull 216,444三角面に対し25,834（88.1%減）と6,442（97.0%減）。同じ25,834/6,442で単一葉を大きくした中段より、葉束カードの下段は葉の密集感を保つ。6,442では近景で束の板状感・葉密度の違いが見える。削減率は画像記載値から計算したもの。実際のFPS、メモリ、端末負荷・ファイル容量は未測定。
- [森林の作者画面](https://raw.githubusercontent.com/SamG-Coder/ProcThreeTree/v2.34.0/docs/images/forest-studio.webp)を目視。表示値は96本、8共有モデル、1,544,164 tris、16 draws、3,897 ms build。複数本が同じ3Dモデルを共有していても外観・配置を変える方式の例。環境・FPS不明、100,000本が高速とはいえない。
- [成長比較画像](https://raw.githubusercontent.com/SamG-Coder/ProcThreeTree/v2.34.0/docs/images/growth-clip.webp) は5/20/35/50/70/100%のオーク・ヤシ・シラカバ。同一距離の段階的成長を確認できるが、生物学的な予測ではない。公式growthガイドの年齢シミュレーション（途中でトポロジー変動）と骨格Growthクリップは別。

### 実証設計（未着手）
まず既存モミの木v10/v12と同条件で1本。v2.34.0公開資料の樹種候補、固定seed、同じ照明・カメラでLOD0→Game→Mobile、正面・側面、近接・遠景、風なし局所push、GLB再インポート。次に10本・96本は共有形状の同等条件で三角面、draw calls、描画時間、容量、GC/メモリを測り、カード化で近景品質が破綻しない範囲を決定。作者の比較値と実測を別に保ち、Astra High実証は事前承認後に隔離環境で実施。葉を1枚ずつ描く（接触表現）と、束カードで森を描く（遠景）が両立できることを確認したい。AIはレシピ選択・工程指示にのみ必要となり得るが、消費トークンは未計測。

### 保存根拠
development 499570bの901パス非省略、従来評価・公式リンク照合済み。旧評価の履歴は変更しない。資料追記として既存ファイルへ追加するに限る。実装承認にはならない。公開X連携無料枠2クレジット、課金なし。
