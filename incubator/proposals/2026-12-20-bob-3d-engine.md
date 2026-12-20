# Bob — AIエージェント向け軽量3Dエンジン

評価日：2026-12-20
Source: Human-submitted
一次評価：A++（ChatGPT）
二次評価：A+（ChatGPT）
Evidence: CONFIRMED（実機部分検証済み）
Dedup: UNCONFIRMED
Decision: CANDIDATE

公式：https://github.com/Bndrwe/bob
License: MIT
Language: Rattle
検証版：v0.1.9

AIエージェント向けスクリプト式3Dモデリング、
形状検査、ライティング、パストレーシング、
アニメーション、GLB出力に対応。
SKILL.mdおよびMCPサーバーを提供。

配布バイナリ1,105,392バイト。
Linux x86-64静的リンク。
WindowsはWSL、macOSはDocker経由。

公式の旧版220倍は起動・造形・GLB保存の比較。
v0.1.7の公開データ再集計では31部品の幾何平均で
Blender比191.8倍、造形のみ25.7倍。

実機検証：
六角ボルトをBobとBlender 4.3.2で生成。
各5回の中央値はBob 1.407ms、
Blender起動込み1758.632ms、
Blender常駐時19.276ms。
単純な1部品の結果であり一般化不可。
GLB再読込成功、体積差0.000001%未満。
CPUパストレーシングによるPNG生成成功。

主用途：
ゲーム機体、武器、ローポリ素材の量産、
製造業の部品可視化、パラメトリック造形、
AIによる形状検査と修正ループ。

Blender、Scultaとの機能重複あり。
軽量性、起動速度、JSON形状検査に追加価値。
Blenderとの併用を推奨。

次回検証：
ハングファイヤの分割式機体を作成し、
砲塔回転、発射口、色変更、GLB取り込み、
部品の独立操作と形状維持を確認する。

検索語：Bob、Rattle、Sculta、Blender、
3D生成、GLB、ローポリ、ハングファイヤ、
AIエージェント、パラメトリックモデリング
