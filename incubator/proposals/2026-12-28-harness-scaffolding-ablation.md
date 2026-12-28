# Harnessの軽量化：モデル更新ごとに補助手順の効果を再測定する

評価日：2026-12-28 JST
Source: Grok Observer recPFtAxvCljajh0j（12/28 17:43 JST、実createdTime基準）、recICniLc07E1Bb3K（11/29 17:42 JST、旧空欄の追加照合）
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）
一次（12/28）：HIGH / MULTIPLE REPORTS / ABSORB・EXPERIMENT（Grok原評価。不要な補助手順、モデル更新、保守低減）
一次（11/29）：HIGH / SINGLE REPORT / EXPERIMENT（Grok原評価。持ち運べる検証器・Skills・記憶・ワークフロー）
二次：A+ / CANDIDATE（設計研究・検証方法の候補、導入未承認）
Evidence: SINGLE REPORT（3〜6か月で補助手順が不要になるという提唱者の意見）、CONFIRMED（投稿本文・関連ベンチ一次資料・AGENTS.md規格の公開）、UNVERIFIED（当該の削除効果、最適な更新頻度、BOSS環境での性能）

## 一次情報・主張の区別
- 12/28投稿：https://x.com/clearspaceai/status/2137469333861224610 （FxTwitter本文照合）。再試行・ルーティング・プロンプト補正を、それが補うモデルの弱点と結びつけ、モデル更新後に機能を外した条件で比較し、寄与しないものを除くという提案。3〜6か月という期限は実測根拠なし。Grokが言及するNicolas Bustamanteの別投稿は原典URL未特定で独立確認なし。
- 11/29旧レポートの元投稿：https://x.com/renchu_song/status/2126753272065372185 （FxTwitter本文照合）、作者記事 https://harnessrouter.ai/blog/harness-engineering-is-a-commodity 。検証器、標準Skills、セッション非依存記憶、作業の受け渡しグラフを自分の資産として保持するという提案。商業サービス運営者の論旨であり、全ハーネス同一の証明ではない。
- ベンチ公式 https://www.harness-bench.ai/ 、https://github.com/Qihoo360/harness-bench 。300の隔離タスク（一般274、マルチモーダル26）、独自テストで採点。九つのモデルでharness間5〜9.5ポイント差、Qwen3.8-27Bでは39.2ポイント差との作者報告。モデル別harness選択でheld-out満点率が2.53〜2.73ポイント改善した一方、平均点の差は±0.14ポイント以内。平均値の近さは各仕事で同じ性能を意味しない。ベンチ独立追試なし。規格 https://agents.md/ は共通Markdown形式で、Linux Foundation傘下AAIF管理と確認。各製品の権限や実装の互換性は別。

## AI-Harnessにどう使うか
既存Core/WORKFLOWは小規模な仕事に過剰な計画を求めない。Freehand（2026-12-03）は最小ツール、hypothesis-harness（12/26）は異常時のみモデル起動、Medha（12/25）とTRINITYは検証・統治、Experience Rot（12/4）は古い経験の再有効性確認。今回の差分は「補助手順の弱点対応タグ＋モデル更新時の有無比較＋廃止判断」という定期メンテナンスの方法。すべてAIに任せるという意味ではない。人の承認、権限、個人情報、外部書込、sealed境界、成果物検証、スクリプトで確実な処理は性能上の補修ではなく必須の守りとして維持。簡素化を理由に権限や検証を削除しない。トークン・API費・時間削減は未計測。

## 最小検証案（未実施）
1. 定型黒板巡回や3D実証の模擬受付など、固定20〜30件の無秘密テストと合格条件を用意する。
2. 非安全系の補修だけを一つずつ切り替え、同一モデル・同入力・同実行権限でA現状、B補修OFF、Cスクリプト置換を比較。モデル更新時に同じ試験を繰り返す。
3. 正常完了率、検証失敗、再試行、誤拒否、トークン、時間、費用、保守行数を記録。安全・承認違反は0件必須。差が小さい場合は複数試行して判断する。削るのは証拠があり復帰可能な補修のみ。元版を保持、Human承認後に採用。
4. 既存SkillやMarkdownとファイル形式を優先し、別のサービスやログ基盤は増やさない。Core変更、インストール、外部送信、費用、Codex/Work未実施。

Dedup UNCONFIRMED：現行development 848パス非省略、関連Core/WORKFLOW、技術判断台帳、Freehand・hypothesis-harness・Experience Rot・Medhaの関連パス、Grok 89件の名称・URL、黒板114件の関連語を照合。11/29同テーマは既存受付なので今回の保存候補に統合し、新規発見と扱わない。全本文・未保存草稿は未網羅、保存前に競合・既存該当記録があれば統合。
Implementation: NOT_IMPLEMENTED
Recall: agent scaffolding expiry, harness ablation, minimal harness, clearspaceai, Renchu Song, HarnessRouter, Harness-Bench, verifier, portable skills, deterministic routines
