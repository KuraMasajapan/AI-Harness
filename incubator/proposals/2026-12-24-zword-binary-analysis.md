# Zword — 根拠を伴うローカルバイナリ解析

評価日：2026-12-24 JST
Source: Grok Observer recg4EvtBjF41Aymh（12/22 17:43 JST）
Stage 1: HIGH / CONFIRMED / EXPERIMENT（Grok）
Stage 2: A / CANDIDATE（権利のあるプログラムの解析用途）
Evidence: CONFIRMED（Apache-2.0、v0.2.4、CLI/MCP、開発元公開ベンチ）／UNVERIFIED（速度・精度の第三者再現）
Dedup: UNCONFIRMED（development 812パス、Markdown 205/217、台帳及びREA提案本文照合、12件取得失敗。完全一致なし）

Rustのローカル解析器。Windows/Linux/macOS対応、stdioまたはloopback MCP、関数検索・逆コンパイル、根拠となる機械語位置、complete/partial区別。v0.2.4（12/22 UTC）、ソースApache-2.0。現在のREADMEは5バイナリ34,063関数23秒と報告、Grokの18秒とは同一条件でない。12/21 Linux 32CPU等の開発者評価のためBOSSのWindows機の性能保証ではない。一部関数の再コンパイル・同等性比較も開発者根拠であり、全関数の意味的同等性は保証されない。DecBench比較も開発者ローカル結果で公式ランキング登録を意味しない。解析ツール自体は無償でも、AIの解釈は利用枠を消費。REA/Ghidraと部分重複するが、軽量MCP、根拠座標と不完全性の明示が価値。解析対象は権利と許可のある自作/OSSに限定、認証・保護回避や無断複製は対象外。隔離環境で自作の小さなコンパイル済みプログラムを使い、関数名、根拠、正確性、解析時間、メモリをGhidra等と比較。MCPはローカル限定・最小権限、入力ファイルの保存、副作用、依存・安全性を事前確認。未実行・未導入。

Sources: https://github.com/sai2fast/zword ; https://github.com/sai2fast/zword/releases/tag/v0.2.4 ; https://github.com/sai2fast/zword/security ; https://github.com/sai2fast/zword/blob/main/docs/agent-workflow.md