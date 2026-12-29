# 電子部品3Dライブラリ（sin1n24/electronic-parts-3d）

評価日：2026-12-29 JST
Source: Human-submitted（黒板フォーム）
原投稿：https://x.com/sin1west/status/2137203202785464388 （Weirで投稿本文取得・投稿者一致、動画未視聴）
公式：https://github.com/sin1n24/electronic-parts-3d
公開カタログ：https://sin1.studio/electronic-parts-3d/
確認版：1.15.0（2026-12-29）、固定コミット c6b42a8f44280beba03579a19f5199ac44c44c54
適用基準：research-dedup 2026-12-19.1（2e1f6d664b91、現development統治資料確認）
一次：A++（ChatGPT、実寸を意識した電子工作・筐体・治具設計への直接利用価値）
二次：A+（ChatGPT、国内調達品の型番・寸法・モデル・出典が構造化され、AIが形状だけを推測する工数を減らせる可能性。物理寸法の検証・素材権利は個別確認）
Evidence: CONFIRMED（原投稿、固定版のREADME・ライセンス・メタデータの全件数とパス照合・保存数値の数式確認）。SINGLE REPORT（作者の測定・図面重ね合わせ・第三者CAD読み込みについての作者報告）。UNVERIFIED（実物寸法、全CAD形状の読み込み、プリント精度、AI省工数、互換性）。
Decision: CANDIDATE（資産参照・設計前の確認用）。製造への無条件利用や一括再配布は承認しない。
Dedup: UNCONFIRMED。development a66654357525（856パス、非切断）、関連42 Markdown本文（CAD、3D、素材、電子工作等）、技術判断台帳、Harness Inbox217件（名称・URL・要約など）を照合。同一名称・URLは確認範囲内で一致なし。全ブランチ・未保存草稿・すべての実装本文は未網羅。

## 投稿から現在版への更新

原投稿は12/28 JST時点で216種の公開を案内。現在の[固定README](https://github.com/sin1n24/electronic-parts-3d/blob/c6b42a8f44280beba03579a19f5199ac44c44c54/README.md)（a1d5fb185abd5）は435種と明記。実際に固定版の[library.json](https://github.com/sin1n24/electronic-parts-3d/blob/c6b42a8f44280beba03579a19f5199ac44c44c54/%E3%83%87%E3%83%BC%E3%82%BF/library.json)（ca14154df639）の239個の一意なIDと、各vendor JSONの配列を読み、合計435種を照合。435種類のモデルは外形・寸法・元の型番と結び付けるもので、単一の規格準拠モデル集や電子回路シミュレータではない。元投稿の216は矛盾ではなく旧版の件数。

|区分|件数|形式・許諾|
|---|---:|---|
|秋月電子中心のデータシート由来|239|STEP/STL/色付き3MF、CC BY 4.0|
|M5Stack公式由来|64|STL/3MF、MIT|
|Adafruit公式由来|70|STL/3MF、MIT|
|Waveshare公式由来|20|STL/3MF、Apache-2.0|
|Espressif公式由来|35|STL/3MF、CC BY-SA 4.0（例外あり）|
|作者の基板・キット|7|STL/3MF、一部STEP、CC BY 4.0|

固定ツリー5641パス（非切断）の拡張子数はSTEP268、STL461、3MF461。品種と形状ファイル数は同じではない。主要239件のファイル参照795（265×3）、vendor・作者196件のSTL/3MF参照392について実在パスをすべて照合、欠落0（ファイル内部の読み込み保証ではない）。例として秋月商品コード114891、THBP07-043CBは[公式販売ページ](https://akizukidenshi.com/catalog/g/g114891/)の型番一致、[STEP原本ヘッダー](https://github.com/sin1n24/electronic-parts-3d/blob/c6b42a8f44280beba03579a19f5199ac44c44c54/STEP/thbp07.step)（e7175a5be3e4、115833 bytes）のISO-10303-21/AP214、ShapeKit出力を確認。データシートPDFはWeb取得失敗のため図面そのものの独立測定は行っていない。

## AIにとって価値がある理由

library.jsonには対象部品・メーカー・秋月コード・データシートURL/版/SHA・寸法・座標原点/向き・推定部分・穴位置・注意・実測状態・関連ファイルの参照があり、AIが画像から寸法を推測する必要を減らす。[parts.csv](https://github.com/sin1n24/electronic-parts-3d/blob/c6b42a8f44280beba03579a19f5199ac44c44c54/%E3%83%87%E3%83%BC%E3%82%BF/parts.csv)は表形式で索引可能。[catalog/list.js](https://github.com/sin1n24/electronic-parts-3d/blob/c6b42a8f44280beba03579a19f5199ac44c44c54/catalog/list.js)（57bd02bab83e）は名称・型番・コードの検索用正規化や絞り込みを実装。カタログ自体の操作・通信は未テスト。全repoを無条件に読むのでなく、必要な型番と関連JSON/モデルだけを選んで既存のBlender・CAD/FreeCAD・Solidra等に渡すと、負荷とストレージを抑えられる可能性。

既存の[Text-to-CAD](../incubator/proposals/2026-10-12-text-to-cad-manufacturing-workflow.md)、[CAD MCPトークン効率](../incubator/proposals/2026-11-21-cad-mcp-token-efficiency.md)、BOB・Blenderは形状を作る側、こちらは既製品形状を設計の前提として使う部品ライブラリ。Poly HavenやNVIDIA SimReadyが主にリアルな3D表示を補う資産なのに対し、電子工作では穴・基板外形・端子の位置が重要。BOSSのPC/スマホ周辺小物やM5Stackの簡単なホルダー、非機密の工作ケース、製造業向け治具の試作に適合。メーカー公式データがある場合は公式のCADを優先、KiCad公式ライブラリ・メーカーCADも併用。STEPはCAD軸・面・穴等の精密設計用、STL/3MFはメッシュ（STLは通常色なし、3MF色は目安）。BlenderへSTEPをそのまま取り込めると断定せず、対応CADでSTEPを使用、表示用にはSTL/3MF等を適切に変換する。形状・色・正確さは別の属性。

## 精度に関する重要な注意

作者は未実測と明記。239件のJSONからA143／B78／C18、measured_on_real_part=false 239件を実数確認。Aは主要寸法が図面由来、Bは採寸・推定箇所あり、Cは大まかな形状用途。Aでも実測済みとはならない。JSONの2088寸法について登録名目値とモデル値を許容値内か再計算し超過0だが、入力した値の照合であり実STEPの測定ではない。作者の[dimensions.csv](https://github.com/sin1n24/electronic-parts-3d/blob/c6b42a8f44280beba03579a19f5199ac44c44c54/%E3%83%87%E3%83%BC%E3%82%BF/dimensions.csv)（a0abf3441d2d）も2088項目。[実測チェック表](https://github.com/sin1n24/electronic-parts-3d/blob/c6b42a8f44280beba03579a19f5199ac44c44c54/%E3%83%87%E3%83%BC%E3%82%BF/%E5%AE%9F%E6%B8%AC%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF%E8%A1%A8.csv)（240bf33383a9）749行は実測値なし。図面重ね合わせ92図（中央値ずれ最大0.075mm、縦横縮尺・位置調整あり）、Solidra開発者の1.14.0版STEP265件の読み込み確認は作者からの報告で独立検証ではない。さらに[pin_fit.csv](https://github.com/sin1n24/electronic-parts-3d/blob/c6b42a8f44280beba03579a19f5199ac44c44c54/%E3%83%87%E3%83%BC%E3%82%BF/pin_fit.csv)（e833a4ff854b）98行のうち41行で半径の余裕が負。曲げ・弾性・角ピン等が数値に影響するため41部品の不良という意味ではないが、寸法表の「許容内」だけで穴に必ず入ると判断しない。部品製作・ケース発注・基板発注の前に現物採寸と干渉検証が必要。Waveshareは小部品を箱に置換/省略、M5Stackは外形STLと見栄え用追加形状を含む3MFを区別。公式データ由来も現物測定は未実施。

## 権利と再利用

[ルートLICENSE](https://github.com/sin1n24/electronic-parts-3d/blob/c6b42a8f44280beba03579a19f5199ac44c44c54/LICENSE)（a47958339e44）と個別LICENSEを確認。CC BY 4.0は帰属・ライセンスリンク・変更表示が必要。素材単品のそのまま販売を遠慮してほしいという作者の希望はライセンス追加条件ではない。尊重する。M5StackとAdafruitは上流の固定版LICENSEと一致（2bd55bead006、19a9cd8546f6）。WaveshareはApache-2.0、代表1製品の固定上流LICENSEも確認、全20製品までは確認していない。変更表示・該当NOTICE保持。EspressifはCC BY-SA 4.0 with KiCadの電子設計に関する例外、[上流LICENSE](https://github.com/espressif/kicad-libraries/blob/d5b68fd9269c639b3a60681e00b91df33b4db4a3/LICENSE.md)を確認。改変した形状を配布する場合は原文の継承条件を確認、筐体設計への例外の適用は断定しない。商標・意匠・特許は別。カタログの変換済mesh/thumbも各vendorライセンスを保持。MIT/CC0の一括素材集と混同しない。他者の画像・製品デザインの権利を別途確認。採用時は品番/固定版/由来/ライセンス/変更の記録を添え、全435種を無断複製しない。

## 最小検証案（未実施、別承認）

既存成果物を変更せず、GRADE Aのスイッチ1点またはM5Stack公式外形1点を選択。対象ファイル・実寸・型番・単位を固定し、CADでSTEP（ある場合）の読み込み、寸法・姿勢・穴の照合。仮の非機密ケースを作って部品との干渉と組立余裕を確認し、購入する前に準備できる測定表を用意。手元の実物がなければ「設計参考」まで。A=手動再造形、B=上流素材参照で制作時間・入力の間違い・部品形状・CADの互換性・データ量を比較。実機検証・物品購入・印刷・電気的安全性・実測トークンは未実施。無料モデルで追加課金なしの可能性は高いが利用するCAD・プリント・部材は別。今回は評価のみ、OSS実行/ダウンロード/実装/課金/GitHub書込み/Airtable変更なし。Weir無料枠2クレジット使用、残4792。
