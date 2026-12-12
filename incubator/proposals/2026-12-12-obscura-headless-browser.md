# Obscura — 自前Web閲覧・軽量ブラウザ基盤

評価日：2026-12-12 JST
Source: Human-submitted
一次評価：A++
二次評価：A+
Evidence: CONFIRMED（公式機能）
Dedup: UNCONFIRMED
Decision: CANDIDATE

## 出典
投稿：https://x.com/liambraus/status/2131437823718748223
公式：https://github.com/h4ckf0r0day/obscura
導入資料：https://github.com/h4ckf0r0day/obscura/blob/main/docs/Installation.md
MCP：https://github.com/h4ckf0r0day/obscura/blob/main/docs/Use-the-MCP-server.md
OpenAI：https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt

## 一次評価
外部Web取得サービスへの依存と利用料金を削減できる可能性があり、A++。Human直接提供につきGrok評価なし。

## 検証結果
Weirでの投稿取得に失敗し、TinyFishで本文取得に成功。
Rust製ヘッドレスブラウザ。V8、CDP、Playwright、Puppeteer、Markdown抽出、MCPを公式資料で確認。Apache-2.0。
30MBのRAM消費、85msのページ読み込みは開発元掲載値であり、独立実測なし。
Windows、macOS Intel/ARM、Linux x86/ARM、Docker対応を確認。iOS向け公式配布は確認できない。
MCPはstdioとHTTPに対応。リモート接続によるiPhoneからの利用は構成上可能だが、ChatGPTの実アカウントでの接続・動作は未検証。

## 重複確認
developmentのファイルツリー、技術判断台帳、Airtableの名称・URL検索を実施。同一技術の保存記録は確認できない。全本文・未保存ドラフトの照合は未完了。

## 二次評価
A+ / CANDIDATE。
既存SNS情報取り込み構想、Hermes、Codex、ChatGPTへの応用価値が高い。
TinyFishの完全置換ではなく、Obscuraを優先し、取得不能時のみ既存ツールに切り替える構成を検証候補とする。
SNSの取得成功率、JavaScript互換性、運用費用は未検証。

## 安全性
HTTP MCPは標準認証を持たない。認証付きHTTPS、ネットワーク隔離、接続先制限、プライベートIPへのアクセス禁止、セッション分離を検討する。
対象サイトの利用規約とアクセス制限を遵守する。検出回避を目的とする運用は採用しない。

## 最小検証
既存PCまたは隔離されたLinux環境で公開Webページ、X投稿、公開商品ページを対象にTinyFishと比較。
取得成功率、本文の正確性、処理時間、RAM消費を測る。
初回検証はログイン不要の公開情報に限定。
次段階で認証付きリモートMCPとiPhoneからの接続を検証する。

## 制約
2026-10-13評価方針原文は未確認。
iOS実機検証、最新版のバイナリ動作検証、性能測定は未実施。
ChatGPTのカスタムMCP接続条件の詳細は公式ヘルプ本文の取得制約により未確定。

Implementation: NOT IMPLEMENTED
Installation: NONE

保存は導入、外部公開、インストール、課金、Core/TRINITY変更の承認を意味しない。