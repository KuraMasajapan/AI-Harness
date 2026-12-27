# SALT RUSH — AIによる高密度Blender制作事例

評価日：2026-12-27 JST  
Source: Human-submitted / https://grease.booth.pm/items/9526862  
評価基準：research-dedup 2026-12-19.1（2e1f6d664b91）  
一次：A+（ChatGPT、AIによる3D造形・素材・動きの工程学習に直結）  
二次：A（Blender作品制作の研究価値。実時間Web用途では重すぎる）  
Evidence: CONFIRMED（BOOTH出品情報・無料価格・配布ファイル・作者記載の利用条件）／SINGLE REPORT（AI制作工程・数値）／UNVERIFIED（実ファイル、実機・再現性）  
Dedup: UNCONFIRMED（development 85cd0c5、845パス、関連35文書・台帳、Harness Inbox 210件の名称等照合の範囲に同名・同URLなし。全本文・未保存草稿は未網羅）  
Decision: CANDIDATE（制作参考／個人の素材検証に限定。素材そのものの再配布・導入を承認するものではない）

## 内容
junk shopの無料配布作品。履帯で走る架空の家ROOK27・TERN61（室内・機関室・走行ループ付き）、荒野を走る10秒のシーン（4カメラ）。作者はClaude Opus 5.6がスクリプトを記述して造形・質感・アニメーション、人間が指示と確認を担ったと説明。スクリプト自体の同梱、制作時間、使用枠、工程の再現性は未確認。
- 作者説明：Vehicles ZIP 665MB、Scene ZIP 1.2GB。BOOTHのダウンロード欄は634MB／1.12GBと表示。単位・表示丸めの違いも考えられるが実バイト数は未取得。
- 作者要件：Blender 5.3／Cycles、テクスチャは.blend同梱（一部Poly Haven CC0）、ROOK27約788万ポリゴン・TERN61約584万ポリゴン。走行シーンはVRAM12GB、RAM32GB以上目安。ポリゴン数は三角形数とは限らない。
- 商用・改変可、クレジット任意。ただし元・改変データの再配布、販売、共有は禁止。付属README未確認。CC0素材を使用していても完成データ全体はCC0ではない。
- 作者が部品の軽いめり込みと現状有姿を明示。作品はBlenderレンダリング用であり、Three.jsでリアルタイムに動かせる保証なし。

## Harnessでの価値
既存のBlender Agent Skills（2026-11-18）、Poly Haven、SimReady資産の材質・軽量化実証と補完関係。AIによる制作の完成例として、部品分離、室内造形、材質、カメラ、走行ループの作り方を調べる価値がある。現在の箱庭・MUSANにそのまま読み込むのではなく、貴重な映像用作品として扱う。ユーザーのWindows環境のGPU/RAMでは要件未確認。CPUレンダリング可能性はあるが時間未測定。数百万ポリゴンと巨大な画像は、軽量Web/スマホ用途の弱点。
最小検証（別承認）：利用条件とREADMEを確認した上で隔離環境へ入手、埋込スクリプト自動実行OFF、素材・ポリゴン・アニメーションを読み取り、低解像度画像/小さな部品で確認。再配布禁止のためZIPや改変ファイルをGitHub/第三者に保存しない。軽量化実験を行う場合も個人ローカル限定。配布・実行・購入・登録・Work/Codex未実施。

Sources: https://grease.booth.pm/items/9526862 ; https://grease.booth.pm/items/9526862.json ; https://booth.pm/ja/items/9526862 ; https://docs.blender.org/manual/en/latest/getting_started/installing/