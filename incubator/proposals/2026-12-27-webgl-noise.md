# webgl-noise｜A+ → A+

評価日：2026-12-27 JST
Source: Shader Atlas 定期調査
評価基準：research-dedup v2026-12-19.1（2e1f6d664b91）
Implementation: NOT_IMPLEMENTED

**用途：炎・煙・雲・波・毛の濃淡・面の粗さ・UIの背景などに共通する自然な変動の計算**。2D/3D共通タグ／画面・物体・ワールド空間で利用可能／頂点・フラグメントの関数／GLSL、WebGL（Three.jsへの組込み候補）。

- [公式メンテナのリポジトリ](https://github.com/stegu/webgl-noise)、固定 `22434e04d7753f7e949e8d724ab3da2864c17a0f`、[MIT原文](https://github.com/stegu/webgl-noise/blob/22434e04d7753f7e949e8d724ab3da2864c17a0f/LICENSE)。
- [Classic 2D](https://github.com/stegu/webgl-noise/blob/22434e04d7753f7e949e8d724ab3da2864c17a0f/src/classicnoise2D.glsl)（ソース表記版2024-11-07）はcnoise/pnoise、[Simplex 3D](https://github.com/stegu/webgl-noise/blob/22434e04d7753f7e949e8d724ab3da2864c17a0f/src/noise3D.glsl)（ソース表記最終更新2020-10-14）はsnoiseを含む。いずれも外部テクスチャに依存しない計算。作者の著作権とMIT表示を残す。ashima版/glsl-noise派生は同一系譜で別件として重複収録しない。
- **価値**：毎回AIにノイズ数式を書かせず、同じ既知の関数を再利用できる。例えば宵の泊地の霧・水面細波、箱庭の表面のむら、UIのゆっくりした背景。素材画像の容量を減らせる可能性がある一方、計算量が増えるので端末によって速いとは限らない。ノイズ単体では反射・毛の輪郭・物理的な炎は作れない。
- **既存との差**：Vanta・Water Shader Lab・Paperは完成効果寄り、こちらはその土台になる関数。Skyportの既存実装に類似計算があればそちらを優先し、原コードの所在と権利を整理する。Three/TSL固有のnoiseが使える環境では無理に移植しない。GLSLの同名関数衝突や精度、複数オクターブの負荷、頂点・画面空間差を検証。
- **最小実証案**：同一解像度・色・時間でA=既存の疑似乱数、B=2D classic noise、C=3D simplexを同じ断面で用い、継ぎ目・動きの連続性・fps・GLSLサイズを比較。静止模様と動きは別テスト。BOSSの過去方針どおり、実行時AIは不要。
- Evidence: CONFIRMED（原コード・MIT）、UNVERIFIED（現行制作物への統合・端末性能）。Dedup: UNCONFIRMED（同上）。Decision: CANDIDATE。提案先: `incubator/proposals/2026-12-27-webgl-noise.md`、未保存。

## 照合範囲・次回
research-dedup v2026-12-19.1（blob 2e1f6d664b91）、HARNESS主要4文書とskills README、development 79b306e4（847パス、非切り捨て）、既存初期棚卸し正式ファイル、技術判断台帳、候補関連ファイル名と本文、Harness Inbox 212件（名称・URL等の文字列）、黒板102カードの名称・本文検索。過去322件索引案は前回棚卸しの参照範囲を継承するが本日の候補の全本文再照合ではない。既存Paperのみ一致。全ブランチ・過去会話・すべての実装原コードは未網羅、残る新規2件の重複は未確認。今回は無料Web検索＋GitHub一次コード中心、X新規検索0（無料枠を温存）、課金0。新規インストール・実装・GitHub書込み・Codex利用なし。次は既存Skyport実装の効果単位整理、光と影・水の候補、最近の公式技術投稿の探索を優先する。開発トークンと端末性能は未測定。保存・実証は別途承認。
