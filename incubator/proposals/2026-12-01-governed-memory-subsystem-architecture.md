---
title: Governed Memory Subsystem Architecture
date: 2026-12-01
status: CANDIDATE
source_type: Human-submitted
signal_type: IDEA
stage_1: A++
stage_2: A++
dedup_status: UNCONFIRMED
implementation: NOT_IMPLEMENTED
---

# 統治型長期記憶サブシステム設計

## 1. 出典

https://x.com/meow2149/status/2126748351265968611

評価担当：ChatGPT GPT-6.2

Grok評価：なし（Human直接提供）

## 2. 一次評価：A++

既存の記憶管理技術を統合した具体的な設計提案であり、AI-HarnessのMemory、Skills、Governance、Local AIに横断的な価値がある。

## 3. 提案されている構成

- Memory Admission：記憶の選別と出典管理
- Hierarchical Memory：L0/L1/L2の階層化
- Dual-path Writing：同期・非同期の二経路書き込み
- Active Memory Retrieval：能動的な複合検索
- Dreaming：記憶の統合・訂正・昇格・降格
- Temporal Memory：双時態管理・失効・忘却
- Memory Governance：権限・用途・作用域の管理
- Procedural Memory：検証済み経験のSkill化
- Storage Architecture：SQLite中心のローカル構成

## 4. 技術的根拠

関連する公開技術：

- Hermes Agent：https://github.com/NousResearch/hermes-agent
- SQLite FTS5：https://sqlite.org/fts5.html
- sqlite-vec：https://github.com/asg017/sqlite-vec
- Graphiti：https://github.com/getzep/graphiti
- Letta：https://github.com/letta-ai/letta

証拠状態：

- CONFIRMED：個別構成技術の存在と公開仕様。
- SINGLE REPORT：投稿者による統合設計。
- UNVERIFIED：統合システムの実装、性能、安全性。

## 5. 既存研究との重複

関連する保存済み資料：

- 2026-10-10-mind-mem-governed-memory-candidate.md
- 2026-10-23-orrery-persistent-agent-memory.md
- 2026-09-20-temporal-context-layer.md
- 2026-11-11-grok-observer-2026-11-03-to-10-evaluations.md

段階的読み込み、Human Authority、時系列記憶、Dreaming、ローカル記憶管理には既存研究がある。

developmentのファイルツリー、関連Proposal本文、技術判断台帳、Airtable関連検索を実施。同一投稿に関する記録は確認されなかった。ただし全ファイル本文の網羅的照合は未完了。

## 6. 重点研究対象

1. 出典の派生関係を追跡し、同一根拠の再引用による信頼度の誤上昇を防止する。
2. Tombstoneと書き込み時の再確認により、削除済み記憶の復活を防止する。
3. Git上のSkillバージョンと実行時の有効バージョンを分離する。
4. 検索候補の抽出前に権限・用途・作用域を制限する。
5. 事実の信頼性と命令の実行権限を分離する。

## 7. 費用・安全性

OSS中心の無料構成が可能。LLM推論・Embedding・保守費用は別途発生し得る。

SQLiteへの統合だけではアクセス制御、記憶汚染防止、完全削除、安全なバックアップは保証されない。

既存GitHub Source of Truthの置き換えは推奨しない。

## 8. 最小検証

隔離した模擬データ環境において、以下を検証する。

- 同一根拠の重複引用で信頼度が増加しないこと。
- 削除前に開始した処理が削除後に記憶を復活させないこと。
- 未承認のSkill更新が有効化されないこと。
- 権限外の記憶が検索・取得・注入されないこと。

全項目について既存Harnessとの比較を実施する。

## 9. 二次評価：A++

判断：CANDIDATE（設計研究候補）

個々の技術の新規性よりも、統合設計と実行時統治の具体性を評価する。

現時点では全面導入ではなく、重点研究対象の個別検証を推奨する。

## 10. 制約

2026-10-13評価方針原文は未確認。

保存は研究記録の保持を目的とし、実装、インストール、Core変更、TRINITYのsealed境界変更、既存記憶の移行を承認するものではない。
