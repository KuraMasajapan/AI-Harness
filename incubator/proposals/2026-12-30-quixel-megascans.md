# Quixel Megascans — 無料実写3D・PBR素材とPoly Havenの比較

評価日：2026-12-30 JST  
Source: Human-submitted  
評価基準：research-dedup v2026-12-19.1（blob 2e1f6d664b91）  
一次評価：A++（直接持込、既存3D制作に直結）  
二次評価：A+（制作工数削減と素材選択肢の拡充）  
Evidence: CONFIRMED（公式無料化発表、ライセンス概要、個別素材の公開仕様）、UNVERIFIED（総件数、実ファイル品質・容量、実機描画性能）  
Dedup: UNCONFIRMED（確認範囲で同一評価なし）  
Decision: CANDIDATE

## 1. 対象と投稿内容

- [対象X投稿](https://x.com/boooogifq/status/2137891438939848959)（2026-12-29、公開FxTwitter APIで本文取得）
- [Quixel公式発表・2026-11-05](https://quixel.com/news/update-megascans-are-going-free-again)
- [Fab公式素材一覧](https://www.fab.com/sellers/Quixel%20Megascans)

投稿は約23,000件の写真計測素材、44種のMegaplants、商用利用およびAI学習への利用、1K～8K素材を紹介する。公式発表ではMegascans全ライブラリの無料化と、Megascans・MegaplantsのAIモデル学習許可を確認した。23,000件および44種という正確な件数と全素材の解像度選択肢は独立集計していない。

## 2. Poly Havenとの比較

|項目|Quixel Megascans|Poly Haven|
|---|---|---|
|素材|写真計測3Dモデル、PBR、デカール、植生|写真計測PBR、3Dモデル、HDRI|
|料金|Megascans全ライブラリ無料化を公式発表|無料|
|ライセンス|Fab Standard、商用利用・改変可能|CC0、商用利用・改変可能|
|素材単体の再配布・転売|不可|可能|
|素材取得|Epic Gamesアカウントが必要|登録不要|
|対応形式|FBX、glTF、個別素材によって変換GLB等|Blender、glTF、MaterialX、ZIP等、素材別|
|活用場面|広範な自然景観、建築、汚れや傷の表現、完成小物|HDRI照明、PBR材質、再配布可能な素材集、公開試作|

**結論：質感・3D素材の選択肢としてPoly Havenに並ぶ有力候補だが、ライセンスは同等ではない。** 現時点で一方の視覚品質が優れているとは断定できない。

## 3. 具体的な素材比較

- [Quixel Wooden Planks](https://www.fab.com/listings/0f9b5d6a-d04f-4362-bc80-39558cdafa99)：無料、2×2m、4096px/m（8K相当）、BaseColor・Normal・Roughness・AO・Displacement・Gloss・Specular・Bump・Cavity。Texture set/glTF。AI利用可、AI生成素材ではないとの表示。
- [Poly Haven Wood Planks Dirt](https://polyhaven.com/a/wood_planks_dirt)：2m、8K時41px/cm、1K・2K・4K・8K選択、Blend/glTF/MaterialX/ZIP。個別マップEXR/JPG/PNGおよびOpenGL/DX法線対応。

この木板の例では素材の解像度と実寸あたりの画像密度はほぼ同じ。ただし両者の実ファイル取得や等条件の比較描画は未実施で、品質・容量・描画負荷の同等性は未証明。

[Quixel公式AI向け資料](https://quixel.com/ai-info)ではMegascansは静的FBX/glTF、MegaplantsはUnreal Engine 5.7以上の植生システム向け.uassetと説明される。例えば[English Oak](https://www.fab.com/listings/83642c38-7661-4df1-8629-0422e1898d26)は無料の手続き型植生素材だが、Nanite Foliage Experimentalが必要。Three.js・Blenderで同じ手続き型植生が直接動作するとは扱わない。

## 4. 利用条件と注意

[Fab Standard License](https://www.fab.com/eula)の公開概要では、商用・個人利用、改変、作品への組込と作品配布、Unreal Engine以外の互換ツールでの使用、同一プロジェクトの共同制作者への共有が認められる。一方、素材単体での無償再配布や転売は禁止される。公開リポジトリや素材配布ZIPに単体原本・再利用目的の素材を同梱しない。

[Poly HavenのCC0ライセンス](https://polyhaven.com/license)では素材単体の再配布も可能。ただしWebサイトのロゴ・紹介画像等と素材の権利は別であり、API規約も別途適用される。

QuixelのAI学習許可は公式の2026-11-05発表に基づく。Fab全出品者に共通する許可とは扱わない。取得する個別素材のライセンス・AI許可表示を記録する。旧取得物、スタジオ契約などは一律に読み替えず取得時の条件または更新契約を確認する。公式AI-infoには無料2,000件超という旧記載が残っており、全体の無料化については日付を明記した新発表を優先する。

[Fab公式取得ガイド](https://dev.epicgames.com/documentation/en-us/fab/purchasing-and-downloading-assets-in-fab)。取得にはEpic Gamesアカウントへのサインインと必要に応じ規約承諾が必要。

## 5. 推奨活用法

- 箱庭、宵の泊地などで必要な岩石、木材、建築、小物、植生を個別に探す。
- HDRI、再配布可能な素材、公開する検証素体ではPoly Havenを引き続き優先。
- ムーさんの毛並み等の固有造形・質感やリグは、汎用フォトスキャン素材に無理に合わせない。
- AI-HarnessやShader Atlasには素材原本を一括蓄積せず、公式URL、素材ID、ライセンス、取得方法、対応形式と検証結果を記録する。
- 次の実証候補は1種類の木板を同一寸法・1K・同一照明・同じ形状に適用してPoly Havenと比較する。容量、描画性能、色再現、質感、法線の方向、接写時の見え方を測定する。必要な素材だけ個別に取得し、ログイン実行や実装は別途承認する。

## 6. 既存記録と重複確認

- [Poly Havenの既存評価](./2026-12-26-poly-haven-pbr-assets.md)
- [Poly Haven箱庭実証](../../experiments/quality-root-prototype/3d/2026-12-26-poly-haven-miniature-room/REPORT.md)
- [Free Game 3D Assets](./2026-12-25-free-game-3d-assets.md)
- [Shader Atlas棚卸し](../../research/2026-12-26-shader-atlas-inventory.md)

Developmentのtree `70ac7c54d570cf3f245dd66b075281b9eef01516`（860パス、非省略）、技術判断台帳、上記関連3文書、Airtable Harness Inbox全217件のTitle・Summary・URL・Harness Notes等でQuixel/Megascans/公式ドメイン/投稿IDを照合し、同一評価との一致はなかった。ただし全保存本文・旧ブランチ・未保存チャットは網羅していない。新たな自然・環境素材ライブラリとして既存技術を補完する候補である。

今回、GitHub書込み・Airtable更新、アカウント取得、素材ダウンロード・インストール、課金、Codex/Work実行なし。Weirクレジット消費0。

## 7. 2026-12-31 追加評価：AI＋Blender＋Colabによる景観制作
[MarkBaiiの2026-12-30投稿](https://x.com/MarkBaii/status/2138200489242087855)（公開X連携で本文を取得、動画未視聴）は、FabのMegascansをClaude CodeでBlenderシーンに組み込み、不足部品をコードまたはPoly Havenで補い、静止画の確認後に一人称10秒動画をColabで約1時間レンダリングしたと報告。既存の素材評価に対する実制作工程の差分（UPDATED）である。一次A++・二次A+の既存評価は維持、今回差分は一次A+・二次A。Evidence: SINGLE REPORT（実演主張、レンダリング実測・AAA品質・23,000点は未検証）、CONFIRMED（[公式無料化](https://quixel.com/news/update-megascans-are-going-free-again)、[Fab Standard](https://www.fab.com/eula)、[Colab制限](https://research.google.com/colaboratory/faq.html)）。Decision: CANDIDATE。
箱庭・宵の泊地では素材別に権利・形式を確認し、まずローカルRTX3050とBlenderで同一カメラ・照明・解像度・サンプルの静止画を比較。必要な場合のみColabのNotebook上でGPU種類、VRAM、時間、フレーム数、転送・画質を記録する。無料GPUは確約されず、常駐・UI迂回等を避ける。素材の単体再配布は禁止。MUSANの固有造形は独自制作を維持。素材取得・実証・課金・導入は別途承認が必要。
