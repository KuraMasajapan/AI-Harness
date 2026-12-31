# MyAgentRoam — 2台PCのエージェント作業・証跡をまとめるワークベンチ

評価日：2026-12-31 JST
Source: Grok Observer rec4vRCpCsSl4Df98（12/31 17:43 JST受付）
一次評価：HIGH / CONFIRMED / EXPERIMENT（Grok原評価、複数ノード、Context GC、既存CLI利用、コスト削減期待。維持管理とセッション復元が課題）
二次評価：A / CANDIDATE（検証候補、導入HOLD）
Evidence: CONFIRMED（公開設計・ライセンス・公式導入資料）／UNVERIFIED（実機性能、権限境界、節約、契約枠互換性）
基準 research-dedup 2026-12-19.1（2e1f6d664b91）。development 07b2cc79357b の非切断883パス、BBB・privateを除いたMarkdown 460/460本文、技術判断台帳 8ff7c5665dde、Inbox全220件（Grok209件）を名称・URL・別名で照合。完全一致なし。未保存草稿、他ブランチ、非Markdown本文等は未網羅のため Dedup UNCONFIRMED（確認範囲内の新規候補）。

## 確認事項
既存のCodex、Claude Code、OpenCodeと独自MAR Agentに対応するWeb/PWAワークスペース。Serverが認証・管理、Nodeが実行とファイル、Git、端末を担当。Windows/Linux x64のnpm構成にはNode.js 24.12以上・MySQL・Chromium、Docker構成はLinuxホスト・MySQL 8.4、実行NodeはWindows/Linux/macOSとNode.js 22.13以上。iPhoneから進捗や差分を見られるが、Serverと実行Nodeの稼働・通信が必要。独自AgentのRWC/GCは過去のツール履歴を要約・圧縮する仕組みで、元履歴を消すわけではない。外部CLIで同じGC処理が働くとは未確認。作者の単一50時間ERP事例は推定20.41%の累積コンテキスト入力削減、25.64%容量増を報告（比較は反実仮想推計、独立追試なし）。費用節減とは同義ではない。

公開コアとWindows x64試験的DesktopはApache-2.0。Server/Consoleの製品構成・EEは別のMAR-ESAL-1.0（ソース公開型の独自許諾）。Communityは個人/社内利用無償、Enterpriseは契約が必要。EEを含む製品の再配布や第三者ホスティングは禁止。モデル・稼働電力・クラウド・保守コストは別。セルフホストでも指定モデル事業者に文脈を送信する。Autoは独立した安全境界でなく、予定実行のツール承認は自動化されると公式注記。公開遠隔アクセスは独自の安全な接続が必要。初期管理者パスワードの変更、OS側権限・秘密分離、ネットワーク境界を欠いた運用は不可。

## Harnessへの価値
新ASUSと旧PCを作業Nodeとして用途別に活用し、iPhoneから結果確認する発想に合う。一方、既存Codex Remote、Orca（MIT、2026-12-17評価）、Paseo、AI Agent Terminal、Hermes、黒板で大半を代替可能。追加価値は複数物理PCの統合表示と既存CLIの実行証跡、MAR独自Agentの要約方式。新しいPCを常駐必須にすること・複数AIで利用枠を増やせること・既存ChatGPT Plus認証の無条件再使用は推奨・保証しない。まず既存環境優先。Grokの費用削減期待は未実証。

最小検証（別途承認後）：無秘密のダミーrepoとテスト環境、ローカル/LAN限定で固定版。最初は同一PCの隔離ノードのみ、手動承認・スケジュール/Auto無効。読み取り、2つの非競合worktree、再接続、差分の照合、権限拒否、CPU/RAM/ストレージ、呼出・トークン、再起動復元をOrca/既存Codexと同一条件で比較。価値が確認できてから2台目、外部接続は別判断。Windows10側の安全な運用・更新方針を先行。

Sources: https://github.com/myagentroam/mar ; https://github.com/myagentroam/mar/blob/main/LICENSING.md ; https://github.com/myagentroam/mar/blob/main/CONTEXT_GC_CASE_STUDY.md ; https://github.com/KuraMasajapan/AI-Harness/blob/development/incubator/proposals/2026-12-17-orca-multi-agent-runtime.md

Implementation: NOT APPROVED / Installation: NONE. 保存は採用・認証・導入・Core変更ではない。
