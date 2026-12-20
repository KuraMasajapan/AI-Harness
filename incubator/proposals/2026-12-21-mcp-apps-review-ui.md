# MCP Apps — 承認画面の補助表示
評価日: 2026-12-21 JST｜Grok Observer / recwSZWzzP823rb8i｜観測: 12-21 02:42 JST
一次（Grok）: HIGH / CONFIRMED / EXPERIMENT。対話UIを人間の確認に使えるとの評価。
二次: A+ / CONFIRMED（標準仕様） / CANDIDATE。実装・導入未実施。
公式: https://modelcontextprotocol.io/seps/1865-mcp-apps-interactive-user-interfaces-for-mcp
公式: https://apps.extensions.modelcontextprotocol.io/
Intake: https://yanoai.tech/blog/2026-12-20-the-agent-stack-gained-a-screen-99-166-servers-and-the-missing-architecture-layer

SEP-1865でui://リソースをホスト内の制限付きiframeに表示する仕様を確認。99,166件は記事が外部トラッカーから引用した数字で、公式Registry件数としては未確認。Orcaの既存提案にはMCP Appsの言及のみあり、承認UIの評価とは別。developmentの提案・調査Markdown 202件と台帳を照合し、同一の記録なし。未保存の草稿は対象外。
価値は「みはらし畑」の作業下書きなどの可読性。テキストやホスト側の標準フォームで足りれば追加UIは不要。実際の承認・権限判定・監査はホスト側を正本とし、描画側には任せない。最小検証は架空データで表示を比較し、対応ホスト・スマホ表示・非対応時のテキスト代替を確認すること。Dot対応、料金・保守負担、実機動作は未確認。
