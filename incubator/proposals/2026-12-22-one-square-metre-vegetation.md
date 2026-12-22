# One Square Metre — 再利用型3D植物表現
評価日: 2026-12-22 JST
Source: Human-submitted
一次評価: A+ (ChatGPT) / 二次評価: A (ChatGPT)
Evidence: CONFIRMED（公開配信コード・MIT表示・技法の存在。動作・ゲームへの移植効果は未検証）
Dedup: UNCONFIRMED（development 802パスで名称・植物関連の一致なし。全本文・Airtable未照合）
Decision: CANDIDATE

- 作者投稿: https://x.com/pradeepXkapoor/status/2135257487913910450
- デモ: https://one-square-metre.lazypers.chatgpt.site/
- Three.jsで草原の風、霜、種子を描画。配信HTMLには作者とThree.jsのMIT表示がある。樹木生成器や編集可能なソース一式ではない。
- 配信コードとライセンスを保管したZIP: One-Square-Metre-vegetation-reference.zip（Library ID: libfile_086e5eebafb88191a797135ed2a2ac28）。ホスティングの末尾自動注入スクリプトのみ除去。実行・完全監査未実施。
- 併用候補: https://github.com/yomotsu/vegetation （MIT、FirTreeMesh、草・花、LOD、WebGL、Three.js r170+）。現行Skyport r180との実行互換性未検証。
- 提案: 植物の種類・高さ・密度・雪・風・seed・品質を設定できる再利用モジュールを作成。草葉の風・陰影の技法を活用し、樹木本体は既存の枝生成または併用候補で補う。実装後の描画に生成AI/API不要。
- 最小検証: 比較版でクリスマスツリー1本と植え込み1か所。同視点で切替し、枝葉の造形・夜景の色・雪・既存装飾・PC/iPhoneフレーム時間を比較。外部コードの精査前は実行しない。公開本編は変更しない。
