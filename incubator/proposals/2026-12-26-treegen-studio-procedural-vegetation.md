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
