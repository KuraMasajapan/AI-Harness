# OpenWorker — アプリ用Harness SDKとローカルAI同僚

評価日：2026-12-25 JST（12/10既評価・未保存の再照合）
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）
Dedup：EXISTING（過去チャットで評価済み、developmentの既存保存未確認。本日新発見ではない）。12/10の評価記録、development 807aff4のツリー、関連提案・台帳（283c77c0f45d）、Harness Inbox照合。未確認の草稿はあり得るため保存前再照合。
Decision：CANDIDATE（研究・最小検証候補。インストール・採用の承認ではない）
Implementation：NOT IMPLEMENTED / Installation：NONE

Source：Grok Observer rech1GCYGgZv53J5V（12/8 17:43 JST）。https://github.com/andrewyng/openworker
一次 HIGH / CONFIRMED / EXPERIMENT・REPLACE（Grok原案）。二次 A+（12/10のSDK設計参考評価を維持。Windows版実導入はHOLD）。12/8の会話は参考・導入見送り、置換は未承認。Evidence：CONFIRMED（README a6b8e83b99e、SDK README 23d62be80f3e、MIT LICENSE 60d3824636ee）、UNVERIFIED（実機性能・隔離強度・総消費枠）。

公式説明でデスクトップは既存Pythonエンジン、SDKはRustエンジンをTypeScript子プロセスまたはRust組み込みとして利用する別実装。SDKはアプリ側がUI・認証・所有者・ツール・ポリシーを管理し、ループ・ツール呼出・永続セッション・承認・ストリーミングを担当。Ollamaなどローカルモデルまたは自前のクラウド契約・APIキーを使用可能。OSSは無料でもモデルとホスト費は別。OpenShellは設定されたシェル/ファイル処理の隔離で、アプリコールバックはアプリ権限で動く。Windowsの配布は公式README上未署名、SmartScreen警告。デスクトップのSlack・定期タスク等をそのままユーザーのクラウド常駐・iPhoneや既存Muse連携に転用できる証拠はない。

既存AI-Harness・Freehand・OpenMausBot・Hermesと比較し、独自黒板/フォーム等のアプリ側UIと安全なエージェント実行ループを分離するSDK構成が差分。現状のDot/Code運用を置換せず、実アプリで必要になった時に隔離したダミーアプリ、ローカルモデルまたは明示承認済み枠で、ファイル読み取り・書き込み拒否・再開・監査ログ・費用を比較。署名済み配布、権限境界の実測を導入再評価条件とする。
Sources：https://github.com/andrewyng/openworker ; https://github.com/andrewyng/openworker/tree/main/harness ; https://github.com/andrewyng/openworker/blob/main/LICENSE
