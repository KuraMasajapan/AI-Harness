# Experience Rot — MCPツールの仕様変更と過去の操作記憶

評価日：2026-12-04 JST
保存日：2026-12-19 JST
Source: Grok / Harness Inbox recnX2c9SMXkKtKac
Grok原評価：HIGH / CONFIRMED / EXPERIMENT
当時の評価記録：一次 A++、二次 A++
Evidence: CONFIRMED（論文の報告内容）
Dedup: UNCONFIRMED（全候補の照合未完了）
Decision: CANDIDATE

当時の評価履歴と受信記録から再構成した要約。原提案の逐語転載ではない。

## 出典
Experience Rot: Experienced Agents Fail Where Novices Succeed
https://arxiv.org/abs/2611.20922
論文公開：2026-11-16 / Grok受信：2026-12-04

## 評価理由
ツールの仕様が変更された後、現行の仕様が提示されていても過去に成功した呼び出しを優先し、処理が成功したと誤認する場合がある。AI-HarnessのMemory、MCP、処理結果の検証に関連する。論文の結果が当環境でも同程度に再現するかは未確認。

## 既存対策との比較
Context Freshness Check、正本の再確認、書き込み後の読み戻しが既にある。追加の検討対象は、記憶した呼び出しと現在の引数定義の差分を実行前に確認すること。毎回の仕様再取得は単純だが、待ち時間が増える。

## 最小検証案
外部データを変更しない模擬ツールで引数の仕様を変更し、過去の成功例の有無、現行仕様の再確認の有無で、正しい処理と誤った成功報告の頻度を比較する。

Implementation: NOT IMPLEMENTED
Installation: NONE
保存は実験の実行やCore・TRINITYの変更を承認しない。
