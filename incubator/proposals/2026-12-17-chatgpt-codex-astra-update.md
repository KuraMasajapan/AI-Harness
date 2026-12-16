# GPT-6.3 Astra — 長時間実行とChatGPT/Codex統合

評価日：2026-12-17 JST
Source: Grok Observer
観測日：2026-12-12 JST / 2026-12-16 JST
Inbox: recwIUE3cgTbr0RwB / recv97mGvsQWs1YGR
一次評価：
- Astra：HIGH / CONFIRMED / EXPERIMENT
- ChatGPT統合：HIGH / CONFIRMED / ABSORB
二次評価：両件A+
Evidence: CONFIRMED（公式機能）
Dedup: UNCONFIRMED
Decision: CANDIDATE

## 出典
https://openai.com/index/introducing-gpt-6-3-astra/
https://learn.chatgpt.com/docs/changelog
https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt
https://openai.com/index/chatgpt-for-your-most-ambitious-work/

## 評価
2026-12-11のAstra公開および12-14の統合更新。
Codex・Responses APIのPersistent mode、音声・動画理解、Plus等での同条件のGPT-6.2 Astra比約3倍の利用量を公式資料で確認。
全体契約枠の3倍化ではない。
Plus等ではChatGPTとCodexが共通利用枠を使用し、Instantのテキスト応答は対象外。
Mac向けSkydiveも公開された。

24時間は公式の評価条件であり、全タスクの実行時間保証ではない。
既存契約内の実際の消費量、各端末の展開状況、Skydiveの実機動作は未確認。

## 最小検証
同一課題を通常実行とPersistent modeで比較し、完了率、利用量、時間、承認逸脱を確認する。
既存の利用状況監視と簡単な質問のInstant利用を継続する。

## 制約
developmentツリー、台帳、Airtable名称・URL、利用可能なGitHub検索を照合。全本文・未保存ドラフトおよび2026-10-13評価方針原文は未確認。

Implementation: NOT IMPLEMENTED
Installation: NONE
保存は追加課金・Core/TRINITY変更を承認しない。
