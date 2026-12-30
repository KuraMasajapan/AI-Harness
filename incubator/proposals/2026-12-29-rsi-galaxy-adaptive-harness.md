# RSI-Galaxy — タスク別Harnessの進化・拡張・蒸留

評価日：2026-12-29 JST。Source: Grok Observer recsUckXs65ra11t0（12/29 17:42 JST）。基準 research-dedup 2026-12-19.1（2e1f6d664b91）。
一次：MEDIUM / SINGLE REPORT / EXPERIMENT・ABSORB（Grok原評価。Harness学習・効率化、研究段階の複雑性）。
二次：A+ / CANDIDATE（設計研究に限定、直接導入HOLD）。Evidence：CONFIRMED（arXiv v1の研究方法・記載結果）、SINGLE REPORT（著者ベンチ数値）、UNVERIFIED（独立追試・公開コード/重み・実運用費・継続的安全性）。

arXiv:2612.41368v1（2026/12/24 UTC投稿）。固定実行ループと5種の適応部品（指示・計画・ツール・記憶・コンテキスト圧縮）を分離、上限付き生成・分析・修正でタスクごとに改善する。1,000以上のMCP、10,000以上の検証タスクを集め、成功軌跡を教師あり学習で単一モデルへ蒸留する構想。著者報告：DeepSeek-V4.1-Flash-1017のReActでAutomationBench +6.33pt、MCPMark Verified +5.51pt、SkillsBench +4.79pt。Codexでも平均+4.48pt。訓練プールで52.4→79.5%は同じ収集タスクで最大5回進化した際のカバレッジ（静的pass@4は47.8%）で、未見タスクの成功率ではない。成功軌跡の中央値40→24ターン、155.9k→126.6k長は失敗試行・進化・学習全体の計算費削減を保証しない。Qwen3.6-27Bへの蒸留後、3ベンチ平均64.93対静的56.55という著者報告（+8.38pt、丸め差）。個々のスコアはMCPMark79.53/73.23、AutomationBench52.33/47.17、SkillsBench62.92/49.26。研究段階で当方環境の結果ではない。公開コード/チェックポイント・データの配布許諾、全コストは確認できず、論文だけで再現可能とはしない。

既存のFreehand（12/3）、ハーネス軽量化（12/28）、hypothesis-harness（12/26）、MemAP（12/27）、TRINITY/Medhaの検証と比較。差分は共通の固定ループを維持しながら非安全系部品を課題別に交換し、検証成功の軌跡を資産として再利用できるという設計。BOSSのMUSAN修正・黒板・AsuiroPlanetのデータ更新でも、タスクごとの成功条件から最小限の補助手順を選ぶ発想に価値。実際の重み学習や数千MCPを追加する必要はない。ハーネスは権限・承認・個人情報境界・保存検証を固定し、モデルに自己変更させない。AI生成スクリプト・記憶汚染・過学習・試行増による費用・保守工数がリスク。Plusの既存枠を転用できるとの保証はない。

最小検証案（未実施）：合成20〜30タスクを固定し、A＝既存ルール＋確定的スクリプト、B＝A＋失敗分類ごとに一つの補助部品を選択、C＝Bで一回だけ修正案を提案（反映は人の承認後）。別の未見タスクで成功率・修正回数・トークン・時間・誤操作・権限違反0を同条件測定。失敗分析と過去の成功軌跡を学習ではなくSkill/テスト資産とする。性能差がなければ既存を維持。外部API認証、学習、導入、実装、Core変更、Work/Codexなし。

Dedup UNCONFIRMED：development tree c6606a23（854非切断パス）、台帳2297ca9ac1de、関連7文書、Grok Inbox206件・黒板125件を照合。同論文の既存評価は確認範囲内なし、全本文・未保存草稿未網羅。

Sources: https://arxiv.org/abs/2612.41368 ; https://arxiv.org/html/2612.41368v1 ; https://huggingface.co/papers/2612.41368 ; https://academy.dair.ai/papers/rsi-galaxy-evolve-scale-and-internalize-harness-for-general-agents-2612.41368
