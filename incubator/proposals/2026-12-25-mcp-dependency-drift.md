# MCP依存関係の固定 — Pinned but Not Frozen

評価日：2026-12-25 JST（12/10既評価・未保存の再照合）
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）
Dedup：EXISTING（過去チャットで評価済み、developmentの既存保存未確認。本日新発見ではない）。12/10の評価記録、development 807aff4のツリー、関連提案・台帳（283c77c0f45d）、Harness Inbox照合。未確認の草稿はあり得るため保存前再照合。
Decision：CANDIDATE（研究・最小検証候補。インストール・採用の承認ではない）
Implementation：NOT IMPLEMENTED / Installation：NONE

Source：Grok Observer recO0H5WnGcwqoPzg（12/7 17:47 JST）。一次 HIGH / CONFIRMED / ABSORB・EXPERIMENT。二次：A+（12/7・12/10判断維持、ローカルMCPの起動前検証）。Evidence：CONFIRMED（CSAの研究ノートとnpm/uv公式仕様）、UNVERIFIED（BOSS環境における具体的な侵害・再現）。

CSA AI Safety Initiativeの2026/11/15レポートは、トップレベルをバージョン指定しても推移依存を再解決する環境ではコードが変化することを指摘。引用されたCorelight確認では35サーバー中23件がインストールまたはビルド時に公開レジストリ依存を解決、同一コミットの環境で複数構成を観測。毎回必ずネット取得するのではなくキャッシュ再構成時等が危険。Git SHAのみの固定も依存までは保証しない。既存の承認ゲートは起動設定への同意であってコードハッシュ保証とは限らない。

候補対策：使用中MCPの棚卸し、発行元・版・依存ロック・内容ハッシュ・実行権限を確認し、レビュー済みアーティファクトやdigest固定イメージを検討。npm ciとuvのロック/オフライン動作を公式仕様で確認。install scriptの制限と新規release待機期間は補助、固定した既知脆弱性の放置も危険なので更新時の審査を維持する。すでに信頼済みのリモートMCPや公式connectorで代替できれば優先。工数・保持容量・更新手間、ロック済み依存自体の危険が残る。インストール、設定変更、Core昇格なし。

最小検証：無秘密の隔離環境・テスト用の無害な依存ツリーで、トップ固定と推移固定の再現性、ネットワーク無し起動、更新差分、拒否を比較する。事前承認後のみ。
Sources：https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-server-dependency-drift-20261115-csa-s/ ; https://docs.npmjs.com/cli/npm-ci/ ; https://docs.npmjs.com/using-npm/config/ ; https://docs.astral.sh/uv/concepts/projects/sync/ ; https://docs.astral.sh/uv/reference/cli/
