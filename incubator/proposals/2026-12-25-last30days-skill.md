# last30days — 複数媒体の時系列リサーチ

評価日：2026-12-25 JST（12/10既評価・未保存の再照合）
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）
Dedup：EXISTING（過去チャットで評価済み、developmentの既存保存未確認。本日新発見ではない）。12/10の評価記録、development 807aff4のツリー、関連提案・台帳（283c77c0f45d）、Harness Inbox照合。未確認の草稿はあり得るため保存前再照合。
Decision：CANDIDATE（研究・最小検証候補。インストール・採用の承認ではない）
Implementation：NOT IMPLEMENTED / Installation：NONE

Source：Grok Observer rec34cExIQHo1j403（12/7 17:47 JST）。https://github.com/mvanhorn/last30days-skill
一次：MEDIUM / CONFIRMED / ABSORB・EXPERIMENT（複数媒体から情報発掘）。二次：A+（12/10評価維持、横断研究用途のみ）。12/7旧案はB/HOLD、12/10に設計参考へ引き上げ。Evidence：CONFIRMED（README blob 97c0a8b3ad64、MIT LICENSE c7d2838bcc54）、UNVERIFIED（検索の網羅性・精度・費用・安全性・star数推移）。

現行v5のREADMEではReddit、HN、Polymarket、GitHub等を検索、媒体ごとのエンゲージメントと関連度を使って候補をまとめる。各媒体は認証、API、ツールの導入、利用規約、レート制限が異なり、全媒体が無条件無料で動くわけではない。クラウド再順位付けはシェル既存のAPIキーを自動検出し検索語・抜粋を外部推論先に送る場合があり、追加課金や非公開内容を送らないよう注意。人気や賭けのオッズは事実の確度を意味しない。GROWgle由来deep-source-discoveryは発信元と地域・未走査を埋める一次情報探索、こちらは直近の話題や利用者反応の探索で補完関係。Grokと公式Web検索で代替できる範囲が大きく、全体導入・認証・自動インストールは保留。

最小検証案：公開テーマ3件を既存検索手順と比較、公式根拠のユニーク数、重複、到達不能、根拠・時間・費用を記録。外部APIキー・Cookieは使わず、実行前に権限と情報送付先を別途承認。実測なし。
