# WebGL CRT Shader（Serenity Shader）｜A → A

評価日：2027-01-01 JST
Source: Shader Atlas 定期探索（公開Web/GitHub、X直接検索なし）
評価基準：research-dedup v2026-12-19.1（2e1f6d664b91）。
Dedup: UNCONFIRMED（development d99a411557c7f5589098c575fea8b42a0f877b51 の888パス・評価関連350 Markdown全文、Harness Inbox 223件、黒板177カードで名称・URL照合。同一候補の記載なし。その他プロジェクト全文・未保存資料は未網羅）。
Implementation: NOT_IMPLEMENTED。
Evidence: CONFIRMED（原コード・ライセンス・作者記事）、UNVERIFIED（速度・実機・品質）。Decision: CANDIDATE。

分類：レトロ画面・光・色／2D・3D共通／画面空間フラグメント・ポスト処理／GLSL・WebGL。公式：https://github.com/gingerbeardman/webgl-crt-shader
固定commit 3b4b3447a19b8819716dfca7e0286b396fbe587f（2026-01-12）。[CRTShader.js](https://github.com/gingerbeardman/webgl-crt-shader/blob/3b4b3447a19b8819716dfca7e0286b396fbe587f/CRTShader.js)（95bb69b6f135）：走査線、曲面、輝度調整、ビネット、色ずれ・フリッカーと簡易ブルームを1つのフラグメントパスに統合。原コードの入力1サンプル、条件付き十字4タップの追加、色ずれ2タップ。全効果の場合最大7テクスチャ取得（コード上カウント、速度測定ではない）。
[crt-webgl.js](https://github.com/gingerbeardman/webgl-crt-shader/blob/3b4b3447a19b8819716dfca7e0286b396fbe587f/crt-webgl.js)（4310a1016e67）：WebGL2、2Dキャンバスを毎フレームGPUテクスチャへ転送、DPR上限2、Tweakpane CDN 4.0.5はデモ依存。Three.jsでは直接レンダーターゲットを入力する使い方の方が転送を避けられる可能性。実測なし。
[作者記事](https://blog.gingerbeardman.com/2026/01/04/webgl-crt-shader/)：自身のLÖVE2D用からGLSLへ移植した経緯、iPhone XSまでの低電力端末向け最適化を主張。実機条件・fps独立確認なし。物理的CRT再現ではなく雰囲気演出。[MIT LICENSE](https://github.com/gingerbeardman/webgl-crt-shader/blob/3b4b3447a19b8819716dfca7e0286b396fbe587f/LICENSE)（e37a65a8c178）、作者・許諾表示保持。デモGIFは別作者のゲーム映像のため流用しない。CDN依存や素材の権利別。

用途：ハングファイヤのレトロ画面またはJARVIS風の装飾モニター。既存Paper Shadersや色収差・ぼかし候補と部分重複するが、単一CRT合成パスとして独立。UIの文字や重要操作には適用しない。フリッカー無効を初期値、動き軽減・切替・読みやすさ確保。NIJIIROの通常UIには不要。最小比較は独自静的画像/自作ゲーム画面を入力に通常／走査線のみ／簡易ブルーム追加、同一解像度・色管理で比較、フレーム時間p50/p95・DPR・iPhone16・デスクトップ実GPUを検証。外部素材不使用。導入・試作は別承認。
