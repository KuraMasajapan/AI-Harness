# hypothesis-harness — 仮説が外れた時だけAIを起こす実行設計

評価日：2026-12-26 JST。Source：Grok Observer rect3P9A0N6BDrVzV（12/26 17:42 JST）。
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）。一次：MEDIUM / SINGLE REPORT / EXPERIMENT（Grok：仮説と結果を照合し、失敗時のみAI起動。仮説定義とLinux隔離が課題）。二次：A+ / CANDIDATE（設計の検証候補のみ、実コード導入・自動昇格は保留）。Evidence：CONFIRMED（公開README・runner.py・パッケージ定義）、SINGLE REPORT（作者のデモ）、UNVERIFIED（実測節約率、隔離強度、実運用）。

公式：https://github.com/Wouterbeets/hypothesis-harness
README blob 77cc21c53d326f7d3c37b00266ae3d25a5302205、runner.py 96dc1296dcb887aedf91e2c965ee83b02dabc3dd、pyproject dd16f7f03608ec4709ca84b67cfcbc5240ec6278（0.1.0、Apache-2.0、Python 3.10+）。

通常はプログラムが処理し、次の状態が期待どおりか判定する。不一致・未定義・例外時だけAIを使って改善案を作る。イベント履歴を保持し、候補コードの構文・既存状態への回帰を確認して差し替える。仮説の精度が低いと起動過多、検証していない状態では異常が黙って通る。0%は仮説が成立する区間のLLM利用を意味し、スクリプト自体のCPU・ストレージ・監視は必要。作者のシミュレーション成果・節約率は未追試。Linux bubblewrapがない構成では隔離がなく、Windows実機は未検証。ネット接続・認証投影・AI生成コードの自動昇格は当方の保護境界と整合未確認。実行しない。

BOSSが求める単純ルーティンのスクリプト化と相性が良い。黒板なら「入力形式、ID重複、保存・読み戻しの一致、新規/失敗時だけ報告」、懸賞なら「締切・重複・状態遷移を機械判定、例外だけAI判断」。既存TRINITY/Medhaの承認・検証と異なり、正常時にそもそもLLMを呼ばない設計が利点。ただし単純な検証は通常のスクリプト、テスト、定期実行で代替できる。AI生成コードを自動反映せず、人の承認で採用する。最小検証は合成JSON50件（正常・重複・欠落・不正状態）を既存処理と例外起動方式で比較。正常時LLM呼出し0、例外検出率、誤検出、変更前後の回帰、時間・トークンを測る。秘密・実アカウントを使わず、外部認証・購入・インストール・実装なし。

Dedup UNCONFIRMED：12/26歴史的索引322件、development e904b70の台帳・Freehand/Medha本文、Grok Inbox199件の名称・URLを照合。同一記録未確認、全本文と未保存草稿は未網羅。保存前に再照合。
