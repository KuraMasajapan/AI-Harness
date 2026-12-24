# NVIDIA nano-code2video — 3D・映像制作の省トークン設計

評価日：2026-12-24 JST
Source: Human-submitted
投稿：https://x.com/natsume_aurlia/status/2135704283589054896
引用元：https://x.com/Ldataengineer/status/2135405322789425411
公式：[https://github.com/NVlabs/nanolize](<https://github.com/NVlabs/nanolize?utm_source=chatgpt.com>)
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）
一次（ChatGPT）：A++（3D制作とトークン消費の両課題に直接関連）
二次：A++ / CANDIDATE（品質・消費量の比較試作候補）
Evidence: CONFIRMED（公開スキル、ライセンス、開発元集計と比較コードの存在）／SINGLE REPORT（投稿者の独自試験）／UNVERIFIED（節約効果・実機品質の独立追試）
Dedup: UNCONFIRMED。developmentの812パス、技術判断台帳、HyperFrames/Remotionの関連提案本文、GitHub既定ブランチ検索、Harness Inbox名称・URLを照合。完全一致なし。全本文・未保存草稿は未網羅。

## ファクトチェック
NVlabs本体のApache-2.0ライセンスとnano-skill/nano-code2video/SKILL.mdを確認。既存エージェント向け制作指針であり、独自動画生成モデルではない。Blender、Three.js/Canvas、ModernGL/GLSL、Python 2D、C++17＋FFmpegの参照資料と音声参照がある。スキル指示の要点は必要な参照資料だけ読み、シーン・カメラ等を宣言的なショット表に集約し、共通処理を再利用、必要なレンダー経路を1本に絞り、中間フレームを比較シートにまとめること。1〜4ファイルは短い固定仕様映像の目安で、複雑なゲーム・アプリ全体へ無条件に適用しない。

開発元は21プロジェクト・23対比較（46版）で平均コード量51.4%、セッショントークン68.7%、費用53.2%減と報告。比較ソースは公開されているが、公開版の全再レンダーは未検証、セッション記録等は除去と説明。別の公開比較repoは個別のライセンスを要確認。投稿者のOpus 5.6＋C++でのトークン62%、費用43%減は自己申告で未追試。特定モデルを上回る、常に同品質、常に待ち時間が短い、動画制作が完全無料という保証はない。プランの利用枠、描画CPU/GPU、依存関係、必要な音声の費用は別。一般リポジトリ縮小用のnanolize CLIと新規映像設計のスキルは区別する。

## BOSSの環境での用途と検証案
既存HyperFrames/Remotion/Blenderなどはレンダリング・アニメーション手段。nano-code2videoはその上で反復読み込みと手戻りを減らす設計・検証手順。宵の泊地などの短い紹介映像や、品質の根幹を実証する植生・照明・カメラ演出の比較に適合。最初は本番を変更せず、同じ短い無音の3Dシーン、固定カメラ・照明・画質・フレーム条件で通常手順と当該原則を用いた手順をA/B比較。完成品質を先に合格判定し、所要時間、使用可能な実測入力/出力/キャッシュトークン、コード量、修正回数を記録。計測不能な消費は未計測。当該スキルは新規制作の研究候補であり、機能や品質を削って小さくした結果は不合格。失敗版、テスト、ライセンス、README相当の再現手順、ログ類はHarnessの方針で維持し、短縮優先で削除しない。音声が必要な場合は許可済みの音源・音声生成手段のみ使用する。

## 安全性
外部スキル・参照コードは信頼しない。依存の固定、実行前静的確認、秘密なしの隔離環境、読み取り・生成先の制限。nanolizeの全自動書換CLIは依存導入と複数エージェント実行を含み、一般タスク計測も大量消費の可能性。主repoでいきなり自動実行しない。今回は読み取りのみ、インストール・課金・試作・実装なし。

Sources:
- https://github.com/NVlabs/nanolize/blob/main/nano-skill/nano-code2video/SKILL.md
- https://github.com/NVlabs/nanolize/blob/main/LICENSE
- [https://github.com/nanolize/code2video-nano](<https://github.com/nanolize/code2video-nano?utm_source=chatgpt.com>)
- [https://github.com/NVlabs/nanolize/blob/main/docs/task-effort.md](<https://github.com/NVlabs/nanolize/blob/main/docs/task-effort.md?utm_source=chatgpt.com>)
- [https://github.com/NVlabs/nanolize/blob/main/docs/product-mode.md](<https://github.com/NVlabs/nanolize/blob/main/docs/product-mode.md?utm_source=chatgpt.com>)

