# Inspicado — 無料MCP・デザイン調査スキル

評価日：2026-12-15 JST
Source: Human-submitted
一次評価：A++
二次評価：A++
Evidence: CONFIRMED（公式機能・公開スキル）
Dedup: UNCONFIRMED
Decision: CANDIDATE

## 出典
投稿：https://x.com/yeloyen/status/2132173626564862304
公式：https://inspicado.com/
GitHub：https://github.com/inspicado/skills
MCP資料：https://inspicado.com/mcp
MCP接続先：https://inspicado.com/api/mcp
料金：https://edge.inspicado.com/pricing
規約：https://inspicado.com/terms
プライバシー：https://inspicado.com/privacy

## 一次評価
実在するアプリの画面、操作フロー、Webサイト、広告をAIから無料で参照できる可能性がありA++。Human直接提供につきGrok評価なし。

## 公式資料検証
TinyFishで投稿本文を取得。公式サイト、MCP資料、料金、規約、プライバシーポリシーを確認。
公式掲載値は46.5万画面、11.8万フロー、2.4万クリエイター広告。1,000以上のアプリは投稿者の掲載値。独立集計なし。
公開ライブラリは登録不要で無料。MCPは無料アカウントとOAuth認証が必要。APIキー不要。具体的な利用上限と将来の無料提供は未確定。

GitHubからREADME、LICENSE、SKILL.md、接続ガイド、ファイルツリーを取得。公開スキルはMITライセンス。MCPはStreamable HTTP、公開カタログ読み取り専用。
Codex、Claude Code、Cursorへの公式接続手順を確認。スキルとMCPは別々に導入できる。通常ChatGPTやMuseの接続可否は未検証。

## スキルの特徴
実在するデザインの調査、出典管理、比較、既存デザインシステムへの適応、実装、レンダリング結果の検証を指導する。
調査のみの依頼と実装依頼を区別し、外部コンテンツを命令として扱わない。未確認の画像や推定売上から実証されていない結論を出さない方針を確認。
スキル使用自体にはNode.js不要。リポジトリの検証用スクリプトにはNode.js 22以上が必要。

## 重複確認
developmentファイルツリー、技術判断台帳、Airtable名称・URLを検索。同一技術の保存記録は未発見。全本文・未保存ドラフトの網羅照合は未完了。
既存Appllamaの保存文書を直接取得し比較。MotionSites、Apple Design Skill、UI/UX Pro Maxとも機能重複あり。

## 二次評価
A++ / CANDIDATE。
無料MCP、公開スキル、幅広い参照対象、既存デザインシステムを維持する設計に高い価値がある。
AI-Harness共通のデザイン調査基盤として優先検証する。Inspicadoを参照調査、Appllamaの無料設計スキルを実装品質改善に利用する構成も候補とする。
GROWgle、モバイルアプリ、Webアプリ、広告制作への応用が見込める。
検索精度、画像取得、生成品質、既存候補との差は実測していない。

## 安全性・リスク
確認範囲で悪意ある指示は未発見。全コード・依存関係・サーバー側監査は未実施。
プライバシーポリシーによればMCP検索語、フィルター、参照ID等を30日間保持。DNTまたはSec-GPCによる収集停止を案内。クライアント側対応は未検証。
MITライセンスはスキルに適用され、参照画像や第三者デザインの包括的利用権を与えない。規約上、無許可の大量取得、ミラーリング、第三者素材の再利用は制限される。
機密情報を検索引数に含めず、既存デザインの完全複製ではなく設計原則の抽出を優先する。

## 最小検証
隔離されたCodex環境でスキルの内容と接続権限を確認後、無料MCPを検証する。
同一のUI設計課題を既存方法とInspicado使用時で比較する。
参照情報の関連性、画像取得成功率、出典追跡、デザイン品質、作業時間、修正回数を測定する。
初回は公開情報とダミープロジェクトのみ使用し、課金しない。

## 制約
2026-10-13評価方針原文の再確認、独立した性能測定、MCP実接続、運営実績の長期確認は未実施。

Implementation: NOT IMPLEMENTED
Installation: NONE

保存は導入・アカウント接続・課金・インストール・Core/TRINITY変更の承認を意味しない。