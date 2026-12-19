# AWS Amplify Gen 3 — Basic Plan

評価日：2026-12-19
Source: Human-submitted
評価規定：2026-12-19.1
Stage 1: A++（ChatGPT）
Stage 2: A+
Evidence: CONFIRMED（公式仕様）
Dedup: UNCONFIRMED
Decision: CANDIDATE

## 概要
月額0ドルでホスティング、PostgreSQL、
認証、Data APIを統合利用できるAWSサービス。
2026-11-30発表。東京リージョン対応。

## 主要仕様
- 最大25アプリ、2バックエンド
- 月間転送100GB、CDN100万リクエスト
- CPU 5 vCPU時間/月
- バックエンドごとに100 BCU時間/月
- DBは1ブランチ1GiB上限
- GitHub自動デプロイ、HTTPS対応
- Amplify Basic対象内の超過課金なし

## 注意事項
S3、Route 53、Bedrock等は別料金。
7日間未利用でバックエンドが一時停止。
停止後は手動復帰が必要。
DB容量超過は月次リセットで解消されない。
AWSアカウントの無料プラン期限は別管理。

## 既存環境との比較
Vercel＋Supabase無料構成と機能が重複。
統合管理とAIエージェント向け導入支援に
追加価値がある。ファイル保存費用と
移行負担を考慮し二次評価をA+とする。

## 検証候補
技術評価DB公開、小規模Webアプリ、
GROWGLE等の新規パイロット。

## 最小検証
ダミーデータによる認証・CRUD・自動デプロイ、
利用量監視、停止復帰手順、
対象外AWSリソースの有無を確認する。

## 一次資料
https://aws.amazon.com/amplify/pricing/
https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html
https://docs.aws.amazon.com/amplify/latest/userguide/deploy-backend.html
https://docs.aws.amazon.com/amplify/latest/userguide/deploy-with-ai-agents.md

Implementation: NOT IMPLEMENTED
Installation: NONE

保存は導入・課金・移行の承認を意味しない。

## 関連技術：Agent Toolkit for AWS

一次評価：A++
二次評価：A+
Evidence: CONFIRMED
Dedup: UNCONFIRMED
Decision: CANDIDATE

AWS公式のAIエージェント向け開発支援基盤。
AWS MCP Server、専用スキル、プラグインを提供。
Codex、Devin、Claude Codeなどに対応。

Amplify専用スキル：aws-amplify

導入コマンド：
aws agent-toolkit add-skill --skill-name aws-amplify

### 採用検討理由
Amplify Basicと組み合わせることで、
環境構築・DB・認証・デプロイ・障害調査の
自動化とHuman作業負担の削減が期待できる。

通常のAWS CLIや手動設定でも構築可能。
専用スキルの付加価値は作業手順の標準化、
AWS固有の知識提供、重要操作前の承認確認。

### 注意事項
- Toolkit自体は追加料金なし
- AWSリソースの利用料は別途発生し得る
- IAMによる最小権限制御が必要
- スキルの承認指示は強制的な権限制御ではない
- AI-Harness既存のHuman Authorityを維持
- MuseおよびChatGPT Workからの直接接続は未検証

### 最小検証
専用の検証環境でプレビュー公開、
DB・認証構築、権限境界、費用を確認する。

### 一次資料
https://docs.aws.amazon.com/agent-toolkit/latest/userguide/
https://docs.aws.amazon.com/amplify/latest/userguide/deploy-with-ai-agents.html

Implementation: NOT IMPLEMENTED
Installation: NONE
