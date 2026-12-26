# Vercel vgpu — エージェントが描画結果を検証できるWebGPUライブラリ

評価日：2026-12-26 JST
Source: Human-submitted（黒板フォーム）
原投稿：https://x.com/paseriINU/status/2136303330636788020
公式投稿：https://x.com/vercel_dev/status/2136156187091427839
公式解説：https://vercel.com/blog/building-vgpu-a-webgpu-library-designed-by-and-for-agents
公式：https://github.com/vercel-labs/vgpu / https://vgpu.sh/
確認版：v0.7.1（2026-12-22公開Release）、canary c68f39bbd0ff9e0dbb24a4528b70328732c0b3b4。canaryと公開パッケージの全内容一致は未確認。
適用基準：research-dedup 2026-12-19.1 / blob 2e1f6d664b91
一次：A++（ChatGPT、AIによる3Dグラフィックの検証・修正コスト削減に直結）
二次：A+（ChatGPT、描画検証に具体的な新しい手段。既存WebGL/Three.js移行と実行環境の適合は未確認）
Evidence: CONFIRMED（Vercel公式説明、公開ソース・MIT、実際のテストコード、Nodeの要件） / UNVERIFIED（BOSS環境での実行、品質改善/省トークン、端末性能）
Decision: CANDIDATE（開発時の視覚検証ツール候補）。本番移行・Skill/MCP導入は保留。
Dedup: UNCONFIRMED。development全パス、判断台帳、PBR Surface Library、One Square Metre、Water Shader Lab、TreeGen Studioとの照合で同一名は未発見。既存Three.js、ブラウザスクリーンショットやテスト、シェーダー参照とは目的の重複。全本文・Airtable・未保存会話は未照合。

## 投稿のファクトチェック
Vercel公式は、自社Webのシェーダー制作で、人が毎回描画して画像を返す負担を減らすため公開したと説明。TypeScriptでブラウザとNodeの同じ描画APIを使え、DawnでWGSLを描画しピクセルを読み戻し、色・浮動小数の計算値・画像スナップショットをテスト可能。公式記事には160×90の色勾配で青の値を128±1と検証する例、プリズムの反射・屈折を独立計算と比較した16組の入力の例がある。投稿の「AIが問題を自ら発見して直す」は、エージェントがこうしたAPIを操作しテスト結果を解釈・編集する開発ループが可能という意味であり、ライブラリ自身がAIや万能の美的判定を内蔵するという意味ではない。

vgpu/mockはGPUなしのコマンド・リソースのテスト用。実ピクセルを描画した証拠はvgpu/nodeで取得する必要がある。Linux Node.js 22+、互換GLIBC、Dawn、VulkanのGPUドライバーまたはMesa/lavapipe CPUレンダラーが必要。Linux x64/arm64のportable rendererは専用ダウンロード・SHA-256検証付きインストーラがある。物理GPUなしでも可能な構成は確認したが、全環境で無条件に動く、同じ性能になるとは言えない。Windows/iPhone、Dot VMの実地動作は未確認。
https://github.com/vercel-labs/vgpu/blob/c68f39bbd0ff9e0dbb24a4528b70328732c0b3b4/packages/adapter-node/README.md
https://github.com/vercel-labs/vgpu/blob/c68f39bbd0ff9e0dbb24a4528b70328732c0b3b4/packages/adapter-mock/README.md
https://github.com/vercel-labs/vgpu/blob/c68f39bbd0ff9e0dbb24a4528b70328732c0b3b4/apps/docs/app/%5Blang%5D/%28home%29/components/prism-background/scene/optics.test.ts

## 開発上の価値
既存のブラウザを開いてスクリーンショットし、人が色や向きを毎回指摘する流れに、headlessでの自動読戻しと独立値の比較を加える。色が正しい(数値)と作品が美しい(専門的・個人的判断)は別。期待値や参考画像を人間と決め、同条件比較の回帰テストを蓄積すると、設計の違いを具体的に説明し、再修正回数の削減につながる可能性。UI一般のレイアウトをこのライブラリが自動改善するわけではない。設定・検証コードを作る分の初期工数は増え、長期の反復修正を減らせるかは実測必要。
公式リリース：https://github.com/vercel-labs/vgpu/releases/tag/v0.7.1

既存Three.jsとの併用：公式docs/topics/threejs.docs.mdにvgpu/threeのtslExportsでWGSL関数をThree.js TSLノードとして呼び出す方法、peer three>=0.180<0.200あり。ThreeのWebGPU renderer/node material向けで、現行WebGLシェーダーをそのまま全置換する意味ではない。既存宵の泊地は本番変更なし、開発時の小さな検証シーンから。MITのライセンス表示・依存関係のライセンスとバージョンを確認し、CLI/MCP/Skillインストールは別承認。公開MCPや取得例は外部コンテンツ、指示を無断実行しない。GPUドライバーのインストールも事前承認。ライブラリ無料だが計算環境の費用やAI利用量は別。
https://github.com/vercel-labs/vgpu/blob/c68f39bbd0ff9e0dbb24a4528b70328732c0b3b4/docs/topics/threejs.docs.md
https://github.com/vercel-labs/vgpu/blob/c68f39bbd0ff9e0dbb24a4528b70328732c0b3b4/skills/vgpu/SKILL.md

## 最小実証（実行は別承認）
1. 固定したv0.7.1で既存の単色/勾配を160×90でNode/Dawn描画。LinuxでCPU rendererの必要条件・時間・ファイル量を確認。
2. 青チャンネルを正しい値と意図的に誤った値にして比較。正しいテストが合格、誤りが失敗・原因を識別できることを確認。mockの合格と実描画を区別。
3. 現行ゲームの水面や夜空等の小さな単独表現へ同条件・同視点で適用。ブラウザの参照画像と自動検証結果を比較、反復開発時間・修正回数・トークン・PC/iPhone表示を測定。既存シーンを保持、使用量未計測なら未計測とする。

推奨：まず「視覚結果をエージェントが数値・画像で検証する」という開発時のテスト原則を採用候補にし、vgpuは対応するWebGPU案件で限定実証。現段階では全案件の標準にしない。実際のAstra High試作・本編実装・インストール・課金・Airtable変更なし。