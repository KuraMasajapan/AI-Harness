# ゲーム演出のおもちゃ箱（Game Feel Toybox）

評価日：2026-12-21 JST  
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）  
出典：[紹介投稿](https://x.com/BeyondTheBoxCN/status/2134702874894491667)／[作者の告知](https://x.com/ryma_jp/status/2134227640236322852)／[作者の案内](https://x.com/ryma_jp/status/2134227643151380494)／[公式デモ](https://gamefeel.rymajp.com/ja/)

- **一次 A+（ChatGPT、本人持込）**：ゲーム演出の候補を短時間で比べ、実装担当に意図を渡せる。Hangfireに用途がある。
- **二次 A / CANDIDATE（研究候補、未実装）**：3Dデモを2Dゲームの仕様や数値へ直輸入せず、演出を試す外部の比較台として使う。
- **証拠**：CONFIRMED＝公式説明・画面表示で18種類、左右比較、共有、AI用プロンプト出力の案内。作者は無料・登録不要と案内。UNVERIFIED＝書き出し実動作・エンジン別互換性・iPhone操作・ソースや素材の商用利用条件・Hangfireでの効果。紹介投稿の80msは調整例で、推奨値としない。
- **重複 UNCONFIRMED**：developmentの提案198件のファイル名、技術判断台帳、関連2提案、GitHub検索、Airtable Harness Inboxの名称・ドメイン・投稿ID等で同一記録は見つからず。全ファイル本文・未同期草稿は未確認。既存のpixelfxは素材、game-feelスキルは実装指針。左右比較からAI向け指示を作れる点が別価値。
- **最小検証**：同じHangfireの着弾リプレイで現行・控えめ・強めを比較し、着弾の見分けやすさと連続時の視認性を確認。Canvasの見た目だけとし、弾道・ダメージ・地形・ターン進行は不変。単発なら既存CanvasのON/OFFで足りる。Three.js導入、素材転載、本番変更はしない。