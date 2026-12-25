# Medha — 検証優先のRustエージェントHarness

評価日：2026-12-25 JST（12/10既評価・未保存の再照合）
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）
Dedup：EXISTING（過去チャットで評価済み、developmentの既存保存未確認。本日新発見ではない）。12/10の評価記録、development 807aff4のツリー、関連提案・台帳（283c77c0f45d）、Harness Inbox照合。未確認の草稿はあり得るため保存前再照合。
Decision：CANDIDATE（研究・最小検証候補。インストール・採用の承認ではない）
Implementation：NOT IMPLEMENTED / Installation：NONE

Source：Grok Observer reczNlp2FsZv5OBcm（12/7 17:47 JST）。https://github.com/kashyaprajharsh/medha-agent
一次 HIGH / SINGLE REPORT（公開repo存在、ベンチマーク作者報告） / EXPERIMENT。二次 A+（12/10の修正評価を維持、検証ゲートの構造参考）。12/7旧案A。Evidence：CONFIRMED（README fe092e213a66、Apache-2.0 LICENSE 261eeb9e9f8b）、UNVERIFIED（防御実効性・ベンチ再現・Windows実機）。

公式READMEは許可されていないツール拒否、Bash構文解析による実行前チェック、承認・実行・観察、書き込みバックアップ、ハッシュ連鎖イベントログ、任意の決定的検証器を説明。WindowsはOSサンドボックス無し、macOSはホストへフォールバックし得る、Linuxは隔離なしのコマンド拒否と明記。コマンド監査はOS隔離の代替ではない。プレ1.0の若い製品。72.9%・21ハーネス中最高という数値は作者自身の実行・採点で、独立優位性未検証。OSS自体は無料だが外部モデル、計算機の利用費と正規認証条件は別。

既存TRINITYの証拠・承認分離、OpenGuardrailの行動ゲート、Freehandの簡素さと比較し、モデルが提案する行動を決定的な実行境界とイベント証跡で確認できる設計に参考価値。導入せず、無秘密の隔離環境で許可された読み取り、拒否される書き込み、承認対象と実行引数の一致、ログ改変検出、回復と処理時間を同一条件比較。WindowsはOS隔離が確保されるまで実運用を保留。実行・認証・インストールは未実施。
Sources：https://github.com/kashyaprajharsh/medha-agent ; https://huggingface.co/spaces/harness-hub/harness-leaderboard
