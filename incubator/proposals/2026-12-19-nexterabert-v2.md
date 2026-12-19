# NexteraBERT v2 — 軽量文章理解・分類・検索基盤

評価日：2026-12-19
Source: Human-submitted
評価規定：2026-12-19.1
一次評価：A++
二次評価：A+
Evidence: CONFIRMED（公開仕様・作者測定値）
Dedup: UNCONFIRMED
Decision: CANDIDATE
License: MIT

## 情報源

投稿：
https://x.com/peony__snow/status/2133987417522880548

引用元：
https://x.com/peony__snow/status/2133987063095758948

公式：
https://huggingface.co/collections/RikkaBotan/nexterabertv2

日本語対応：
https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base

比較対象：
https://huggingface.co/GeneLab/sokudan-ja-310m
https://huggingface.co/sbintuitions/modernbert-ja-130m

## 概要

日本語・英語対応の軽量エンコーダー。
公開モデル184件、うちGGUF版92件を確認。

日本語対応版は31.5M〜164.5M。
文章分類、自然言語推論、意味類似度、
埋め込み検索、感情分析の学習済みモデルあり。

## 性能

日本語11タスク平均：
NexteraBERTv2 JaEn-base 89.65
ModernBERT-Ja-130M 89.28
ModernBERT-Ja-310M 90.16

事前学習計算量の削減と推論性能を区別する。
H200 NVLの速度測定結果を家庭用CPU・GPUへ
直接適用しない。

## Sokudanとの比較

SokudanはModernBERT-Ja-310Mを基盤とする
日本語意思決定特化モデル。

bool、choice、scoreの汎用判定機能を持つ。
NexteraBERT v2では同等機能を確認できず、
現時点で直接の上位互換とは判断しない。

将来的な小型意思決定モデルの基盤及び
前処理・検索用モデルとして併用を検討する。

## 優先検証対象

- JaEn-base-msmarco-ja
- JaEn-base-jnli
- JaEn-base-jsts
- JaEn-extratiny

## 適用候補

AI-Harnessの意味検索・Proposal重複検出、
Grokレポート選別、Discordコトハ、
Hermesの前処理、BBB補助分析。

## 代替技術

既存Sokudan、TF-IDF、日本語埋め込みモデル、
Jev・Hunch系の軽量判定技術。

## 最小検証

既存Proposalを対象に文字列検索、
TF-IDF、既存埋め込みモデルと検索精度を比較。
CPU処理時間、RAM、誤判定率、
GGUF互換性、独自実装コードの安全性を確認。

既存BBB・Sokudanの稼働環境は変更しない。

## Recall triggers

NexteraBERT、Sokudan、即断、ModernBERT、
System One、Jev、Hunch、意味検索、
重複検出、日本語分類、軽量AI、GGUF、
ローカル推論、AI-Harness、BBB

Implementation: NOT IMPLEMENTED
Installation: NONE

保存は導入・実装・既存モデル変更を承認しない。
