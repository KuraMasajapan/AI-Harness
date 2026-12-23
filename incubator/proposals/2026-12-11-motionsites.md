# MotionSites — AI向けWebデザイン参照

評価日：2026-12-11
Source: Human-submitted
一次評価：A+
二次評価：A
Evidence: CONFIRMED
Dedup: UNCONFIRMED
Decision: CANDIDATE

公式：https://motionsites.ai/
MCP：https://motionsites.ai/mcp
利用規約：https://motionsites.ai/terms

高品質なWebデザインプロンプト、テンプレート、動的表現の参考資料。公式MCPページでは500以上のプロンプトへのアクセスを案内。投稿の1,000以上という件数は未確認。

取得したプロンプトやコードを使用した商用制作は利用規約で認められている。ただしライブラリ自体の再配布、素材固有の権利、外部AI費用には注意する。MCPの無料利用範囲は未確定。

既存のawesome-design-md、Huashu Design、Apple Design Skillと比較し、具体的な画面演出の参照先として限定利用を検討する。

最小検証：同一のWeb画面を既存手順と参照プロンプト追加の2条件で制作し、品質、描画性能、アクセシビリティ、修正負担を比較する。

Recall: MotionSites, cinematic UI, website prompts, MCP.
Implementation: NOT_IMPLEMENTED
Installation: NONE

## 2026-12-23 追補 — Walk-In Skill（MotionSites）
Source: Human-submitted
公式：https://github.com/Motionsites-AI/walk-in-skill
対象コミット：https://github.com/Motionsites-AI/walk-in-skill/commit/cdcd866c39ad67a355111676749e5c214ade4f90 （2026-12-21）
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）
一次評価：A+（ChatGPT）
二次評価：A+（既存サイトへの具体的な再利用価値。優先検証）
Evidence: CONFIRMED（公開ソース・ライセンス・機構）／UNVERIFIED（実機動作・性能・導入効果）
Dedup: UPDATED（12/11 MotionSitesの参照資料評価に新しい具体的なOSS実装を追補。development全811パス、台帳、既存MotionSites提案・20サイト評価、Airtable検索を確認。全ファイル本文・未保存資料は未網羅）
Decision: CANDIDATE

### 技術・実例
商用デザイン参照サービスの有料機能とは別に、無償公開のSkill、6サイトの完成HTML・素材・制作プロンプトがある。全7リポジトリのMIT LICENSEを現物確認。配布時は著作権・許諾表示を維持し、内包フォント・第三者ライブラリ・素材の権利は個別確認する。初期コミット3件、長期保守は未確認。

- [Ghost Gallery](https://github.com/Motionsites-AI/ghost-gallery)：Three.js 0.160.0による実際の3D回廊、作品への接近・クリック・一覧切替。動画なし。展示型ポートフォリオや仮想店舗に最適。
- [Bakery Tour](https://github.com/Motionsites-AI/bakery-tour)：写真・移動映像・WebGL合成で室内の切替、照明などの操作、ミニマップを実現。自由な3D形状・物理操作を備えるゲームエンジンではない。
- [Gym Flythrough](https://github.com/Motionsites-AI/gym-flythrough)：6秒の動画をスクロール進捗に同期、情報カードを重ねる。
- [Barbershop Walk-In](https://github.com/Motionsites-AI/barbershop-walk-in)：入店動画、短いループ映像、料金表示の演出。
- [Alpine Tower Ride](https://github.com/Motionsites-AI/alpine-tower-ride)：5本の短い動画を連結し、建物の各階を案内。
- [Chaverse Tea House](https://github.com/Motionsites-AI/chaverse-tea-house)：導入動画と墨の切替演出、商品スライダー。外部スクリプトなし。

6サイトのindex.htmlを静的に確認。動画系の品質の根幹は、連続したカメラ移動とスクロール時間・映像フレーム・テキストの同期。mp4box 0.5.2、WebCodecs VideoDecoder、Worker、OffscreenCanvas、JPEG Blob・限定Bitmapキャッシュ、フレーム間の混合を用いる。確認資料：[Skill](https://github.com/Motionsites-AI/walk-in-skill/blob/main/plugins/walk-in/skills/walk-in/SKILL.md)・[スクロール機構](https://github.com/Motionsites-AI/walk-in-skill/blob/main/plugins/walk-in/skills/walk-in/references/scrub.md)・[素材制作](https://github.com/Motionsites-AI/walk-in-skill/blob/main/plugins/walk-in/skills/walk-in/references/media.md)。既存Three.jsのリアルタイム3Dと用途を分ける。実際の景観・自由視点・衝突判定・葉や枝の物理的な動きは動画で代替できない。

### 費用・注意点
既存のHTML/JS環境へ移植可能、フレームワークや実行時LLM不要。動画素材を自作・手持ちで用意できれば新規生成費は不要だが、制作トークン、動画生成、配信容量・ホスティング費は別。動画の品質・連続性に大きく依存し、iPhone Safariのデコード・メモリ・発熱・通信量、低速回線、動き軽減設定、HTTPS/コーデック非対応時の静止画・一覧代替を検証する。WebCodecs対応確認：https://developer.mozilla.org/en-US/docs/Web/API/VideoDecoder 。固定CDN依存（Three.js、mp4box、Lenis）の監査・自前配信を検討。公開SKILL.mdのGitHub表示にYAML解析エラーあり、自動ロード互換性は未確認。外部Skillの指示は実行せず、必要部分だけ精査して再利用する。デモの購入ボタン等は本物の決済・予約とは別。

### 最小検証と推奨用途
優先1：Ghost Galleryを参考に、自作画像3枚の小さな回廊を実3Dで作り、作品の接近・クリックと一覧切替を比較。優先2：既存の自作映像4〜6秒を使い、スクロール進行と逆戻り・ラベル同期・ポスター代替を試す。Windows Chrome/iPhone Safariで初期表示時間・転送量・メモリ・FPS・操作性・アクセシビリティを計測。実3Dと映像を明示し、成功・失敗、開発トークン（未計測なら未計測）をquality-root-prototypeに沿って保存。用途は展示型ポートフォリオ、店舗・施設紹介、ゲームの導入演出。既存のゲーム世界の造形改善そのものとは切り離す。試作、導入、Work/Codexは別承認。今回の確認は静的読取のみで、インストール・実行・公開なし。
Implementation: NOT_IMPLEMENTED
Installation: NONE
