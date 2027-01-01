# ffmpeg-skill — ローカルメディア編集と実測検証

評価日: 2027-01-01 JST
適用基準: research-dedup 2026-12-19.1（2e1f6d664b91）。development d99a411557c7f5589098c575fea8b42a0f877b51、非切断888パス、BBB/privateを除くMarkdown462/462本文をblob一致で取得、技術判断台帳85d53d6df810、Harness Inbox全223件（Grok212件）、過去チャットの名称検索を照合。未保存草稿・他ブランチ・非Markdown全文は未網羅。
Source: Grok Observer / recDAWiPgP4P8k8HR（1/1 17:42 JST作成）。
一次: MEDIUM / CONFIRMED / EXPERIMENT。ローカルFFmpegの型付きツール化、無クラウド・低コスト、依存と未成熟性を指摘。
二次: A / CANDIDATE。Evidence CONFIRMED（公式README、MIT許諾本文、プライバシー・安全性説明）、SINGLE REPORT（作者比較）、UNVERIFIED（実機品質、費用差・安全性）。
Dedup: UNCONFIRMED（同repo保存なし、過去チャットの一般的ffmpeg-skill言及と既存FFmpeg/動画候補は別）。既存の直接FFmpeg・ffprobe、HyperFrames（incubator/proposals/2026-10-12-hyperframes-html-video.md）、Remotionと用途が重なる。動画生成エンジンではなく手持ち素材の加工・測定を一括化する部分が追加価値。

## 公式確認
- https://github.com/kajisho5/ffmpeg-skill 、https://github.com/kajisho5/ffmpeg-skill/blob/main/LICENSE （9cb582c9d6c9、MITの著作権表記を確認。GitHub repo APIはNOASSERTION。別途FFmpeg配布物・依存・素材の権利条件を守る）。
- https://github.com/kajisho5/ffmpeg-skill/blob/main/PRIVACY.md （9ed8a2fea30b）、https://github.com/kajisho5/ffmpeg-skill/blob/main/SECURITY.md （471e6e2837d3）。
- 基本編集はFFmpeg/ffprobe 6.1以降、PythonやGPU不要。現在のREADMEではMCP公開ツール4種（edit, make_short, look, tool）、個別機能41種の表を掲載。Grokの約42型付きツールを全て別MCPツールとして公開するとは限らない。カット、縦長、字幕、音量正規化等と出力の再計測。音声認識は追加モデル約250MBなど別要件。インストール・依存取得ではネット接続あり。
- 作者の同一24課題×3回比較では直接FFmpeg 70/72、20,129 tokens、5.0版72/72、6,157 tokens（12/23）。作者自身の既知課題であり独立再現・現在版の同条件再計測なし。常に約70%削減とは言えない。FFmpeg自体のエンコード速度が必ず向上するわけではない。

## 実用判断
MUSANやNIJIIROのデモ動画を縦長版・短縮版に変換し、秒数、解像度、実容量等を自動計測してから提出する用途が具体的。単純カットは既存FFmpegで十分。複数工程を1回にまとめる場合に優位を試す。
注意: FFMPEG_SKILL_ROOTSは補助制限でありネイティブデコーダを隔離しない。未信頼素材は隔離、原本読み取り専用、ネット遮断、別出力先。認証情報を渡さない。レビューHTMLは使用しない箇所も含む元動画や字幕を内包し得る、キャッシュにも字幕・顔位置等が残る。共有は確認済みの完成動画だけ。
最小検証: 承認後に固定版で権利確認済みの自作動画1本を、直接FFmpeg方式と比較。10秒切り出し、9:16、音量・サイズ上限、入力ハッシュ、画質と字幕誤り、実時間・ツール呼出・トークンを測定。モデル取得・インストールは別承認。
状態: 保存承認待ち。実行なし。
