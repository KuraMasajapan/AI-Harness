# Omni-Agent — 多形式ファイルの知覚・再計測Harness

評価日：2026-12-26 JST。Source：Grok Observer recYSQaozr8MLRJlM（12/26 17:42 JST）。
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）。一次：HIGH / CONFIRMED / EXPERIMENT（Grok：多形式データの計測能力、モデル追加学習不要、10.1ポイント向上。依存・再計測のコストに注意）。二次：A+ / CANDIDATE（計測と検証の設計参考、導入未承認）。Evidence：CONFIRMED（公開README・論文要旨・依存定義）、SINGLE REPORT（作者のベンチマーク）、UNVERIFIED（独立再現・Windows/実運用・モデル費用）。

公式：https://github.com/Omni-Verses/Omni-Agent
論文：https://arxiv.org/abs/2612.35524
README blob 6fa11ac7ed78f84298c0b5bdc71335d4a51e66f3、pyproject.toml e06f0ec62792c8c6f33dac49f33d20c1f38f89ac。MIT、Python 3.10+。ffmpeg等が音声・動画で必要。

Senseはデータの構造、形式、単位を確認し、必要箇所を粗い表示から詳細計測へ進める。Mindは複数の独立回答が食い違った箇所を再計測して修正を促す。全データが無条件に読めるわけではなく、126種類のモダリティ目録のうち86をベンチで使用、試験150問。作者による平均+10.1ポイント（難しい知覚課題）、+8.8ポイント（回答精度）はtools-only比較であり独立実証ではない。GPT-6.2-solでは知覚98.1→98.1%、難しい知覚94.8→96.9%と改善幅に差がある。Mind込みはSense比3〜8倍のトークンを使うとの作者説明。147k vs 420k入力トークンの比較も特定のモデル・ベンチに限られる。ローカルモデル利用可、API利用時は別契約と費用。ローカルの形式確認はモデル呼出しなしだが、質問・再計測・音声機能は推論先へのデータ送信があり得る。API/ログ、複数モデルへのデータ送信、コード実行の隔離とファイル権限を確認するまで秘密・個人情報を扱わない。

用途：3Dアセット寸法・マテリアル確認、動画・音声の時間軸、製造CSVのセンサー値など。既存Freehand（最小ツール）・TRINITY（独立検証）・Python/ffmpegによる確定計測に対し、ファイル形式ごとの検査・同じ箇所を再計測する設計が差分。日常全件に多重推論を使う必要はない。まず既存のローカルPythonで既知の数値入りCSV/動画/3D寸法を計測し、Sense方式を参考に単位・ファイル構造・再計測のチェック項目を定義。次に無秘密の固定資料でtools-only/Sense/Mindを比較し、正答数、未確認率、実測トークン、時間、漏えい境界を測定。Mindは難問のみ。インストール・実装・外部API接続・課金なし。

Dedup UNCONFIRMED：12/26の歴史的索引322件（全44ブランチの名称等、現行全本文ではない）、development e904b70の台帳、Freehand/Medha本文及びGrok Inbox199件の名称・URLを照合。同一記録は確認できず。未保存草稿・全本文に未確認範囲あり。保存直前に再照合。
