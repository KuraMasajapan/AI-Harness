# Lightning AI — 無料CPU Studio

評価日：2026-12-25 JST
Source: Human-submitted / https://x.com/syexiansheng/status/2135953110451331153 （Weirで本文取得・投稿ID照合）
基準：research-dedup 2026-12-19.1（2e1f6d664b91）
一次（ChatGPT）：A++ / 二次：A+ / Decision: CANDIDATE
Evidence: CONFIRMED（公式無料枠・SSH・環境永続化・停止条件）／UNVERIFIED（本人アカウントでの適用、実測、Muse接続）
Dedup: UNCONFIRMED。developmentの814パス、技術判断台帳、Harness InboxのLightning AI・lightning.ai・CPU Studio検索では同一候補なし。全本文・未保存草稿は未網羅。

## 確認結果
- 公式料金表：カード登録不要・同時1台のDefault CPU Studio無料、4 CPU/16GB RAM、4時間ごとに再起動が必要。Freeの永続ストレージ表記50GB。ただし公式Billing FAQはDrive・コンテナイメージの合計10GB超を$0.10/GB/月と説明するため、50GBとDriveの扱いを区別し、契約画面で再確認する。
- ブラウザ内VS Code・ターミナル、SSH、ファイル/パッケージの永続化、ブラウザを閉じた際のバックグラウンド実行に対応。4時間制限は別途適用。アイドル2/10分で停止、常時稼働設定への変更は有料化。学生向け公式資料には4時間以降課金になる記述もあるため、無料状態と停止挙動は実機で確認する。
- 投稿のUbuntu 24.04、GCP、実効15GB RAM、空き331GBは投稿者の報告。実際の割当や331GB永続無料は未確認。GPU、モデルAPI、追加Studioは別料金・クレジット条件。日本からの本人登録・適用は未検証。

## BOSS環境での価値
Dotは調査・自動化、Sites/Vercel/Supabaseは公開・DB向き。LightningはPCをつけずに独立したLinux開発・テスト環境を持ち、Python/Node.js/OSS試作やAIエージェントを一時実行できる点が差分。AetherHub/KaggleはGPU候補、Replitとはブラウザ開発が重なるが、業務メール限定の特典ではなく通常無料CPU枠を明記。MuseはWeb操作/SSH連携が可能か別途検証。Hermes/コトハの24時間無停止運用には4時間制限・自動停止が障害。CPU無料とAI推論無料は異なる。

最小検証：本人承認の上で無料Default 1台のみ作成、端末でCPU/RAM/ディスク確認、無害なサンプルの実行、ブラウザ閉鎖後の処理、停止・再開後のファイル保持、4時間終了時の課金状態、SSH接続を確認。カード・GPU・Always on・秘密情報・実用データは使わない。登録・接続・実装・課金・Airtable変更なし。

Sources: https://lightning.ai/pricing ; https://platform.lightning.ai/pricing ; https://lightning.ai/docs/platform/overview/faq/billing ; https://lightning.ai/docs/platform/build/ai-studio/auto-sleep ; https://lightning.ai/docs/platform/build/ai-studio ; https://lightning.ai/docs/platform/build/ai-studio/connect-to-a-studio-over-ssh ; https://lightning.ai/docs/platform/overview/setups/academia/students ; https://lightning.ai/docs/platform/overview/faq/create-account