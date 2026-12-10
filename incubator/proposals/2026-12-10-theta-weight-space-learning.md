---
title: Theta — Foundation Model of Neural Networks
date: 2026-12-10
published: 2026-12-08
source_type: Human-submitted
stage_1: A++
stage_2: A++
evidence: CONFIRMED
dedup_status: UNCONFIRMED
decision: CANDIDATE
implementation: NOT_IMPLEMENTED
installation: NONE
---

# Theta — Weight Space Learning基盤モデル

## 1. 原典

- 研究発表：https://weightspacelabs.ai/theta/
- GitHub：https://github.com/weightspacelabs/theta
- 200M：https://huggingface.co/weightspacelabs/theta-200M
- 1B：https://huggingface.co/weightspacelabs/theta-1B
- 3B：https://huggingface.co/weightspacelabs/theta-3B
- 特徴ベクトル：https://huggingface.co/datasets/weightspacelabs/theta-embeddings

開発元：Weight Space Labs、University of St.Gallenの研究者。

Human直接提供。Grok評価なし。

## 2. 一次評価：A++

ニューラルネットワークの重み自体を学習対象とする基盤モデル。AIモデルの分析、検索、再構成、最適化に関係する重要な研究である。

## 3. 一次資料検証

通常のWebページ取得に失敗したため、TinyFish経由で公式ブログ全文、GitHub README、200Mおよび3Bのモデルカードを取得した。

確認事項：

- Hugging Faceの320万以上のモデルから5万モデルを選別。
- 約170Bの重みトークンによる学習。
- Theta-200M、1B、3Bの公開。
- Transformerベースの条件付き変分オートエンコーダー。
- 256次元の重みトークンを128次元の潜在表現に圧縮。
- テンソル名と形状をLAPEとして利用。
- 潜在表現の平均によるモデル単位の128次元特徴ベクトル生成。
- 5万モデルの特徴ベクトル公開。
- モデルの再構成、潜在空間での最適化。

コードおよび200M・3BチェックポイントのMITライセンスを確認した。

## 4. 実験結果と限界

開発元報告：

- 学習対象5万モデルの最近傍が同じ分野に属する割合は94%。
- 6画像分類モデルの平均精度は元モデル77.7%、Theta-3Bによる再構成後55.0%、10回の最適化後65.3%。
- ImageNet ResNet-50は76.3%から再構成後60.4%、最適化後67.4%。
- CIFAR-10 CNNは特定条件下でAdamの7,934ステップに対し2,822ステップで同じ精度に到達した。
- 3種類の課題におけるTheta-3Bの通常の潜在最適化は、幾何平均で1.46倍のステップ効率。
- 小型GPT-2の再構成でも元のモデルとの差が残る。

ステップ削減を実行時間、電力、費用の削減と同一視しない。

学習データは概ね3B以下のモデルを対象としており、大型LLMへの一般化は未確認。

任意の高性能モデル生成、能力の自在な編集、安全性検査、従来学習の全面代替は実証済みと扱わない。

独立再現および第三者の安全性監査は未確認。

## 5. 重複確認・既存候補との比較

developmentのファイルツリー、技術判断台帳、AirtableのTheta、Weight Space Learning、weightspacelabs検索を実施した。

同一の保存済み評価は確認されなかった。

全ファイル本文および未保存評価の網羅的照合は未完了のためUNCONFIRMEDを維持する。

Unsloth等の既存ファインチューニング候補、量子化、LoRA、モデルカード検索、通常の埋め込み検索と比較する。

Thetaの差別化要素はモデルの重みを直接扱う潜在表現であり、既存の学習・検索手段を現時点で全面置換するものではない。

## 6. AI-Harnessへの関連性

関連レイヤ：Local AI、Evaluation、Model Registry、TRINITY、Memory。

優先研究用途：

1. 公開モデルの特徴に基づく類似検索。
2. モデル管理台帳への重み由来の特徴追加。
3. TRINITYの比較対象モデルの選定支援。
4. 小型専用モデルの最適化研究。

特徴ベクトルの距離が能力、来歴、信頼性、安全性を正確に示すとは限らない。

LLMに特徴ベクトルを提供するだけで正確な能力理解が可能になるという主張は未検証。

## 7. 費用・安全性

OSSライセンス料は不要。

実行環境、GPU、電力、推論、データ取得費用は別途発生し得る。

公式実行例はPyTorchとCUDAを使用する。独自アーキテクチャのLAPE生成等ではHugging Face認証を必要とする例がある。

RTX 3060 12GBでの実動作、Google Colab無料枠での実行可能性は未確認。

未信頼チェックポイント、外部依存コード、モデルライセンス、特徴データからの情報推定、再構成による意図しない挙動変化に注意する。

生成・再構成モデルは新規の未検証モデルとして扱い、既存の検証済みモデルを自動置換しない。

## 8. 最小検証

第1段階：

公開済みの5万モデルの特徴ベクトルを使用し、モデルカードの分類、モデル名、既知の派生関係と最近傍検索結果を比較する。

GPUを使う前に、既存のメタデータ検索に対する追加価値を確認する。

第2段階：

別途Human承認後、隔離環境でTheta-200Mと信頼できる小型モデルを利用する。

比較項目：

- 類似検索の精度。
- 元モデルと再構成モデルの性能差。
- 未知モデルへの一般化。
- 通常の最適化手法との比較。
- GPUメモリ、処理時間、電力。
- モデルおよび依存関係の安全性。

元チェックポイントを保存し、改変しない。

## 9. 二次評価：A++

Evidence: CONFIRMED — 技術の実在、公開モデル、開発元の実験報告。

UNVERIFIED — 独立再現、家庭用GPUでの実用性、実際の費用削減、大型LLMへの一般化。

Decision: CANDIDATE。

研究重要度は非常に高いが、即時導入優先度は低い。まず公開特徴データを利用したモデル検索の検証価値を評価する。

Recall triggers: Theta, Weight Space Learning, Weight Space Programming, neural network embeddings, LAPE, model fingerprinting, latent optimization, Local AI, TRINITY.

本記録の保存はインストール、技術採用、実装、Core変更、sealed境界変更を承認するものではない。
