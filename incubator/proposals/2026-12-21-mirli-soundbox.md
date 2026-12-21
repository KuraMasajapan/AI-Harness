# Mirli Soundbox — ゲームSEのローカル生成

評価日: 2026-12-21 JST
Source: Human-submitted（Grok評価なし）
一次: A+（ゲーム素材制作の時間短縮に直結）
二次: A+ / CANDIDATE（短いSEの試作候補。未導入）
Evidence: CONFIRMED（公開仕様・配布情報） / UNVERIFIED（手元のWindowsでの品質と速度、Codex連携の実動）
Dedup: UNCONFIRMED。リポジトリ検索、developmentの技術判断台帳と予定パス、参照可能な過去チャットで同一評価は見つからず。development全ファイル本文とAirtableは未照合。
評価基準: research-dedup 2026-12-19.1 / 2e1f6d664b91

元投稿（2026-12-20 JST、本文取得済み）: https://x.com/maxdkhye/status/2134639995927548055
公式: https://github.com/mirli-ai/soundbox
確認した配布版: https://github.com/mirli-ai/soundbox/releases/tag/v0.10.0
MCP: https://github.com/mirli-ai/soundbox/blob/main/docs/MCP.md
品質検査: https://github.com/mirli-ai/soundbox/blob/main/docs/LIBRARY.md
モデル条件: https://github.com/mirli-ai/soundbox/blob/main/MODEL-WEIGHTS.md / https://stability.ai/license

公式資料で、モデル取得後のローカル生成、SE・BGM・音声、WAV出力、MCP 49ツールを確認。生成時の従量クレジットは不要だが、容量・処理時間・電力は必要。Windows版は未署名。CPU版の速度は開発元の目安で、手元のPCでは未計測。ブラウザ版は一部の音声・Synth FXがCPU対応、音楽とStable AudioにはWebGPUが必要。
無音・クリッピング・過大音量の検査と再試行は、音の好み、ループの継ぎ目、ゲーム内の重複発音を保証しない。MCPはMirliが起動中の端末で使い、既定では認証がないためローカルに閉じる。DotのクラウドやiPhoneからの直接接続は確認していない。
本体はMIT。音声モデルは別条件で、Stable Audio 3は年商条件などを含むCommunity License。公開前に使用モデルの版・条件を確認し、音素材と一緒に記録する。無許可の声の複製は対象外。

ビンゴの通知音1個ならWeb AudioやCC0素材で十分。宵の泊地の鐘・きしみ・風のように作品専用の音を何種類もそろえる場合は、素材探しを減らせる見込み。最初はMCPなしで短いWAVを3本だけ試し、既存素材と採用までの時間、音の統一感、ゲーム内の聞こえ方を比較する。優位が出た場合のみローカルMCPを検討。
