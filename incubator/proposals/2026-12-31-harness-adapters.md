# Harness Adapters — 小型ローカルモデルのエージェント用途別LoRA

評価日：2026-12-31 JST
Source: Grok Observer recPIYK20Pa12KI9Y（11/18 17:43 JST、旧残件）
一次評価：HIGH / CONFIRMED / EXPERIMENT（Grok原評価、ツール呼出削減、ローカル推論、学習中ツール監査。タスク依存・報酬ハック課題）
二次評価：A+ / CANDIDATE（公開済み小型アダプタを検証する価値、学習・導入はHOLD）
Evidence: CONFIRMED（公式研究資料、公開アダプタ、モデルカード・許諾）／SINGLE REPORT（作者評価）／UNVERIFIED（RTX3050、GGUF品質、AI-Harness固有タスク）
基準 research-dedup 2026-12-19.1（2e1f6d664b91）。development 07b2cc79357b の非切断883パス、BBB・privateを除いたMarkdown 460/460本文、技術判断台帳 8ff7c5665dde、Inbox全220件（Grok209件）を名称・URL・別名で照合。完全一致なし。未保存草稿、他ブランチ、非Markdown本文等は未網羅のため Dedup UNCONFIRMED（確認範囲内の新規候補）。
既存「2026-10-11-practical-oss-tool-candidates」のharness adapters表記はECCの拡張機構に関するもの。本研究とは別。

## 仕組みと定量 evidence
Hugging Face上のharness-hub研究（11/6公開）：pi/OpenCode/Hermesを改変せず使用し、解答の検証器でRL報酬を計算、ベースモデルを固定して用途別LoRAを学習。safeagentsは学習時にツールコールを検査・報酬の不正獲得を抑止する。独立した実行サンドボックスや運用安全性とは別。
LFM3-1.7B-hermesの公式モデルカードではデータ分析150件でベース62.0%→78.0%（+16.0pt、95%区間±7.0pt）、共に成功した89件のツール呼出38%減。実リポジトリ由来の別40件では25.0%→17.5%（-7.5pt、±10.8pt）で転移優位なし。公開GGUF LoRAもあるが量子化後の再評価は未実施。元評価は2基のH200、64k以上のコンテキストがHermesのモデルカード要件、8GB VRAMでの実動作・速度は未確認。訓練の再現は高価であり、買い足しやクラウドGPU利用を前提にしない。

LFM3-1.7BとアダプタはLFM Open License v1.0（商用利用は年商1000万USDの閾値条件、再配布は通知等が必要）。一般MITモデルと同一ではない。使用時に元モデル、アダプタ、推論環境の個別許諾を確認。公式例にリモートコード許可設定があるため、そのまま実行せずハッシュ/取得元・コード・モデルファイルを確認する。学習済み重みをクラウドのChatGPT/Codexに追加する機能ではない。

## 実際の用途
新ASUS RTX3050 8GBの低負荷処理、定型データの分類・集計やテスト状況整理の候補。既存Ollama/llama.cppやHermesを維持し、モデルのみ交換できることが主な差分。小型モデルを高価な汎用モデルの代替にできるという保証はない。最初は同一ベースのGGUFとGGUF＋アダプタ、同じサンプル入力・ツール制約・コンテキストで測定。架空CSV分析10件、既存形式への分類10件、許可外アクセス拒否、VRAM/RAM、速度、呼出・成功率・やり直しを比較。独立テストで質が落ちず実際に時間・費用が下がった場合のみ定型タスクへ。3D造形・主要設計・検証の代替は別評価。接続・モデル取得・学習・クラウド利用は別途承認。

Sources: https://huggingface.co/blog/harness-hub/harness-adapters ; https://huggingface.co/harness-hub/LFM3-1.7B-hermes ; https://huggingface.co/harness-hub/LFM3-1.7B-hermes-GGUF ; https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE ; https://huggingface.co/blog/harness-adapters-at-scale ; https://huggingface.co/blog/harness-adapters-for-all

Implementation: NOT APPROVED / Installation: NONE.
