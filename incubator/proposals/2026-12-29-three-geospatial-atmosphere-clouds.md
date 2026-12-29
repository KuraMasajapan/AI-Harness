# Three Geospatial — 大気散乱と立体雲

評価日：2026-12-29 JST
Source: Shader Atlas定期探索（Mr.Dots、Grok評価なし）
適用基準: research-dedup 2026-12-19.1（2e1f6d664b91）。重複照合：development c6606a23b9f5（854パス、非切断）、関連19 Markdown本文、技術判断台帳2297ca9ac1de、正式棚卸しa86535091540、Harness Inbox217件（名称・URL・要約等）、黒板12/26–28 Atlasを照合し、同一名称・URLは確認範囲内で一致なし。全ブランチ・未保存草稿・全実装本文は未網羅のためDedup UNCONFIRMED。

一次 A+（空・雲・光線の表現をまとめて評価できる）、二次 A / CANDIDATE（大規模な屋外作品に有用だが負荷と版移行が課題）。Evidence: CONFIRMED（固定版仕様・コード・ライセンス）、UNVERIFIED（現作品への統合、性能、品質）。作者の端末測定はSINGLE REPORT。

## 効果・根幹
空・雲・光／3D、ワールド空間・画面空間の散乱・ポスト処理／GLSL（WebGL）と移行中のWebGPU/TSL。公式 https://github.com/takram-design-engineering/three-geospatial 、固定 https://github.com/takram-design-engineering/three-geospatial/tree/b012ad06d858fc035d88aacfd73f092f93c994e4 （2026-05-27）。@takram/three-clouds 0.7.6、three-atmosphere 0.19.1、core 0.9.1。いずれも同一上流なので別々の重複収録はしない。
[clouds.frag](https://github.com/takram-design-engineering/three-geospatial/blob/b012ad06d858fc035d88aacfd73f092f93c994e4/packages/clouds/src/shaders/clouds.frag)（039696bc74da）は3D散乱テクスチャと深度、一次・二次レイマーチ、太陽方向・地面方向の散乱を扱う。[CloudsEffect.ts](https://github.com/takram-design-engineering/three-geospatial/blob/b012ad06d858fc035d88aacfd73f092f93c994e4/packages/clouds/src/CloudsEffect.ts)（64a5b9e4eb96）は雲の材質・合成、カスケード影の処理を構成。[sky.glsl](https://github.com/takram-design-engineering/three-geospatial/blob/b012ad06d858fc035d88aacfd73f092f93c994e4/packages/atmosphere/src/shaders/sky.glsl)（e9ffba2cbaa8）は大気散乱のルックアップを使用する。雲は密度のある空間として扱うため、平面背景だけを動かす方式とは異なる。
[依存定義](https://github.com/takram-design-engineering/three-geospatial/blob/b012ad06d858fc035d88aacfd73f092f93c994e4/packages/clouds/package.json)（e1c1f29b6da1）ではthree >=0.170.0、postprocessing >=6.36.7、React系はオプション。既存Three.js例のEffectComposerではなくpmndrsのcomposerを使う。READMEは大気と雲がBeta、WebGPU大気とcoreは対応済み、cloudsは作業中と記載。新ノードAPIと現行APIが互換でない予定で、公開された独立フォークを公式の完成扱いしない。

## 用途・代替
Skyportの空・雲海、宵の泊地で夕暮れと雲間の逆光を試せる可能性。Vantaや既存Skyportの自作sky.ts、HDRI/skyboxは静的・軽量で十分な場面が多い。箱庭室内の霧や小さな光だけのために地球規模の雲パッケージ全体を追加する必要はない。公式[clouds README](https://github.com/takram-design-engineering/three-geospatial/blob/b012ad06d858fc035d88aacfd73f092f93c994e4/packages/clouds/README.md)も低品質プリセットで目標未達ならskyboxを選ぶことを推奨。雲層4まで、平均深度近似の重なりアーティファクト、動くカメラの時間的再投影、描画解像度・step数・影コスト、GPUメモリが懸念。地図タイル/外部地理サービスは今回不要・未接続。

## 権利
[ルートMIT](https://github.com/takram-design-engineering/three-geospatial/blob/b012ad06d858fc035d88aacfd73f092f93c994e4/LICENSE)（b43add7ff790）。ただし[atmosphere LICENSE](https://github.com/takram-design-engineering/three-geospatial/blob/b012ad06d858fc035d88aacfd73f092f93c994e4/packages/atmosphere/LICENSE)（90e987ab9a4a）にはBrunetonのBSD系許諾、Epic Games MIT、Apache-2.0等の個別通知、[clouds LICENSE](https://github.com/takram-design-engineering/three-geospatial/blob/b012ad06d858fc035d88aacfd73f092f93c994e4/packages/clouds/LICENSE)（ae6e39ae2ed4）には複数の継承通知・MIT等を含む。個別原文を保持、素材・依存・地図の権利を別確認。MITだけと一括判断しない。

## 最小実証案（未実施）
既存作品を変えず同一の海面・地平線・朝夕2時刻、照明・色・視点を固定。まずA=既存skybox、B=大気散乱のみ。立体雲が必要な場合だけC=低品質の雲を追加し、カメラを水平・高度変更して雲の前後感、地平線、逆光、ノイズ、フレーム時間・容量・メモリを測る。描画目標（例：検証端末で30fps、P95 33.3ms以下）は事前承認して設定。既存実装より差がない/重すぎる場合は採用しない。iPhone16、Windows、実GPU、GLB変換、トークン未測定。インストール・外部通信・実装なし。
