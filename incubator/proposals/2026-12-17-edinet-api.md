# EDINET API — 企業開示・大株主の調査

評価日：2026-12-17
Source: Human-submitted
一次評価：A++（投稿全体）
二次評価：A+（投稿全体）
個別評価：A++
Evidence: CONFIRMED（公式資料で主要機能を確認、API接続は未検証）
Dedup: UNCONFIRMED
Decision: CANDIDATE

元投稿：https://x.com/syakkin3/status/2133156808277819613
詳細投稿：https://x.com/syakkin3/status/2133159410637901876

公式：https://www.fsa.go.jp/search/20130917.html
開示システム：https://disclosure2.edinet-fsa.go.jp/

金融庁の開示書類を使い、有価証券報告書から事業リスクを抽出し、大量保有報告書で保有状況の変化を調べる候補。株価・決算数値に加え、企業や投資家が提出した根拠資料まで追跡できる。

API利用には登録とキーが必要。提出日ごとの書類一覧から対象を絞り、訂正報告書と原本を関連付ける。自社株買いでは取得決定の適時開示と実際の取得状況の報告で時点が異なる。

最小検証：1社の有価証券報告書を2期分取得し、事業リスクの変更点を抽出する。書類ID、提出日時、該当節を記録して原文と照合する。

Recall: EDINET, 金融庁, 有価証券報告書, 大量保有報告書, 企業調査
Implementation: NOT_IMPLEMENTED
Installation: NONE
