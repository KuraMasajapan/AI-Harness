# NVIDIA SkillEvaluator — Skillの静的検証・重複・実効性評価

評価日: 2027-01-01 JST
適用基準: research-dedup 2026-12-19.1（2e1f6d664b91）。development d99a411557c7f5589098c575fea8b42a0f877b51、非切断888パス、BBB/privateを除くMarkdown462/462本文をblob一致で取得、技術判断台帳85d53d6df810、Harness Inbox全223件（Grok212件）、過去チャットの名称検索を照合。未保存草稿・他ブランチ・非Markdown全文は未網羅。
Source: Grok Observer / recgcZMKrIQnhYred（1/1 17:42 JST作成）。
一次: HIGH / CONFIRMED / EXPERIMENT。品質、安全性、互換性、効果の事前評価に有用。埋め込み・モデル・Dockerが必要な工程あり。
二次: A+ / CANDIDATE。Evidence CONFIRMED（公式README、ライセンス、Tier 1仕様）、UNVERIFIED（本環境の検出精度・実効性・費用）。
Dedup: UNCONFIRMED（確認範囲に同一repoの保存なし）。既存のaddyosmani Agent Skills評価（incubator/proposals/2026-10-26-addyosmani-agent-skills-evaluation.md）とresearch-dedup、TRINITYは評価方針を提供するが、機械的に静的チェックを実行する部分に追加価値。

## 公式確認
- https://github.com/NVIDIA/SkillEvaluator （README 0c1620b91705、LICENSE b43024732d67、Apache-2.0）
- https://docs.nvidia.com/skills/skillevaluator/ および https://github.com/NVIDIA/SkillEvaluator/blob/main/docs/tier1-reference.mdx （96fbf4b32189）
- Python 3.12–3.14。Tier 1は品質・仕様・ハーネス互換性・脆弱性等を静的に確認。quality-checkとharness-checkはモデルキー不要、完全なスキャンには別ツールが必要。公式は500超の静的ルール・検出パターンと説明するが独立計数・実行なし。
- Tier 2は埋め込みとチャットによる重複検出、カタログを渡したときに横断比較。Tier 3はスキル有無の実タスク比較、モデルアクセスとサンドボックス（既定Docker）が必要。T1は失敗/必要証拠不足をゲートにする、T2は既定ゲート、T3は既定参考。quality-checkだけで安全・効果が認定されるわけではない。
- NVIDIA Buildの無料プロトタイプ枠は加入・条件・レート制限あり、永続無料・無制限ではない。CI実行枠やモデル課金、外部データ送信に注意。Experimental、SLAなし。

## 実用判断
人間とAIのレビューだけでは命名、記述の長さ、互換性や危険な権限の見落としが起こる。Skillの導入前ゲートに限定して既存評価を補強する点が最も有用。判断やCore変更を自動で委任しない。静的スコアは実行時安全性や真実の証明ではない。
最小検証: 承認後、固定版・秘密なしの隔離環境で正常/意図的に不適合なダミーSkillを5件ずつ用意。既存手動チェックと照合し、検出漏れ・誤検知・時間・外部通信ゼロを確認。最初はキー不要のquality-check/harness-checkだけ。動的試験・CI・導入・外部モデルは別承認。モデル・Docker・依存の固定を先に検討。
状態: 保存承認待ち。インストール、実機実行、Core・CI変更なし。
