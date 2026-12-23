# GROWgle — Second Pass Calibration

Date: 2026-10-07
State: IN_PROGRESS / DEPTH_CALIBRATION
Pilot: Okayama / Kibi-Chuo

## 1. Purpose

Second Pass開始時に、First Pass / Cross-Category Re-scanの既存ログと照合しながら、

- 重複探索を増やしていないか
- 探索深度が浅すぎないか
- 1 SOURCEを掘りすぎて全体カバレッジを落としていないか

を校正する。

参照:
- `projects/GROWgle/RESEARCH_RULES.md`
- `projects/GROWgle/CHECKPOINT_OKAYAMA_V1_2026-10-04.md`
- `projects/GROWgle/CROSS_CATEGORY/OKAYAMA_SOUTH_RESCAN_V0_1.md`
- `projects/GROWgle/ENTRE/OKAYAMA_SOUTH_RESEARCH_V0_1.md`

## 2. Initial assessment of existing Okayama South research

Overall judgment: **NOT SHALLOW, BUT UNEVEN**

既存調査は以下には強い:
- 自治体の公開イベント
- 博物館 / 科学館 / 自然施設等の常設SOURCE
- ENTRE / WORKS / STEAM / NATURE等の代表的な地域資産
- 一般公開 / 学校限定の区別
- 地域固有資産からの代表例抽出

一方で薄い層:
- 自治体の事務事業概要に載る通年プログラム
- 放課後教育 / 地域学校協働
- 公民館・図書館の小規模継続プログラム
- 学校外から学校へ入る地域人材 / 大学 / 高校 / NPOのネットワーク
- 「単発イベント」ではなく毎週・通年で体験を生む制度型SOURCE

Second Passでは、既知の大型施設やイベント名を再検索するより、この薄い層を優先する。

## 3. Second Pass depth rule — calibration v0.1

### Before search
自治体 / 小ブロックごとに既存ログから以下を先に抽出:
- KNOWN_SOURCE
- KNOWN_ACTIVITY
- BACKLOG
- UNDEREXPLORED_ROUTE

### Search depth

#### Layer 1 — Differential current check
既知SOURCEのうち、
- 現在募集中
- 次回開催
- 継続性未確定
のみ確認する。

既知情報の再構築だけでは1件と数えない。

#### Layer 2 — Hidden-source search
First Passで薄かった:
- 教育委員会
- 事務事業概要
- 公民館
- 図書館
- 放課後事業
- 地域学校協働
- 青少年事業
- 大学 / 高校側の地域連携
を確認する。

#### Layer 3 — Reverse relationship search
新しい制度 / PROGRAMを見つけたら、
主催者だけでなく
- 参加企業
- 大学
- 高校
- NPO
- 地域団体
側から1段だけ逆引きする。

新しいSOURCE / NETWORKが出なければそこで停止する。

### Stop rule
- 異なる探索経路を追加しても既知SOURCE中心になったら SATURATED_FOR_SECOND_PASS
- 同じSOURCEに細部確認だけで3回以上戻らない
- 小規模イベントが多数あるSOURCEは、全件収集せず
  1. SOURCEの継続性
  2. 代表ACTIVITY
  3. 現在参加可能なACTIVITY
  を優先する

## 4. Calibration field — Kibi-Chuo

### Existing known from Cross-Category v1
- 国立吉備青少年自然の家
- 星空の学校 / 吉備中央町観光協会
- 吉備中央町図書館「きのこの教室」
- 吉備高原都市さんさん祭り
- 自然科学 / 農業体験
- スポーツ支援
など。

Major asset layerは既に十分に取れている。

## 5. New / undercaptured SOURCE layer

### A. 吉備中央町アフタースクール事業 — HIGH-VALUE SOURCE

2026年度も通年実施。
各小学校で週1回、1時間程度。

目的:
幅広い地域住民・企業・団体等の参画により豊かな体験活動を実施し、
子どもが得意分野に気づき、社会の未来を切り開く「生きる力」を育てる。

町公式では、
スポーツ / デジタルアート / ドローン / 大学生との交流等を例示。

放課後NPOアフタースクールの2026年報告では、
町内3小学校で低学年・高学年に分け、
- スポーツ
- モノづくり
- 文化芸術
- 国際教育
- 地域交流
の5領域を設計。
令和7年度は町内児童の約8割が登録、各回30〜70名程度が参加。

Classification:
- SCHOOL / LOCAL_CHILDREN
- CONSTANT / WEEKLY
- CROSS_CATEGORY_SOURCE
- STEAM / SPORTS / CREATIVE / GLOBAL / COMMUNITY / CAREER_CONNECTION
- hands_on: HIGH

Evidence:
- https://www.town.kibichuo.lg.jp/soshiki/27/16912.html
- https://npoafterschool.org/archives/blog/2026/04/49822/

Assessment:
First Passで未捕捉だったが、イベント単発より重要。
Second Passで拾うべき深さの代表例。

### B. ちびっ子チャレンジ教室 — CURRENT 2026 / PROGRAM SOURCE

令和8年度町事務事業概要:
- 通年
- 町内体験施設を活用
- 子どもの体験・交流
- 郷土愛醸成
- 小学生向け
- 5月から年6回程度

Classification:
- ELEMENTARY
- RECURRING / PROGRAM
- PARTICIPATION_SCOPE要個別募集確認
- COMMUNITY / NATURE / CREATIVE / LIFE_SKILLS等へ展開可能

Evidence:
- https://www.town.kibichuo.lg.jp/uploaded/life/19937_53114_misc.pdf

Assessment:
既存ログの「個別イベント」より上位にある年間プログラム。
これもSecond Passの適正深度。

### C. ヤングボランティア事業 — CURRENT 2026 / GROWTH ROUTE

令和8年度町事務事業概要:
- 中学生
- 5月から年10回程度
- ボランティア事業

Classification:
- STUDENT / LOCAL
- RECURRING
- COMMUNITY / CIVIC / VOLUNTEERING
- GROWTH_ROUTE候補

小学年代の体験から、中学生の社会参加へ接続する可能性がある。

Evidence:
- https://www.town.kibichuo.lg.jp/uploaded/life/19937_53114_misc.pdf

### D. 地域学校協働活動 — SYSTEM SOURCE

2026-04-14町公式:
地域学校協働活動推進員を中心に、
地域と学校が協働。
読み聞かせ、ゲストティーチャー、授業補助等を実施。

令和8年度は地域ボランティア参加人数を
50人 → 100人へ増やす目標。

Classification:
- SCHOOL_ONLY / SUPPORTING_NETWORK
- CONSTANT
- COMMUNITY / WORKS / CULTURE / SKILL_TRANSFER

Evidence:
- https://www.town.kibichuo.lg.jp/soshiki/27/19997.html

GROWgle note:
個別EVENTではなく、将来の体験ACTIVITYを生み出すNETWORK SOURCEとして保持。

## 6. New ACTIVITY but not new SOURCE

### 吉備中央町図書館 — 体験！ブッククラブ
2026-10-10
ハロウィンのおはなし会 + リース作り。
小学生以下、10名、要申込。

Evidence:
- https://www.pal.pref.okayama.jp/pal/search/searchdtl.aspx?ht=1&knd=1&pageNum=1&pageSiz=10&stdycd=14182
- https://www.town.kibichuo.lg.jp/site/kibichuolibrary/

Judgment:
図書館SOURCE自体は既知。
このACTIVITYはCURRENT inventoryには有用だが、
図書館の工作・読み聞かせを全件深掘りするのはOVERDEEP。
代表例 + 現在参加可能情報だけ保持する。

### 図書館フェスティバル
2026年も図書館フェスティバルと絵本作家ワークショップを確認。

Evidence:
- https://www.town.kibichuo.lg.jp/site/kibichuolibrary/list40-98.html

Judgment:
図書館が単なる貸出施設ではなく、継続的な体験SOURCEであることの補強材料。

## 7. Existing SOURCE current-status refresh

### 国立吉備青少年自然の家

既知SOURCEのためSOURCE新規ではない。

2026-10-07時点で確認できるCURRENT:
- 「～君たちはどう生き延びるか～防災キャンプ」
  - 2026-10-24〜25
  - 1泊2日
  - 25名程度
  - 募集中
- 「出発！きびトラベル」
  - 2026-11-07〜08
  - 1泊2日
  - 18名程度
  - 募集中

Evidence:
- https://kibi.niye.go.jp/event/detail.php?id=358
- https://kibi.niye.go.jp/event/detail.php?id=359

Judgment:
Known SOURCEは「次に参加できる機会」だけ更新する。
過去イベント全件再構築はしない。

## 8. Reverse-link findings

### 放課後NPOアフタースクール
吉備中央町アフタースクールの制度設計・運営支援。
町内の学校だけでなく、地域企業・団体・外部講師をつなぐ中間SOURCE。

### 吉備国際大学
2026年、加賀東小学校アフタースクールの国際理解教育プログラムへ学生が参加。

Evidence:
https://kiui.jp/news/

### 吉備高原学園
2026-07-01に「Project 繋 吉備中央町アフタースクール」の活動記録あり。

Evidence:
https://kibikogengakuen.ed.jp/kibilog/

Assessment:
地域教育ネットワークは
町教育委員会 → アフタースクール → 大学 / 高校 / NPO / 地域人材
という構造を持つ。
これは個別イベント検索だけでは見えない。

## 9. Depth judgment after calibration

### Too shallow
以下で止める調査:
- 「吉備中央町 子ども イベント」
- 自然の家 / 星空 / 祭りを見つけて終了
- 図書館イベントを1件見つけて図書館SOURCEの構造を見ない

これでは通年制度を落とす。

### Appropriate depth
- 自治体事務事業 / 教育委員会まで見る
- 通年PROGRAMをSOURCEとして抽出
- 参加者側 / 協力者側を1段だけ逆引き
- 現在募集中ACTIVITYを代表的に確認
- 成長ルート候補を保持

### Too deep
- 図書館の小規模工作を全年度・全件収集
- 自然の家の既知イベントを過去まで全件再整理
- 同じアフタースクールの参加団体を無限に芋づる式探索
- SOURCE価値が増えない細部確認を続ける

## 10. Calibration conclusion

Second Passでは、
**EVENT件数追加より「見落としていた制度型SOURCE / NETWORK」を発見する方が価値が高い。**

Kibi-Chuoでは既存First Passの代表資産は十分だったが、
教育委員会・事務事業・放課後領域を掘ることで、
新しい高価値SOURCEが複数見つかった。

Therefore:
Second Pass depth = APPROPRIATE when it reaches
「自治体の表面イベント → 隠れた通年制度 → 連携主体を1段逆引き」
まで。

Next calibration block:
- 早島町
- 里庄町

両地域で同じ手法を適用し、
新規SOURCE増加率が低ければ岡山南部はSATURATED_FOR_SECOND_PASSへ移行する。


## 11. Calibration field — Hayashima

### Duplicate control result

既存ログをCross-CategoryだけでなくENTRE側まで横断照合したところ、
2026年の「チャレンジ図書館員」はENTREログですでにCROSS_CATEGORYとして回収済みだった。

Therefore:
- Webで再発見しても NEW_SOURCE / NEW_ACTIVITY として二重計上しない
- Second Pass開始前の重複確認は、地域ログ1ファイルだけでなく関連カテゴリログを横断する

This is an important calibration result.

### Current detail update — 2026はやしま生涯学習まつり

既存Cross-Categoryログでは生涯学習まつり自体はWATCH済みだったが、
2026-11-01「いきいき広場」の具体内容が更新された。

Current details:
- 中央公民館ほか
- 初開催を含む複数の体験コーナー
- 中学生・一般ボランティア募集
- ロスフラワーワークショップ
- こけ玉づくり
- 子ども屋台
- 模擬店等

Evidence:
- https://www.town.hayashima.lg.jp/soshiki/syogai_gakusyu/bosyu/event/6016.html
- https://www.town.hayashima.lg.jp/soshiki/syogai_gakusyu/bosyu/event/6005.html

Judgment:
SOURCE自体は既知。
NEW_SOURCEではなく CURRENT_DETAIL_UPDATE。
個別コーナーを別イベントとして大量分割しない。

### Hayashima saturation judgment

追加探索でも主に
- 既知の図書館
- 既知の生涯学習課
- 既知の生涯学習まつり
- スポーツ / 文化イベント
へ戻る割合が高かった。

高価値の新制度型SOURCEは今回の差分探索では確認できず。

State:
**NEAR_SATURATED_FOR_SECOND_PASS**

ただし新規の通年制度・学校外ネットワークが別経路から出た場合のみ再開する。

## 12. Calibration field — Satosho

### A. さとしょう未来塾 — HIGH-VALUE SYSTEM SOURCE

里庄町の子ども・子育て支援計画および振興計画で、
教育委員会の継続施策として確認。

構成:
- 里ちゃんチャレンジ・ワールド
- 里ちゃん寺子屋

里ちゃんチャレンジ・ワールド:
- 小・中学生等
- 冒険キャンプ
- 暁天座禅
- 昔遊び
- 科学体験等
- 土日 / 長期休暇中
- 継続実施方針

里ちゃん寺子屋:
- 自学自習
- 土日 / 長期休暇
- 地域・学生ボランティアが支援
- 継続型の子どもの居場所 / 学習支援

町の振興計画では、
地域の人や地元企業の協力を得て子どもの活動機会を拡大する方針を明記。

Classification:
- SYSTEM_SOURCE
- RECURRING / MULTI_ACTIVITY
- ELEMENTARY / JUNIOR_HIGH
- COMMUNITY / STEAM / NATURE / CULTURE / LIFE_SKILLS
- LOCAL_NETWORK
- hands_on: HIGH

Evidence:
- https://www.town.satosho.okayama.jp/uploaded/attachment/9565.pdf
- https://www.town.satosho.okayama.jp/uploaded/attachment/9732.pdf
- https://www.town.satosho.okayama.jp/uploaded/attachment/9658.pdf

Assessment:
First Passでは仁科会館・ロボットコンテスト等の代表資産は取れていたが、
その上位にある「町全体の継続体験プログラムSOURCE」を十分に構造化できていなかった。

Second Passで拾うべき典型例。

### B. わくわく科学ランド＆木のおもちゃ広場＠里庄2026 — CURRENT OPENING

2026-10-07時点:
- 参加申込: 2026-10-05開始
- 締切: 2026-10-30 17:15
- ボランティアスタッフも同期間募集中

過去実績では、
児童・幼児と保護者が科学の不思議、工作、木のおもちゃ等を体験し、
小・中・高校生がボランティア側として関わった実績もある。

Classification:
- CURRENT / APPLICATION_OPEN
- CHILD / FAMILY
- STEAM / MAKING
- VOLUNTEER_GROWTH_ROUTE
- Activity under 里ちゃんチャレンジ・ワールド

Evidence:
- https://apply.e-tumo.jp/town-satosho-okayama-u/offer/offerList_initDisplayTop
- https://www.town.satosho.okayama.jp/site/kumiai/

Judgment:
個別EVENTとして有力だが、
より重要なのは上位SOURCE「さとしょう未来塾 / 里ちゃんチャレンジ・ワールド」と紐付けること。

### C. Satosho Halloween Party 2026 — CURRENT STATUS UPDATE

2026参加募集:
- 参加申込: 2026-08-19〜09-18
- ボランティア申込: 2026-08-19〜10-01
- 2026-10-07時点では双方終了

Classification:
- RECURRING候補
- CURRENT_2026 / CLOSED
- ACTIVITY
- SOURCE = 里庄町教育委員会

Evidence:
- https://apply.e-tumo.jp/town-satosho-okayama-u/offer/offerList_initDisplayTop
- https://www.town.satosho.okayama.jp/site/kumiai/

### D. Depth judgment — Satosho

Satoshoは **NOT SATURATED**。

Reason:
First Passで主要施設SOURCEは取れていたが、
教育委員会の制度型SOURCEを掘ることで、
複数ACTIVITYを束ねる継続プログラムが新規に見えた。

今後Satoshoを掘る場合は、
各小イベントを無限に拾うのではなく、
「さとしょう未来塾」の年間構成と連携主体を1段確認した時点で停止する。

## 13. Calibration result after 3 test areas

### Kibi-Chuo
Result: **DEPTH WAS INSUFFICIENT IN SYSTEM LAYER**
- 新規高価値SOURCEあり
- 通年制度 / 放課後 / 地域学校協働を追加

### Hayashima
Result: **NEAR_SATURATED**
- 再発見の多くが既知SOURCE
- 2026イベント詳細の更新は有用
- 新制度SOURCE増加率は低い

### Satosho
Result: **DEPTH WAS INSUFFICIENT IN SYSTEM LAYER**
- さとしょう未来塾 / 里ちゃんチャレンジ・ワールドを構造化
- CURRENT科学体験募集へ接続

## 14. Revised Second Pass operating rule

各自治体で必ず以下の順にする。

1. GitHub既存ログ横断照合
   - ENTRE
   - CROSS_CATEGORY
   - 地域Checkpoint
   - 個別branch
2. KNOWN_SOURCE / KNOWN_ACTIVITY / BACKLOGを抽出
3. 隠れた制度層を1回走査
   - 教育委員会
   - 子ども・子育て計画
   - 生涯学習計画
   - 事務事業
   - 放課後 / 青少年 / 地域学校協働
4. 新しいSYSTEM SOURCEが出た場合だけ1段逆引き
5. CURRENT OPEN活動を代表的に更新
6. 新規SOURCE増加が止まれば SATURATED_FOR_SECOND_PASS

Do not:
- 既知イベントを別検索語で再度1件計上する
- 小規模イベントを全件カタログ化する
- 同じSOURCEの過去年度を無期限に掘る

Goal:
**First Passの地域資産地図に、Second Passで「機会を生み続ける制度・ネットワーク層」を足す。**


## 15. Differential sweep — Tamano / Ibara / Yakage / Asakuchi

### A. 玉野市 — REGION-WIDE SYSTEM SOURCE FOUND

#### 玉野市地域子ども楽級 — HIGH-VALUE SYSTEM SOURCE

2026 current official page confirms:
- 対象: 市内小学生
- 土日: 半日程度（月1〜2回）
- 平日: 放課後〜17時
- 場所: 各地区公民館、学校、地域施設
- 内容: 体験活動・交流活動
- 地域住民、青少年育成団体、コミュニティ、PTA、ボランティア団体等が協働
- 市内全14小学校区で展開した実績あり

市の「たまのっ子育成支援事業」の中核として、
地域学校協働本部・家庭教育支援・放課後活動等と接続。

Classification:
- SYSTEM_SOURCE
- ELEMENTARY
- RECURRING / LOCAL_AREA_NETWORK
- COMMUNITY / CULTURE / SPORTS / CREATIVE / NATURE / STEAM候補
- LOCAL_PARTICIPATION
- hands_on: HIGH

Evidence:
- https://www.city.tamano.lg.jp/soshiki/35/14619.html
- https://www.city.tamano.lg.jp/soshiki/35/39421.html

Assessment:
First Passではキッズビジネスタウン・自然環境体験公園等の代表資産は取れていたが、
市域全体で継続的な体験活動を発生させる仕組みは未構造化だった。
Second Passで拾う価値が高い。

#### 玉野市地域子ども楽級「おさらい会」

2026 current:
- 希望する小学3年生
- 放課後
- 算数学習支援
- 地域ボランティアが支援
- 学習だけでなく地域交流の場

Evidence:
- https://www.city.tamano.lg.jp/soshiki/35/17903.html

Judgment:
地域子ども楽級の別枝。
独立SOURCEではなく PROGRAM_COMPONENT。

#### たまのスチューデントガイドプログラム — CURRENT GROWTH ROUTE

2026-11-08:
- 中高生
- 宇野港周辺・直島
- 英語練習
- 外国人観光客へのプレゼン / コミュニケーション
- 国際理解 + 地域創生 + 主体性育成

Classification:
- STUDENT
- CURRENT_2026
- GLOBAL / COMMUNICATION / COMMUNITY / LOCAL_IDENTITY
- OPEN/LOCAL_STUDENT program

Evidence:
- https://www.city.tamano.lg.jp/soshiki/35/58166.html

Judgment:
地域子ども楽級とは別の中高生向け成長ルート。
玉野は「小学生地域体験 → 中高生地域発信」という年齢接続が見える。

### B. 井原市 — YOUTH ACTION SYSTEM FOUND

#### ふるさと井原“夢＆志”アクション助成 — HIGH-VALUE CURRENT SOURCE

2026 current:
- 市内在住・在学・在勤の中学生、高校生、大学生等の若者（原則20代まで）
- 若者自身が発案し、主体的に企画・実践する活動を支援
- 1組あたり最大10万円
- 2026年度は10組程度想定
- 7月〜1月の各月募集
- 最終申請締切: 2027-01-22
- R6: 4申請4助成
- R7: 12申請10助成

Classification:
- OPEN_APPLICATION / LOCAL_YOUTH
- CURRENT_2026
- ENTRE / COMMUNITY / CIVIC / PROJECT_BASED_LEARNING
- YOUTH_ACTION
- hands_on: VERY_HIGH

Evidence:
- https://www.city.ibara.okayama.jp/soshiki/35/21104.html

Assessment:
これはイベントではなく、
若者が自分で活動を「作る」ための基盤。
GROWgleの成長ルートとして非常に価値が高い。

#### ふるさと井原の未来を創るひとづくり事業 — SYSTEM NETWORK

2026市長方針で拡充を確認:
- “夢＆志”アクション助成
- Team夢源
- ユースセンターいばら
- 若者のチャレンジ支援
- 地域・企業との連携
を多角的に展開。

Evidence:
- https://www.city.ibara.okayama.jp/site/mayor/19607.html
- https://www.edu.city.ibara.okayama.jp/soshiki/22/

Classification:
- SYSTEM_SOURCE
- YOUTH_NETWORK
- ENTRE / COMMUNITY / CAREER / LOCAL_IDENTITY
- GROWTH_ROUTE_CORE

#### 地域学校協働 / ひとづくりネットワーク

学校単位では、
地域土曜学習「マナボー」、地域文化伝承、読み聞かせ、学習支援等を実施する実績を確認。

Evidence:
- https://www.edu.city.ibara.okayama.jp/site/ebarasho/tiiki.html

Judgment:
SYSTEMとしては有力だがSCHOOL_ONLY色が強いため、
公開GROWgle表示より SOURCE NETWORKとして保持する。

### C. 矢掛町 — EXISTING EVENTS ABOVE A LARGER CHILD-YOUTH SYSTEM

#### 水曜日学習会 / 夏休み・土曜日学習会

町子育て支援サイトで継続制度として確認。

水曜日学習会:
- 小3〜6（塾に通っていない児童） + 中学生
- 毎週水曜
- やかげ文化センター
- 無料
- 教員OBが支援

夏休み / 土曜日学習会:
- 町内小学生
- 各地区公民館
- 年5回程度
- 地域での学習機会

Evidence:
- https://www.town.yakage.okayama.jp/kosodate/manabi/

Classification:
- LOCAL_CHILDREN
- RECURRING
- LEARNING_SUPPORT / COMMUNITY
- SYSTEM_PROGRAM

Judgment:
学習支援中心なのでGROWgleの体験価値としては中程度。
ただし地区公民館ネットワークへの入口として重要。

#### 地区公民館 — HIDDEN DISTRIBUTED SOURCE

2026の各地区公民館には、
夏休み学習会に加えて、
- 3B体操
- 習字
- 健康教室
- 竹あかりづくり
- 絵画教室
- こども食堂
等の実活動が確認できる。

Evidence:
- https://sites.google.com/yakage-kyouiku.info/kouminkan/yakage_kouminkan
- https://sites.google.com/yakage-kyouiku.info/kouminkan/kawamo
- https://kouminkan.yakage-kyouiku.info/nakagawa

Judgment:
イベントを全件回収するのはOVERDEEP。
「地区公民館ネットワーク」をSOURCEとして保持し、
代表ACTIVITYのみ残す。

#### こどもみらい学校 — RECURRING FAMILY EXPERIENCE SOURCE

2026年度も町の地域少子化対策事業として計画掲載を確認。
過去実績では、
竹を使った工作・遊び等を通じた親子交流を複数回実施。

2025年度にも開催継続が確認されており、
制度として継続性が高い。

Evidence:
- https://www.town.yakage.okayama.jp/life/info/plan.html
- https://www.pref.okayama.jp/page/1033716.html

Classification:
- FAMILY / CHILD
- RECURRING
- NATURE / CREATIVE / COMMUNITY
- LOCAL_PARENT_CHILD
- WATCH_CURRENT_DETAILS

Judgment:
既存の伝統文化体験 / 防災アウトドアとは別のSOURCE線として価値あり。
ただし2026の具体的な開催回・募集条件は別途CURRENT確認が必要。

### D. 浅口市 — CHILD ACTIVITY TO REGIONAL CLUB TRANSITION

#### 子ども体験活動教室 — EXISTING ACTIVITY, SYSTEM VALUE UPGRADED

既存ログではACTIVITYとして回収済み。

2026 official details:
- 週末を利用した継続体験
- 地域ボランティアが指導
- コーラス、和太鼓、茶道等
- 幼児〜中学生まで複数年齢

Evidence:
- https://www.city.asakuchi.lg.jp/page/10836.html

Second Pass judgment:
単発教室ではなく、
「地域ボランティアが年間で複数の子ども体験を担うSYSTEM」として格上げ。

#### 浅口市地域クラブ — NEW SYSTEM SOURCE / CURRENT 2026

2026秋から、
休日の中学校部活動を地域クラブへ展開。

目的:
- 子どもがスポーツ・文化芸術活動に継続して親しめる機会を確保
- 地域とともに健全育成
- 地域指導者が活動

2026年5月には参加生徒募集を開始。

Classification:
- JUNIOR_HIGH
- CURRENT_2026
- RECURRING / SYSTEM_SOURCE
- SPORTS / CULTURE / CREATIVE
- COMMUNITY_INSTRUCTOR_NETWORK
- GROWTH_ROUTE

Evidence:
- https://www.city.asakuchi.lg.jp/page/16736.html
- https://www.city.asakuchi.lg.jp/page/20503.html
- https://www.city.asakuchi.lg.jp/page/18975.html

Assessment:
「小学生〜中学生の子ども体験活動教室」
→「中学生の地域クラブ」
という年齢接続が見える。

## 16. Depth judgment — 4 areas

### 玉野
State: **NOT SATURATED**
Reason:
地域子ども楽級という市域SYSTEM SOURCEを新規発見。
中高生のスチューデントガイドまで成長接続あり。

### 井原
State: **NOT SATURATED**
Reason:
“夢＆志”アクション助成は高価値。
若者が参加するイベントを探す段階から、
若者が自分でプロジェクトを作る段階へ接続している。

### 矢掛
State: **PARTIALLY SATURATED**
Reason:
主要な地域資産・高校連携は既にかなり取得済み。
新規は公民館・学習会・こどもみらい学校等の制度層。
これ以上各公民館イベントを全件掘る必要はない。

### 浅口
State: **NOT SATURATED IN GROWTH-ROUTE LAYER**
Reason:
既知の天文・体験教室に加え、
2026から地域クラブという中学生向け継続SYSTEMが立ち上がっている。

## 17. Emerging conclusion

Second Passで特に価値が高いのは、
「イベントをさらに増やすこと」ではなく、
以下の3タイプを見つけること。

1. **SYSTEM SOURCE**
   - 玉野市地域子ども楽級
   - さとしょう未来塾
   - 吉備中央町アフタースクール

2. **YOUTH ACTION SOURCE**
   - 井原 “夢＆志”アクション助成
   - 若者が自分で企画・実践できる仕組み

3. **GROWTH ROUTE**
   - 小学生体験 → 中高生地域活動
   - 子ども体験活動教室 → 地域クラブ
   - 地域体験 → 若者主体プロジェクト

この層が見つかった自治体はSecond Passの追加価値が高い。

Next:
- 岡山南部の残り自治体を同じSYSTEM / YOUTH_ACTION / GROWTH_ROUTE軸で差分走査
- 新規SOURCE増加率が落ちた地域からSATURATED_FOR_SECOND_PASSへ移す


## 18. Differential sweep — Okayama / Kurashiki / Soja / Kasaoka / Akaiwa / Setouchi / Bizen

### A. 岡山市 — CITY-WIDE CHILD EXPERIENCE INFRASTRUCTURE

#### 岡山市放課後子ども教室推進事業 — HIGH-VALUE SYSTEM SOURCE

2026年度開設申請が現行で、事業継続を確認。

Structure:
- 小学校区単位
- 地域住民主体の実行委員会
- 年間最低25日
- 放課後 / 学校休業日
- 体験学習 / 交流 / 奉仕活動
- 算数、昔遊び、囲碁将棋、料理、天体観測、スポーツ、読み聞かせ、川遊び、里山、和太鼓等

Evidence:
- https://www.city.okayama.jp/kurashi/0000012923.html

Classification:
- SYSTEM_SOURCE
- RECURRING / SCHOOL_DISTRICT
- CHILD
- STEAM / NATURE / SPORTS / CULTURE / LIFE_SKILLS / COMMUNITY
- LOCAL_NETWORK

Assessment:
First Passでサイピア等の大型SOURCEは十分取得済みだったが、
市域の小学校区を基盤にした継続体験網は別レイヤーとして保持すべき。

#### 地域と学校協働活動推進事業 — SYSTEM NETWORK

2026-04-01時点:
- 28団体
- 中学校11校
- 小学校42校
- 義務教育学校1校
- 幼稚園・認定こども園20園
をカバー。

地域の高齢者、保護者、PTA、NPO、民間企業、団体等が参画。

Evidence:
- https://www.city.okayama.jp/kurashi/0000003118.html
- https://www.city.okayama.jp/kurashi/0000049325.html

Judgment:
個別ACTIVITYを全件回収するのではなく、
学校区ネットワークをSOURCE MASTERとして保持する。

State: **PARTIALLY SATURATED**
大型施設 + 地域制度の両方が見えたため、
今後は明確な新SYSTEM / YOUTH ACTIONのみ差分追加。

### B. 倉敷市 — CITY-WIDE AFTERSCHOOL NETWORK

#### 放課後子ども教室推進事業 — TOP-TIER SYSTEM SOURCE

市内60小学校区すべてで実施。
うち44小学校区は地域連携による学校支援事業と統合。

Activities:
- 読み聞かせ
- 算数
- サッカー / ニュースポーツ
- 地域祭り
- 昔遊び
- 料理
- 将棋
- 花
等。

全小学生が参加可能（未就学児・中学生も可）。
案内は学校経由。

Evidence:
- https://www.city.kurashiki.okayama.jp/kosodate/youth/1011760/1013007/1007585.html

Classification:
- SYSTEM_SOURCE
- CITY_WIDE / SCHOOL_DISTRICT
- SCHOOL_DISTRIBUTED
- RECURRING
- CROSS_CATEGORY

#### 地域学校協働活動推進事業

2026-08-17更新。
地域住民の特技・経験を学校教育へ接続。
学習支援、昔遊び、親子料理、囲碁将棋、工作、読み聞かせ、農業体験等。

Evidence:
- https://www.city.kurashiki.okayama.jp/kosodate/youth/1011760/1013007/1007584.html

Assessment:
企業枝で倉敷の企業SOURCEを深掘りしている一方、
地域本線では「学校区×地域住民」の巨大SYSTEM SOURCEとして管理する。
企業×学校接続の重複は後で統合。

State: **PARTIALLY SATURATED / NETWORK-RICH**
個別教室の全件収集はOVERDEEP。
企業枝との接続が見えた時のみ追加価値が高い。

### C. 総社市 — YOUTH ACTION SYSTEM CONFIRMED

#### 市民提案型事業 ジュニア部門 — CURRENT / RECURRING YOUTH ACTION

既存ログでSOURCE自体は確認済み。
Second Passでは2026実績と2027募集を確認。

2026採択:
- Soja Youth Summit
- 「多世代交流グラウンドゴルフDay」
- 総社高校と総社南高校の交流
- 高校生視点で地域活性化
- 多世代交流

2027年度募集:
- 12〜17歳相当
- 3人以上
- 上限10万円
- 補助率10/10
- 2026-09-25〜11-25募集

Evidence:
- https://www.city.soja.okayama.jp/soshiki/14/19970.html
- https://www.city.soja.okayama.jp/soshiki/14/23395.html

Assessment:
単なる制度存在ではなく、
実際に高校生チームが地域事業を実行する成長ルートとして機能していることを確認。

#### 学校自主防災コンソーシアムSoja — MULTI-AGE EDUCATION NETWORK

2026採択事業として、
市内の
- 中学校
- 義務教育学校
- 高校
- 大学
が連携し、防災・減災活動を推進。

Evidence:
- https://www.city.soja.okayama.jp/soshiki/14/19970.html

Classification:
- SCHOOL_NETWORK
- LIFE_SKILLS / COMMUNITY
- JUNIOR_HIGH → HIGH_SCHOOL → UNIVERSITY
- GROWTH_ROUTE

State: **HIGH MATURITY / SECOND PASS VALUE CONFIRMED**
今後はジュニア部門の新規案件と成長ルートだけWATCH。

### D. 笠岡市 — YOUTH AS PROVIDER / COMMUNITY PARTICIPANT

#### 中高生によるスマホお助け教室 — CURRENT RECURRING YOUTH ACTION

2026年7月から:
- 毎月第1・第3水曜日
- 16:00〜18:00
- 中央公民館
- 地域の中高生が高齢者へマンツーマンでスマホ支援
- 無料 / 予約不要

Evidence:
- https://www.city.kasaoka.okayama.jp/soshiki/40/72583.html

Classification:
- YOUTH_ACTION
- RECURRING
- DIGITAL / COMMUNITY / INTERGENERATIONAL
- STUDENT_AS_PROVIDER

Assessment:
「子どもが体験を受ける側」ではなく、
中高生が地域へ価値提供する成長段階。
GROWgleの成長ルート設計で重要。

#### 青少年海外交流事業

2026:
韓国固城郡の中学生16名を受入。
相互派遣・ホームステイ・文化交流を継続。

Evidence:
- https://www.city.kasaoka.okayama.jp/soshiki/9/77142.html

Classification:
- GLOBAL / COMMUNICATION
- JUNIOR_HIGH
- RECURRING_CIVIC_EXCHANGE

#### 市民活動未来づくり事業 — SUPPORTING SOURCE

市民活動団体への補助制度。
2025採択では
- 離島の子どもサッカー
- 不登校児童生徒向けプラモデル教室
- 中学生中心の地域交流 / 防災キャンプ
等の子ども向け事業を支援。

2026制度も継続。

Evidence:
- https://www.city.kasaoka.okayama.jp/soshiki/9/63095.html
- https://www.city.kasaoka.okayama.jp/soshiki/9/72171.html

Judgment:
制度自体は子ども専用ではないためSUPPORTING SOURCE。
採択案件から子ども機会を逆引きする。

State: **NOT FULLY SATURATED**
特に公民館・市民活動採択案件から新しい若者主体SOURCEが出る可能性あり。

### E. 赤磐市 — YOUTH REGIONAL REVITALIZATION PROGRAM

#### 中高生の地域活性化事業 — HIGH-VALUE YOUTH ACTION SOURCE

2026年7月にも
「中高生の地域活性化事業ボランティア募集
～赤磐市を若者の力で元気にしよう～」
を市が告知。

過年度の教育振興重点目標では、
- 地域課題を調査
- 市民と交流
- 行政と「市の課題」「まちづくり」WS
- 公民館まつり / 市イベント参加
- SDGs
- 防災学習
等を通じ、
中高生が地域で考え行動する設計が明記されている。

2026年度教育振興重点目標も継続。

Evidence:
- https://www.city.akaiwa.lg.jp/annai/sougouseisaku/hishokikaku/shisei/kouhou/houdou/13446.html
- https://www.city.akaiwa.lg.jp/material/files/group/25/jyutenmokuhyoR8.pdf

Classification:
- YOUTH_ACTION
- JUNIOR_HIGH / HIGH_SCHOOL
- COMMUNITY / CIVIC / SDGs / LIFE_SKILLS
- RECURRING

Assessment:
First Passの「あかいわジオシティ」「中学生商品開発」だけではなく、
若者を地域活性化の担い手にするSYSTEMが存在。

State: **NOT SATURATED IN YOUTH-ACTION LAYER**

### F. 瀬戸内市 — ALL-SCHOOL COMMUNITY NETWORK + REGIONAL CLUB

#### 地域学校協働活動 — CITY-WIDE SYSTEM SOURCE

瀬戸内市では2011年から一部学校で開始。
現在は全小中学校に地域学校協働本部を設置。

Activities:
- 郷土学習
- 地域課題解決
- 地域行事への参画
- 学校を核とした地域づくり

Evidence:
- https://www.city.setouchi.lg.jp/soshiki/38/2138.html

Classification:
- SYSTEM_SOURCE
- ALL_ELEMENTARY_JUNIOR_HIGH
- COMMUNITY / LOCAL_IDENTITY / CIVIC
- SCHOOL_NETWORK

#### 地域クラブ / 部活動地域展開

2026現在、社会教育課が
- 認定地域クラブ
- 参加費助成
- 地域展開基本方針
- 専用サブサイト
を運用。

Evidence:
- https://www.city.setouchi.lg.jp/soshiki/38/
- https://www.city.setouchi.lg.jp/soshiki/38/index-2.html

Classification:
- JUNIOR_HIGH
- RECURRING / SYSTEM_SOURCE
- SPORTS / CULTURE
- COMMUNITY_INSTRUCTOR_NETWORK
- GROWTH_ROUTE

#### SAMURAIアントレクラブ — EXISTING TOP YOUTH SOURCE

既存ログでSランク。
小5・6 → ENTRE入口。
地域学校協働 / 地域クラブと組み合わせると、
小学生から中学生への接続構造が見える。

State: **NETWORK-RICH / SECOND PASS VALUE HIGH**
個別学校活動を全件回収せず、全校ネットワークと代表活動を保持。

### G. 備前市 — NPO-LED YOUTH INFRASTRUCTURE

#### NPO法人 f.saloon — TOP-TIER SYSTEM SOURCE

既存ログではSランクSOURCEとして取得済み。
Second PassでSOURCE内部構造を確認。

Current activity domains:
- 体験学習
- ユースセンター
- 放課後児童クラブ
- キャリア教育
- まちづくり

Evidence:
- https://fsaloon.com/
- https://fsaloon.com/events/

#### ユースセンター網

- 放課後スペースINBase
- 校内ユースセンター
  - 備前中学校
  - 日生中学校
  - 片上高校
- 朝活サポート

10代が安心して集まり、
自分たちでプロジェクトを企画できる。

Evidence:
- https://fsaloon.com/youthcenter/

#### INBase実行委員 — YOUTH ACTION

中高生が自分たちの「やりたい」と地域ニーズの接点を探し、
地域を巻き込みながらプロジェクトを実行。
音楽祭、イルミネーション、謎解き等の実績。

Evidence:
- https://fsaloon.com/recruit/

#### キャリア教育

- 備前市だっぴ
- 中高生と地域の大人の対話
- 中高のインターン / 職業体験を地域・企業とコーディネート

Evidence:
- https://fsaloon.com/carrieredu/

Assessment:
備前では行政単独SOURCEより、
NPOが
「居場所 → 体験 → 地域活動 → キャリア → 企業」
を束ねる中間支援インフラとして機能。

State: **HIGH MATURITY / SOURCE MASTER CONFIRMED**
今後はf.saloon内部の全イベントを追わず、
CURRENT OPEN機会と新規パートナーのみ差分更新。

## 19. Okayama South — Second Pass status

Second Pass calibration / differential sweep completed for:
- 岡山市
- 倉敷市
- 総社市
- 玉野市
- 早島町
- 井原市
- 矢掛町
- 浅口市
- 里庄町
- 笠岡市
- 赤磐市
- 瀬戸内市
- 備前市
- 吉備中央町

All 14 southern municipalities now have at least one Second Pass depth judgment.

### Saturation / maturity view

#### Near saturated / high maturity
- 岡山市: PARTIALLY_SATURATED
- 倉敷市: PARTIALLY_SATURATED / NETWORK_RICH
- 総社市: HIGH_MATURITY
- 早島町: NEAR_SATURATED
- 矢掛町: PARTIALLY_SATURATED
- 備前市: HIGH_MATURITY

#### Still valuable to deepen selectively
- 玉野市: NOT_SATURATED
- 井原市: NOT_SATURATED
- 浅口市: NOT_SATURATED_IN_GROWTH_ROUTE
- 里庄町: NOT_SATURATED
- 笠岡市: NOT_FULLY_SATURATED
- 赤磐市: NOT_SATURATED_IN_YOUTH_ACTION
- 瀬戸内市: NETWORK_RICH / selective deepening
- 吉備中央町: system layer newly expanded / selective deepening

## 20. Second Pass depth rule — now validated

Across 14 municipalities, the rule is stable:

1. First Pass finds visible regional assets and representative activities.
2. Second Pass must check hidden SYSTEM sources:
   - afterschool
   - community-school collaboration
   - youth centers
   - civic grants
   - public halls
   - regional clubs
   - educational administration plans
3. If a strong SYSTEM SOURCE appears, reverse-link only one level.
4. Capture representative CURRENT opportunities.
5. Stop once searches mostly return known sources.

The most valuable new findings were often not new events, but:
- systems
- networks
- youth action infrastructure
- cross-age growth routes

This validates the calibrated depth as neither too shallow nor excessively deep.

## 21. Next

岡山南部は全面的な無差別深掘りを停止。

Next priority:
1. 岡山県北部を同じSecond Pass方式で校正
2. 南部は NOT_SATURATED 判定地域だけ、明確な新SOURCEがある時に差分更新
3. Current参加可能情報は別レイヤーで更新
4. 企業枝との重複は統合時にSOURCE relationshipとして保持


## 22. Okayama North — Second Pass block 1

Target:
- 津山市
- 勝央町
- 奈義町
- 美咲町
- 鏡野町

### A. 勝央町 — SYSTEM LAYER CONFIRMED

#### 放課後子ども教室

第3期子ども・子育て支援事業計画で2026年度も継続。
- 小学生
- 各小学校区に1クラブ、計2クラブ
- 週1回
- 地域住民の参画
- 体験 / 交流 / 学習活動

Evidence:
- https://www.town.shoo.lg.jp/uploaded/attachment/2456.pdf

#### わくわくスクール

2026住民サービス事業一覧でCURRENT確認。
- 勝央北小1〜6年
- 毎週水曜日
- 植月コミュニティセンター
- 多様な体験メニュー
- 異年齢集団
- 毎年4月募集、5月開始予定

Evidence:
- https://www.town.shoo.lg.jp/uploaded/attachment/3177.pdf

#### 地域学校協働本部

2026も学校応援ボランティア / コーディネーターを募集。
学校・家庭・地域が一体となって地域全体で子どもを育てる仕組みを運用。

Evidence:
- https://www.town.shoo.lg.jp/site/kyoiku/4774.html

Assessment:
こども起業塾だけでなく、
放課後 / 学校協働という恒常的SYSTEM SOURCEが存在。

State: **NETWORK_RICH / SELECTIVE_DEEPENING**

### B. 美咲町 — TOWN-WIDE CHILD SUPPORT SYSTEM

#### みさきスタイルこども応援事業 — TOP-TIER SYSTEM SOURCE

2026-03-02更新。
町内全地域で、
- 地域学校協働活動
- 放課後子ども教室
- 土曜日教育支援
- 家庭教育支援
を組み合わせて実施。

地域学校協働本部は町内すべての学校区に設置。

Evidence:
- https://www.town.okayama-misaki.lg.jp/kakuka/shogaigakushu/gyomu/6/2/262.html
- https://www.town.okayama-misaki.lg.jp/kakuka/shogaigakushu/3647.html

Classification:
- SYSTEM_SOURCE
- TOWN_WIDE
- SCHOOL_DISTRICT
- COMMUNITY / LEARNING / EXPERIENCE
- RECURRING

#### 子ども第三の居場所 みさキッズあさひ

2026子育て支援プランに現行掲載。
- 無料
- 遊び / 学習
- 高校生年代も相談利用可能
- 日常型居場所

Evidence:
- https://www.town.okayama-misaki.lg.jp/kakuka/kodomoegao/gyomu/3691.html

Assessment:
Wacca. Projectの若者政策参加と、
日常の地域教育 / 居場所が両方存在。
美咲町はSYSTEM密度が高い。

State: **HIGH_MATURITY / NETWORK_RICH**

### C. 奈義町 — POLICY FOUNDATION STRONG, ACTIVITY LAYER STILL OPEN

#### 奈義町こども基本条例 — SYSTEM POLICY SOURCE

2026-04-01施行。

条例は、
- こどもの意見表明
- まちづくりへの反映
- 地域活動への参画
- 自然 / 文化 / スポーツ等の体験
- 挑戦できる環境
- 多様な居場所
を町・学校・地域・事業者の協働で整えることを明記。

Evidence:
- https://www.town.nagi.okayama.jp/reiki_int/reiki_honbun/m267RG00000995.html

Classification:
- POLICY_SYSTEM_SOURCE
- CHILD_RIGHTS / CIVIC_PARTICIPATION / EXPERIENCE
- GROWTH_ROUTE_POTENTIAL

Assessment:
制度基盤は非常に強いが、
2026の具体的な「子ども社会参加プログラム」の公開導線はまだ薄い。
アート・スポーツは既知。

State: **NOT_SATURATED / POLICY_TO_ACTIVITY_GAP**

Next only:
条例を実装する具体的なこども意見反映 / 社会参加プログラムが見つかった時に昇格。

### D. 鏡野町 — POLICY / COMMUNITY SYSTEM CONFIRMED

#### 令和8年度教育基本目標

2026年度重点:
- おかやまこども応援事業
- 家庭共育支援チーム
- 地域学校協働活動
- 公民館講座
- 青年団等社会教育団体
- 中学校部活動の地域移行
を明記。

Evidence:
- https://www.town.kagamino.lg.jp/uploaded/attachment/16162.pdf

#### 第3次総合計画

2026年度開始。
基本構想は小学生・中学生・高校生の意見を反映して策定。

Evidence:
- https://www.town.kagamino.lg.jp/soshiki/2/11635.html

#### 高校生のための企業ガイダンス

2026-11-04 / 11-18。
県北高校1・2年生を対象に地域企業理解を促進。

Evidence:
- https://www.town.kagamino.lg.jp/soshiki/22/11993.html

Assessment:
政策参画 + 学校地域協働 + キャリアがつながる。
一方で公開型YOUTH ACTIONはまだ弱い。

State: **PARTIALLY_SATURATED / YOUTH_ACTION_GAP**

### E. 津山市 — SECOND PASS STILL OPEN

First Passで:
- 津山高専公開講座
- e-PROJECT
- 津山商業地域研究
- Homing
を取得済み。

今回のSYSTEM層検索では、
他4地域ほど明確な新しい市域SYSTEM SOURCEを確定できていない。

Judgment:
- 強い高専 / 高校 / 起業コミュニティの存在は既確認
- ただし市域の放課後 / 地域学校協働 / 若者参画SOURCEを追加確認する余地あり

State: **NOT_SATURATED / NEXT_BLOCK_REQUIRED**

## 23. North block 1 conclusion

### High maturity
- 美咲町
- 勝央町

### Selective / partial saturation
- 鏡野町

### Still valuable to deepen
- 奈義町: 条例→具体活動の接続
- 津山市: 市域SYSTEM層

Next:
- 津山市のSYSTEM層補完
- 真庭 / 新庄 / 美作 / 西粟倉
- 高梁 / 新見


## 24. Okayama North — Second Pass block 2 / closeout

Target:
- 津山市
- 真庭市
- 新庄村
- 美作市
- 西粟倉村
- 高梁市
- 新見市

### A. 津山市 — STRONG ECOSYSTEM, CURRENT SYSTEM VERIFICATION GAP

First Passで既確認:
- 津山高専公開講座
- e-PROJECT
- 津山商業高校 地域研究
- Homing
- 地域産業 / STEAM / ENTRE接続

津山市の教育行政には、
- 地域学校協働
- コミュニティ・スクール
- 放課後子ども教室
- つやま子ども未来塾
というSYSTEM系統の実績がある。

ただし今回、2026年度のSYSTEM全体を一括確認できる一次情報を十分に確保できなかった。

Historical official basis:
- https://www.city.tsuyama.lg.jp/common/photo/free/files/5563/202206301718350638637.pdf

Judgment:
SYSTEMの存在自体は強いが、
2026 CURRENTを確定せずに「全市で現行」とは断定しない。

State: **HIGH_POTENTIAL / CURRENT_SYSTEM_VERIFY**
Next only:
2026教育行政重点施策または現行の放課後・地域学校協働ページが見つかった時に更新。

### B. 真庭市 — DISTRIBUTED SCHOOL-COMMUNITY NETWORK + YOUTH ACTION

#### 高校生チャレンジ支援 — EXISTING CURRENT TOP SOURCE
2026-04-20更新。
探究の深掘り、社会実装、商品開発、動画制作、情報発信等を支援。
1チーム最大10万円。

Evidence:
- https://www.city.maniwa.lg.jp/soshiki/40/115867.html

#### 地域学校協働 — CURRENT LOCAL NETWORK

2026年の学校単位で、
地域学校協働活動が実際の体験へ接続していることを確認。

Example:
- 木山小「木山わくわくランド」
  - 2026-07-04
  - 校内各教室・体育館・運動場で複数体験講座
- 樫邑小
  - 地域学校協働本部
  - 紙すき等の地域体験
  - 地域と連携した郷育 / キャリア教育

Evidence:
- https://www.city.maniwa.lg.jp/pressrelease/pressrelease118208.html
- https://www.city.maniwa.lg.jp/site/kashimura-es/

Assessment:
真庭は市全体を一括したイベントSOURCEというより、
学校・地域単位の分散NETWORKと、
市の高校生チャレンジ支援を組み合わせた構造。

State: **NETWORK_RICH / SELECTIVE_DEEPENING**

Do not:
全学校の行事を無限に回収する。
代表的な地域学校協働 + 市制度をSOURCEとして保持。

### C. 新庄村 — VILLAGE-WIDE EDUCATION POLICY, PUBLIC ROUTE STILL THIN

#### ふるさと新庄学 — SYSTEM EDUCATION SOURCE

2025–2029振興計画 / 教育振興基本計画で、
全校で「ふるさと新庄学」に取り組む方針を確認。

学習対象:
- 地域
- 歴史
- 人物
- 文化
- 産業

目的:
- 主体的に社会と関わる
- 他者と課題解決
- 地域への誇り
- 学習成果の情報発信

加えて、
地域・家庭・学校が目標を共有し、
地域と一体となって子どもを育む学校への転換を明記。

Evidence:
- https://www.vill.shinjo.okayama.jp/assets/files/dai2kisinnkoukeikaku-sougousennryaku.pdf

#### 新庄村こども計画

自然環境を活かした体験活動と、
世代を越えた地域活動の機会を増やす方向を確認。

Evidence:
- https://www.vill.shinjo.okayama.jp/assets/files/20250214-070146.pdf

Assessment:
地域全体を教材化するSYSTEM思想は強い。
一方で、一般家庭が直接申し込めるCURRENT体験SOURCEはまだ薄い。

State: **NOT_SATURATED / POLICY_TO_PUBLIC_ACTIVITY_GAP**

### D. 美作市 — HIGH-MATURITY MULTI-LAYER SYSTEM

#### 地域学校協働活動 — CURRENT SYSTEM SOURCE

学校ごとに推進員を配置し、
地域ボランティアが
- 見守り
- 読み聞かせ
- 授業支援
- 体験活動
- 民話
- 部活動支援
等に参加。

Evidence:
- https://www.city.mimasaka.lg.jp/soshiki/kyouiku/shakaikyoiku/okayamakodomo/6188.html

#### 放課後子ども教室 — CURRENT

7教室。
読み聞かせ、工作、歌舞伎、囲碁、将棋等。

Evidence:
- https://www.city.mimasaka.lg.jp/soshiki/kyouiku/shakaikyoiku/okayamakodomo/houkagokodomokyousitu.html

#### 美作市地域クラブ — GROWTH ROUTE

「地域の子どもたちは、学校を含めた地域で育てる」を理念に、
中学校部活動を地域クラブへ展開。
スポーツ・文化芸術を地域住民と行う。
2025年度からモデル実施、2030年度までの段階移行を目指す。

2026夏には中学生向けスポーツ教室も実施。

Evidence:
- https://www.city.mimasaka.lg.jp/soshiki/kyouiku/gakkoukyoiku/6947.html
- https://www.city.mimasaka.lg.jp/boshu/8988.html

#### ミライサク — POST-HIGH-SCHOOL ROUTE

18〜39歳が中心でGROWgle小中高の直接対象外だが、
地域での学び・活動・課題解決を支える若者エコシステムとして保持。

2026に制度化・補助金運用。

Evidence:
- https://www.city.mimasaka.lg.jp/soshiki/seisaku/sogoseisaku/info/8995.html

Assessment:
子ども体験
→ 中学生地域クラブ
→ 高校探究
→ 18歳以降の若者地域活動
という長い成長ルートが見える。

State: **HIGH_MATURITY / GROWTH_ROUTE_RICH**

### E. 西粟倉村 — MODEL REGION / EDUCATION FIELD

#### 百年の森林教育体験プログラム — CURRENT

2026:
- 親子で学校生活 / 放課後 / 村の暮らしを体験
- 2026-11-01〜11-14枠は募集中
- 子どものみの社会教育体験も実施

Evidence:
- https://www.vill.nishiawakura.okayama.jp/wp/%E7%99%BE%E5%B9%B4%E3%81%AE%E6%A3%AE%E6%9E%97%E6%95%99%E8%82%B2%E4%BD%93%E9%A8%93%E3%83%97%E3%83%AD%E3%82%B0%E3%83%A9%E3%83%A0/

#### 学校運営協議会 — CURRENT

幼稚園・小学校・中学校合同で運営。
2026年度は、生徒自身も一緒に話し合う場を設ける予定。

Evidence:
- https://www.vill.nishiawakura.okayama.jp/wp/%E8%A5%BF%E7%B2%9F%E5%80%89%E6%9D%91%E5%AD%A6%E6%A0%A1%E9%81%8B%E5%96%B6%E5%8D%94%E8%AD%B0%E4%BC%9A/

#### あわくらたんけんクラブ — LONG-RUN PROGRAM

2000年開始。
小中学生が村の山・川・星空・キャンプ等を体験。

Evidence:
- https://www.vill.nishiawakura.okayama.jp/wp/%E3%81%82%E3%82%8F%E3%81%8F%E3%82%89%E3%81%9F%E3%82%93%E3%81%91%E3%82%93%E3%82%AF%E3%83%A9%E3%83%96/

Assessment:
西粟倉はSOURCEを個別施設に分解しすぎると実態を失う。
村そのものを
**EDUCATION_FIELD / REGIONAL_EDUCATION_ECOSYSTEM**
として扱う価値がある。

State: **MODEL_REGION / HIGH_MATURITY**

### F. 高梁市 — CITY SYSTEM + NEW JUNIOR-HIGH ROUTE

#### たかはし子ども応援事業 — TOP-TIER SYSTEM SOURCE

2026-03-24更新。
各小学校区に地域学校協働活動推進員を配置。

- コミュニティ・スクール
- 地域学校協働
- 地域住民 / 企業 / 団体
- 放課後子ども教室
を一体運用。

Evidence:
- https://www.city.takahashi.lg.jp/soshiki/38/takahashi-okayamakodomo.html

#### 第4次教育振興基本計画

2026年3月策定。
- 地域学校協働
- 放課後子ども教室
- わくわくワーク
を全市的に広げる方針。

Evidence:
- https://www.city.takahashi.lg.jp/uploaded/attachment/34315.pdf

#### ジュニハイ・ホリメ — NEW CURRENT 2026 GROWTH ROUTE

2026年10月開始。
中学校休日部活動に代わり、
- スポーツ
- 文化芸術
- 地域活動
から自分に合った活動を選ぶ。

地域団体・地域クラブを登録 / 認定する制度も整備。

Evidence:
- https://www.city.takahashi.lg.jp/site/kyouikuiinkai/jyunihaihorime.html
- https://www.city.takahashi.lg.jp/reiki_int/reiki_honbun/r052RG00001505.html

Assessment:
小学生:
放課後 / わくわくワーク / 子どもの夢事業
↓
中学生:
ジュニハイ・ホリメ
↓
高校生・学生:
ミライイノベーション / 地域PBL
という明確な年齢接続が成立。

State: **VERY_HIGH_MATURITY / GROWTH_ROUTE_CONNECTED**

### G. 新見市 — CITY-WIDE SCHOOL NETWORK

#### 生涯学習課 2026主要事業

2026 CURRENT:
- 各公民館単位で放課後子ども教室
- 市内全小中学校で地域学校協働活動本部事業
- 公民館主催事業
- 青少年育成センター
- 出張おはなし会等

Evidence:
- https://www.city.niimi.okayama.jp/soshiki/soshiki_detail/index/46.html

Classification:
- CITY_WIDE_SYSTEM_SOURCE
- ALL_ELEMENTARY_JUNIOR_HIGH
- PUBLIC_HALL_NETWORK
- RECURRING

#### 中高生地域参加 — EMERGING YOUTH ACTION

地域審議会では、
「中高生が地域のイベント等に当事者として参加する取組」を議論。
中高生自身によるイベント企画案等が検討されている。

Evidence:
- https://www.city.niimi.okayama.jp/gyosei/gyosei_detail/index/187.html

Judgment:
現時点では制度検討段階。
CURRENT OPEN ACTIVITYとしては数えず、
YOUTH_ACTION_WATCHとする。

#### Existing routes
- 新しい特産品開発プロジェクト
- ミライイノベーション・プロジェクト
- 自然体験
等と接続。

State: **HIGH_MATURITY / YOUTH_ACTION_EMERGING**

## 25. Okayama North — Second Pass final view

Second Pass depth judgment completed for all 11 northern municipalities.

### Very high / model
- 高梁市: VERY_HIGH_MATURITY / GROWTH_ROUTE_CONNECTED
- 西粟倉村: MODEL_REGION / HIGH_MATURITY
- 美作市: HIGH_MATURITY / GROWTH_ROUTE_RICH
- 美咲町: HIGH_MATURITY / NETWORK_RICH

### Mature / selective
- 勝央町: NETWORK_RICH / SELECTIVE_DEEPENING
- 真庭市: NETWORK_RICH / SELECTIVE_DEEPENING
- 新見市: HIGH_MATURITY / YOUTH_ACTION_EMERGING
- 鏡野町: PARTIALLY_SATURATED

### Still open
- 奈義町: POLICY_TO_ACTIVITY_GAP
- 新庄村: POLICY_TO_PUBLIC_ACTIVITY_GAP
- 津山市: CURRENT_SYSTEM_VERIFY

## 26. Okayama Second Pass overall conclusion

岡山県:
- 南部14自治体
- 北部11自治体
合計25自治体についてSecond Pass深度判定を完了。

### Main conclusion

First Pass:
**見えるイベント / 地域資産 / 代表SOURCEを地図化**

Second Pass:
**機会を生み続けるSYSTEM / NETWORK / YOUTH ACTION / GROWTH ROUTEを追加**

この二層構造がGROWgle調査の標準として機能することを確認。

### Saturation principle validated

深掘り停止条件:
- 異なる検索経路でも既知SOURCE中心
- 新しいSYSTEM SOURCEが出ない
- 新規情報が小イベント詳細だけになる

再開条件:
- 新制度
- 新Gateway
- 新しい年齢接続
- 新しいCURRENT OPEN機会
- 地域空白を埋める新SOURCE

### Next geographic action

岡山はSecond Passの校正地域として一旦閉じる。

Next:
**広島 Second Pass**

Priority:
1. First Pass backlog（庄原等）
2. SYSTEM SOURCE / NETWORK層
3. YOUTH ACTION
4. GROWTH ROUTE
5. Saturation判定

岡山で確立した深度をそのまま適用する。


## 27. Hiroshima Second Pass — West / North block

Date: 2026-10-08

Target:
- 廿日市市
- 大竹市
- 安芸高田市
- 北広島町
- 安芸太田町
- 三次市
- 庄原市

Method:
岡山25自治体で確立した
SYSTEM SOURCE / YOUTH ACTION / GROWTH ROUTE / SATURATION
の差分探索を適用。

### A. 廿日市市 — SYSTEM LAYER CONFIRMED

First Passで既確認:
- こども計画
- 自然 / 農業 / スポーツ / こども商店街
- 宮島 / 吉和等の地域資産

Second Pass:
コミュニティ・スクールと地域学校協働活動の一体運用をCURRENT確認。

- 地域学校協働本部を複数校区で運用
- 放課後子ども教室を校区ごとに実施
- 学習支援、地域交流等
- 2026年度も地域と学校の連携・協働体制構築事業の目標設定あり

Evidence:
- https://www.city.hatsukaichi.hiroshima.jp/soshiki/58/99258.html
- https://www.city.hatsukaichi.hiroshima.jp/uploaded/attachment/78809.pdf

Assessment:
イベント列挙より、
校区単位の地域学校協働本部をSYSTEM SOURCEとして保持する方が価値が高い。

State: **HIGH_MATURITY / NETWORK_RICH**

### B. 大竹市 — GROWTH ROUTE STRONG

既存SOURCE:
大竹市地域学校協働本部。

2026 CURRENT:
- 放課後子ども教室
- らんらんカレッジ サマースクール / ウィンタースクール
- ジュニアリーダーズクラブ

ジュニアリーダー育成:
- 小5〜高校生
- 環境問題
- 防災
- 宿泊研修
- イベント企画
- グループワーク
- リーダーシップ / コミュニケーション

Evidence:
- https://www.city.otake.hiroshima.jp/soshiki/kyoikuiinkai/shogai/chiikigakkou/9222.html
- https://www.city.otake.hiroshima.jp/soshiki/somu/kikakuzaisei/gyomu/3/2/r8koho/8747.html

Assessment:
小学生の放課後体験
→ 小5〜高校生のジュニアリーダー
という明確な成長ルート。

State: **VERY_HIGH_MATURITY / GROWTH_ROUTE_CONNECTED**

### C. 安芸高田市 — CULTURAL YOUTH PIPELINE FOUND

#### 親子で挑戦「神楽教室」2026 — NEW CURRENT OPEN SOURCE

2026-10-06募集開始。
- 小1〜中3推奨
- 全6回
- 現役神楽団員が少人数指導
- 太鼓
- 舞
- 衣装
- 手物制作
- 最終回に実演
- 無料
- 定員10名程度

主催:
一般社団法人NEXTひろしま神楽プロジェクト
後援:
安芸高田市 / 教育委員会

Evidence:
- https://www.akitakata.jp/ja/shisei/section/syoukou/q497/

#### 子ども神楽団ネットワーク

2026第7回安芸高田こども神楽発表大会では、
市内外の多数の子ども神楽団 / ジュニア団体が出演。

Evidence:
- https://www.akitakata.jp/ja/shisei/section/syoukou/e160/

#### まちづくり助成金 — SUPPORTING SOURCE

2026も前後期で募集。
対象例として:
- 高校生の放課後の学び場
- 自然の中での子育て活動
- 若者による地域課題解決
- 地場産品 / 伝統芸能の新企画
を市が明示。

Evidence:
- https://www.akitakata.jp/ja/shisei/section/kikaku/machizukuri/

Assessment:
First Passでは神楽を「文化資産」として保持していたが、
Second Passで
文化資産 → 継続学習 → 子ども団体 → 発表
という成長経路が具体化。

State: **NOT_SATURATED / CULTURE_GROWTH_ROUTE_HIGH**

### D. 北広島町 — HIGH-SCHOOL COMMUNITY ACTION + REGIONAL CLUB

#### 高校生の観光振興参画 — CURRENT YOUTH ACTION

2026:
町内高校生が
- 神楽公演運営
- 観光振興
- 地域の自然 / 文化発信
等へボランティア参加。

町は若者の地域参画を、
成長・地元愛・郷土への誇りにつなげると明示。

Evidence:
- https://www.town.kitahiroshima.lg.jp/soshiki/11/42863.html

#### 高校生の町内企業見学 — CURRENT RECURRING

2026-09-07:
高校1年生が町内企業を訪問。
町は「毎年企業見学を実施」と明記。

Evidence:
- https://www.town.kitahiroshima.lg.jp/soshiki/11/33241.html

#### 地域スポーツクラブ活動体制整備

中学生が地域スポーツ / 文化活動を継続できるよう、
地域クラブ活動の助成制度を運用。

Evidence:
- https://www.town.kitahiroshima.lg.jp/soshiki/5/50960.html

Assessment:
教育民泊だけでなく、
中学生地域クラブ
→ 高校生企業理解 / 地域ボランティア
という成長ルートが存在。

State: **HIGH_MATURITY / YOUTH_ACTION_RICH**

### E. 安芸太田町 — POLICY + ACCESS INFRASTRUCTURE

既存最重要SOURCE:
特色ある体験活動支援事業
（町内小中学生が町内アクティビティを無料体験）。

Second Pass:
2026-09-30更新の教育委員会で、
- 子どもの意見表明と尊重
- 自然保育・教育
- 地域と学校の連携・協働体制構築事業
- 放課後子ども教室補助
をCURRENTな教育政策系統として確認。

Evidence:
- https://www.akiota.jp/site/kyoiku/

Assessment:
「体験料を支援する制度」と
「学校・地域を接続する制度」が両方ある。
GROWgleではSUPPORTING_INFRASTRUCTURE代表地域として扱う。

State: **VERY_HIGH_MATURITY / ACCESS_SUPPORT_MODEL**

### F. 三次市 — DISTRIBUTED AFTERSCHOOL SYSTEM CONFIRMED

#### 放課後子ども教室

現行ページで9か所。
- 小1〜6
- 地域施設 / 学校
- 地域住民参画
- 学習
- スポーツ
- 文化活動
- 地域交流
- 住民自治組織等が運営

2026年度放課後児童クラブ案内でも、
No.23〜31が地域実施の放課後子ども教室と明記。

Evidence:
- https://www.city.miyoshi.hiroshima.jp/soshiki/49/31081.html
- https://www.city.miyoshi.hiroshima.jp/site/kosodate/32359.html

#### 部活動地域展開

2026施政方針で、
子どもが「やりたい / やってみたい」スポーツ・文化芸術活動を続ける環境として、
休日部活動の地域展開を推進。

Evidence:
- https://www.city.miyoshi.hiroshima.jp/site/mayor/37316.html

Assessment:
First Passで確認した
- スポーツ・文化補助
- 学びの多様化学校
に加え、
小学生放課後 → 中学生地域活動
の年齢接続を確認。

State: **VERY_HIGH_MATURITY / SYSTEM_CONNECTED**

### G. 庄原市 — BACKLOG PARTIALLY RESOLVED

First Passでは:
自然・農林畜産ポテンシャルは高いが、
2026の公開子ども体験をFirst-partyで十分確定できず。

Second Passで以下を確認。

#### 県立広島大学 庄原キャンパス — MAJOR REGIONAL SOURCE

2026公開講座:
- 農業
- 環境科学
- 遺伝子解析
等。

庄原市教育委員会と大学の連携による市民公開講座も継続実績。
2025年度には、
小3〜6・中学生向けの大学実験室での理科実験講座を実施。

Evidence:
- https://www.pu-hiroshima.ac.jp/site/koukai-kouza/list93-2200.html
- https://www.pu-hiroshima.ac.jp/site/koukai-kouza/s-kouza20250825.html

Judgment:
大学側をSOURCE MASTERとして監視する価値が高い。
2026の公開講座すべてが子ども対象とは限らないため、
対象年齢は個別に確認する。

#### 保育園留学 — NEW 2026 RELATIONSHIP-Population SOURCE

2026施政方針で新規事業化。
市外の子どもが1〜2週間、
市内保育所等へ通いながら家族で地域に滞在。

目的:
- 子ども主役の暮らし体験
- 地域と利用家族の関係構築
- 関係人口
- 二地域居住

Evidence:
- https://www.city.shobara.hiroshima.jp/main/government/seisaku/cat01/post_1963.html
- https://www.city.shobara.hiroshima.jp/main/2026/02/7ea1b3b141ecf1934518bddf4ba6bdf5_1.pdf

Classification:
- EARLY_CHILDHOOD / FAMILY
- REGIONAL_LIFE_EXPERIENCE
- CURRENT_NEW_2026
- SUPPORTING_INFRASTRUCTURE

#### 庄原ファンクラブ「え～農体験」 — CURRENT WORKS/NATURE SOURCE

2026:
- りんご摘果
- 牧場散歩 / チーズ作り
等の農体験を実施。

会員限定だが、市外参加者と地域の農業 / 暮らしを接続するSOURCE。

Evidence:
- https://www.city.shobara.hiroshima.jp/event/2026/05/07/post_978.html
- https://www.city.shobara.hiroshima.jp/event/2026/05/15/post_985.html

Assessment:
庄原は「子ども向けイベントがない」のではなく、
大学 / 関係人口 / 農体験という複数の入口に情報が分散していた。

State: **BACKLOG_REDUCED / NOT_SATURATED**

Remaining:
- 小中学生が直接申し込める2026大学公開講座
- 教育委員会の青少年 / 放課後SYSTEM
- 農林畜産のOPEN_PUBLIC体験
のCURRENT確認。

## 28. Hiroshima West / North block conclusion

### Very high maturity
- 大竹市
- 安芸太田町
- 三次市

### High maturity
- 廿日市市
- 北広島町

### Still valuable to deepen
- 安芸高田市: 文化→子ども団体→若者活動
- 庄原市: 大学 / 農林畜産 / 教育行政SYSTEM

### Important calibration difference from Okayama

広島西部・北部では、
First Passの時点ですでにSYSTEM SOURCEをかなり拾えていた。

Therefore Second Pass is shifting from:
「隠れた制度の発見」
to:
「制度 → 年齢接続 → 若者主体化 → CURRENT活動」
の確認へ。

Next:
- 広島東部
- 中央東部
- 呉 / 江田島
- 広島市 / 安芸郡
を同じ差分方式で走査。


## 29. Hiroshima Second Pass — East block

Date: 2026-10-08

Target:
- 福山市
- 府中市
- 尾道市
- 三原市
- 世羅町
- 神石高原町

### A. 福山市 — VERY HIGH MATURITY / CITY-WIDE SYSTEM + YOUTH ECOSYSTEM

#### コミュニティ・スクール — CURRENT 2026 CITY-WIDE

2026年度から、すべての市立小中高等学校でコミュニティ・スクールを導入。
中学校区ごとに学校運営協議会を設置し、2026年度は33協議会。

地域学校協働活動は、
- 地域住民
- 保護者
- 学生
- NPO
- 民間企業
- 団体 / 機関
等が参加。

Evidence:
- https://www.city.fukuyama.hiroshima.jp/site/koho-202601/384821.html
- https://www.city.fukuyama.hiroshima.jp/soshiki/gakuji/386659.html

#### 放課後子ども教室 — CURRENT 2026

2026-08-17更新。
市内29学区で実施。
小学生対象で、
- 学習
- 工作
- スポーツ
- 体験
- 地域交流
等。

Evidence:
- https://www.city.fukuyama.hiroshima.jp/site/kosodate/289869.html

#### Existing youth ecosystem

First Passの
- スタイリィ
- ミライゴト
- Sta-sh
を合わせると、
小学生の地域体験
→ 中高生の若者拠点
→ 高校 / U24の創業・地域課題
へ接続。

State: **VERY_HIGH_MATURITY / CITY_WIDE_GROWTH_ROUTE**

### B. 府中市 — INDUSTRY + COMMUNITY SCHOOL MODEL

#### コミュニティ・スクール × 地域学校協働

2026-05-20の市公式で、
府中市内複数校の学校運営協議会が、
コミュニティ・スクールと地域学校協働活動の一体的推進で文部科学大臣表彰実績を持つことを確認。

Current education system:
- CS連絡協議会
- 地域コーディネーター育成
- 地域住民 / 団体ネットワーク
- 部活動の地域移行

Evidence:
- https://www.city.fuchu.hiroshima.jp/soshiki/kyoiku_iinkai/gakkoukyoikuka/hyosyokankei/860.html
- https://www.city.fuchu.hiroshima.jp/material/files/group/23/kyoikusinkoukihonkeikaku.pdf

#### Existing child-industry route

First Pass:
- 木育
- ポムポム
- 府中家具
- 中学生職場体験
- i-coreFUCHU

Assessment:
地域学校協働の基盤と地場産業学習が強く接続。

State: **HIGH_MATURITY / INDUSTRY_EDUCATION_NETWORK**

### C. 尾道市 — AFTERSCHOOL NETWORK ADDED

#### 放課後子ども教室 — SYSTEM SOURCE

現行市ページで11小学校区を確認。

- 地域ボランティア
- 学校 / 公民館
- 週1〜3日または年数回
- 昔遊び
- スポーツ
- 工作
- 読み聞かせ
- 英語
- 生け花
- 自然学習
等。

Evidence:
- https://www.city.onomichi.hiroshima.jp/site/onohug/3065.html
- https://www.city.onomichi.hiroshima.jp/soshiki/60/

#### Existing growth routes

First Pass:
- 小中学生青少年体験講座
- 美術館ネットワーク
- 高校生データサイエンス
- 尾道商業商品開発

Assessment:
放課後SYSTEMが加わり、
小学生地域体験 → 中学生体験 → 高校専門 / 商品開発
の接続が見えた。

State: **HIGH_MATURITY / SELECTIVE_DEEPENING**

### D. 三原市 — CHILD CIVIC PARTICIPATION CONFIRMED CURRENT

#### みはら こどもまんなかかいぎ — CURRENT 2026

2026年度も開催。
市公式で7月27日・8月3日の開催を確認。

制度として、
子ども・若者の意見を市のこども計画や公共空間整備へ反映している。

過年度:
小学3年生〜22歳まで参加し、
「将来のみはらのまち」を議論。

Evidence:
- https://www.city.mihara.hiroshima.jp/site/kosodate/list711-2592.html
- https://www.city.mihara.hiroshima.jp/soshiki/17/
- https://www.city.mihara.hiroshima.jp/site/kosodate/172647.html

#### Existing strong route

- こどもおしごとチャレンジ
- 未来創造たまご塾
- 中学生地域スポーツ / 文化
- 高校生商品開発

Assessment:
「仕事を体験する」だけでなく
「市政へ意見を反映する」ルートを持つ。

State: **VERY_HIGH_MATURITY / CIVIC_GROWTH_ROUTE**

### E. 世羅町 — SYSTEM LAYER CONFIRMED

#### 放課後子供教室

2026-08-06更新。
町の社会教育課でCURRENT運用を確認。

こども計画では:
- 各小学校区で実施
- 放課後児童クラブとの連携
- 学校施設活用
を方針化。

Evidence:
- https://www.town.sera.hiroshima.jp/soshiki/10/
- https://www.town.sera.hiroshima.jp/uploaded/attachment/10268.pdf

#### 地域クラブ — CURRENT TRANSITION

2026-08-10指導者募集。
2026-09-30には部活動地域展開の指導者研修を案内。

Evidence:
- https://www.town.sera.hiroshima.jp/soshiki/10/
- https://www.town.sera.hiroshima.jp/soshiki/10/17647.html

#### Existing route

- 田んぼの学校
- 農業体験
- 里山 / 科学
- スポーツ支援

Assessment:
農業体験だけでなく、
放課後 → 中学生地域クラブへ制度接続。

State: **HIGH_MATURITY / RURAL_SYSTEM_CONNECTED**

### F. 神石高原町 — SYSTEM + FUTURE TRANSITION

#### 放課後子ども教室

各協働支援センターと地域住民を中心に実施。
学校・家庭・地域の連携を目的とする。

Evidence:
- https://www.jinsekigun.jp/town/formation/mirai/04/p893/

#### 中学校部活動地域展開 — CURRENT 2026

2026-08-24:
第1回協議会。
地域団体、学校、PTA等が参加。
2031年度までに全ての部活動で地域展開等を実現する目標。

Evidence:
- https://www.jinsekigun.jp/town/formation/kyouiku/01/u150/

#### じんせきミライ会議 — CIVIC PARTICIPATION WATCH

2026-07-07第1回。
将来の町の地域資源 / 課題を住民が議論。

50歳以下を中心とする未来世代ワークショップとして制度設計。
ただし18歳未満の参加条件は今回の一次情報では明示されていないため、
GROWgle CHILD/YOUTH CURRENTとしては未確定。

Evidence:
- https://www.jinsekigun.jp/town/formation/mirai/oshirase/y376/c133/
- https://www.jinsekigun.jp/town/formation/mirai/oshirase/u121/

Assessment:
First Passの自然 / 探究に、
放課後SYSTEMと中学生地域クラブ移行が追加。

State: **MATURING / PUBLIC_YOUTH_ACTION_GAP**

## 30. Hiroshima Second Pass — Central East / Kure-Etajima

### A. 東広島市 — MODEL YOUTH PARTICIPATION REGION

2026 HIGASHIHIROSHIMAゆーす:
- 地域まるごと探求ラボ
- イベント企画等挑戦講座
- チームボランティア
- 体験の場
を統合。

中高生が
企画 → 運営 → 地域活動 → ボランティア
へ進める。

2026募集ではイベント企画等挑戦講座を通年15回程度予定。

Evidence:
- https://www.city.higashihiroshima.lg.jp/material/files/group/76/gesutotexi-tya-311.pdf

Existing:
- 発明クラブ
- 広島大学STEM
- 企業探検
- 学生スタートアップ

State: **MODEL_REGION / VERY_HIGH_MATURITY**

### B. 竹原市 — ELEMENTARY STRONG, MIDDLE/HIGH PLACE EMERGING

#### 竹原こども未来創造大学
First Pass最重要SOURCE。
小学生向け地域カリキュラムとして成熟。

#### 中高生学習スペース — CURRENT 2026

2026-09-12から実証開設。
対象:
市内在住または市内通学の中高生。
平日15:00〜20:00。

Evidence:
- https://www.city.takehara.lg.jp/soshikikarasagasu/kikakuseisakuka/gyomuannai/koukyou/8451.html

Assessment:
小学生の地域体験は強い。
中高生について「居場所」は新設されたが、
YOUTH ACTION / PROJECT型はまだ薄い。

State: **HIGH_ELEMENTARY_MATURITY / YOUTH_ACTION_GAP**

### C. 大崎上島町 — ISLAND EDUCATION ECOSYSTEM

First Pass:
- 広島商船高専
- まるごと島体験
- 大崎上島学
- 櫂伝馬
- 海 / 造船 / 漁業 / 農業

Second Pass current connection:
中学校3年生が大崎海星高校オープンスクールで、
高校生が日常的に取り組む「仕事図鑑」作成を体験。

2026年度も高校魅力化スタッフを町が募集し、
高校を地域教育拠点として支援。

Evidence:
- https://www.town.osakikamijima.hiroshima.jp/soshiki/kyoiku_iinkai/osakikamijima_jhs/
- https://www.town.osakikamijima.hiroshima.jp/soshiki/kshogai/shakyoibento_1/8210.html

Assessment:
中学校 → 地域高校 → 商船高専 / 地域産業
という島内成長ルートが成立。

State: **MODEL_REGION / EDUCATION_FIELD**

### D. 呉市 — NEW TEEN INFRASTRUCTURE

#### 中高生世代交流施設 — NEW CURRENT DEVELOPMENT

2027年度、呉駅前複合施設内に開設予定。
2026-09に愛称募集と、
施設に置く本のアンケートを実施。

Evidence:
- https://www.city.kure.lg.jp/soshiki/60/kureeki-tyuukousei-ibasyo-aisyoubosyuu.html

Classification:
- MIDDLE / HIGH
- FUTURE_CONSTANT_FACILITY
- COMMUNITY / YOUTH_PLACE
- CIVIC_INPUT

#### 子どもの居場所づくり助成

2026年度も、
子どもの居場所づくりに取り組む団体を公募し採択。

Evidence:
- https://www.city.kure.lg.jp/soshiki/60/

#### 放課後児童会・子供教室校内交流型

市は校内交流型事業を制度化し、
放課後児童会と子供教室を連携。

Evidence:
- https://www.city.kure.lg.jp/soshiki/60/kounaikouryuugata.html

Existing:
- 呉高専
- TADANO X BASE
- 地域応援プロジェクト
- 呉ポートピア

Assessment:
小学生の放課後 / 体験
→ 中高生交流施設
→ 高専 / 学生
の新しい接続が見える。

State: **VERY_HIGH_MATURITY / YOUTH_INFRASTRUCTURE_EXPANDING**

### E. 江田島市 — EDUCATIONAL TRAVEL + REGIONAL CLUB

#### 認定地域クラブ — NEW CURRENT 2026

2026年度から認定地域クラブ活動補助制度。
学校部活動を継承・発展させたスポーツ / 文化芸術活動を、
- 財政支援
- 学校施設優先利用
で支援。

Evidence:
- https://etajima.edumap.jp/school/bukatsu

#### 地域提案型活動支援補助金

2026年度10事業採択。
世代間交流、海、環境、地域づくり等を支援。

Evidence:
- https://www.city.etajima.hiroshima.jp/cms/s/articles/show/11123

Existing:
- 選択別体験プログラム
- 海 / 農業 / 環境 / 工芸
- 教育旅行

Assessment:
団体向け体験に加え、
中学生の地域クラブと地域活動支援制度が接続。

State: **HIGH_MATURITY / GROUP_AND_LOCAL_ROUTE**

## 31. Hiroshima East-Central conclusion

### Very high / model
- 福山市
- 三原市
- 東広島市
- 呉市
- 大崎上島町

### High maturity
- 府中市
- 尾道市
- 世羅町
- 江田島市

### Still selective value
- 神石高原町: 18歳未満の公開YOUTH ACTION
- 竹原市: 中高生のPROJECT / YOUTH ACTION

Key pattern:
広島はFirst PassからSYSTEM SOURCEが強く、
Second Passの価値は
**年齢接続と子ども・若者が「参加者→担い手」へ変わる地点**
を見つけることにある。

Next:
広島市・安芸郡
- 広島市
- 府中町
- 海田町
- 熊野町
- 坂町

を走査し、広島Second Pass全県締めへ。


## 32. Hiroshima Second Pass — Hiroshima City / Aki District closeout

Date: 2026-10-08

Target:
- 広島市
- 府中町
- 海田町
- 熊野町
- 坂町

### A. 広島市 — LARGE-CITY YOUTH INFRASTRUCTURE

#### 中高生フリースペース「放課後シャレオ」 — CURRENT 2026

紙屋町シャレオに設置された中高生向けフリースペース。
学校・学年を越えて過ごせる場所で、
大学生等スタッフへの相談、交流、定期イベントを実施。

2026年:
- ボードゲーム大会
- 宿題イベント
- ビリヤード等
を確認。

Evidence:
- https://www.city.hiroshima.lg.jp/living/kosodate/1021261/1042147/1050755.html

Classification:
- MIDDLE / HIGH
- CONSTANT / YOUTH_PLACE
- COMMUNITY / PEER_CONNECTION
- CURRENT_2026

#### 放課後子供教室 — CITY PLAN

広島市こども・若者計画で、
全小学生を対象に地域との連携・協働による
学習支援、体験、交流活動を定期的・継続的に提供する方針を確認。

Evidence:
- https://www.city.hiroshima.lg.jp/uploaded/attachment/255798.pdf

Assessment:
大都市では個別イベントより、
- 中高生専用拠点
- 放課後SYSTEM
- 科学館 / 児童館 / 職場体験網
をSOURCE MASTERとして管理する。

State: **VERY_HIGH_MATURITY / BIG_CITY_YOUTH_INFRASTRUCTURE**

### B. 府中町 — SCHOOL-COMMUNITY SYSTEM CONFIRMED

2026:
- 地域と学校の連携・協働体制構築事業の目標設定
- 放課後子供教室
- 地域学校協働活動推進員
- 学校・家庭・地域の連携
をCURRENT確認。

2026第3次教育振興基本計画も開始。

Evidence:
- https://www.town.fuchu.hiroshima.jp/life/1/11/index-2.html
- https://www.town.fuchu.hiroshima.jp/site/finance/54538.html
- https://www.town.fuchu.hiroshima.jp/site/education/54639.html

2026の府中町放課後子供教室では、
水分峡森林公園で「みくまり峡里山散策」を実施。
大学生ボランティアチームも参加。

Evidence:
- https://www.pref.hiroshima.lg.jp/site/center/center-model-wakuwaku-wakuwaku-top.html

Assessment:
First Passのマツダ / 地域資産に、
学校地域協働SYSTEMが追加。

State: **HIGH_MATURITY / SCHOOL_COMMUNITY_NETWORK**

### C. 海田町 — AFTERSCHOOL + YOUTH PARTICIPATION SIGNALS

#### 放課後子供教室 — CURRENT 2026

2026-10-01更新。
生涯学習課が現行運用。

Evidence:
- https://www.town.kaita.lg.jp/soshiki/9-2.html
- https://www.town.kaita.lg.jp/soshiki/27/

#### 地域学校協働 — CURRENT

2026-08-20、
「地域と学校の連携・協働体制構築事業」の目標達成度評価を公開。

2026〜2030教育大綱でも、
地域学校協働活動による
家庭教育 / 学習支援を重点化。

Evidence:
- https://www.town.kaita.lg.jp/soshiki/27/
- https://www.town.kaita.lg.jp/img/koenokouhou/202603/06.html

#### 中学生の地域参加 — CURRENT SIGNAL

2026「二十歳のつどい」で、
町内中学生が
- 司会
- 合唱
- 抽選会運営
等に参加。

Evidence:
- https://www.town.kaita.lg.jp/img/koenokouhou/202602/02.html

#### 部活動地域展開 — CURRENT DISCUSSION

2026に検討部会を継続。
推進だよりも発行。

Evidence:
- https://www.town.kaita.lg.jp/soshiki/26/146859.html

Assessment:
小学生放課後SYSTEM
→ 中学生地域参加
→ 中学校地域活動移行検討
という接続が見える。

State: **HIGH_MATURITY / YOUTH_ACTION_EMERGING**

### D. 熊野町 — CULTURE + AFTERSCHOOL SYSTEM

#### 土曜くまのっ子教室 — CURRENT 2026

2026-04-20更新。
放課後 / 週末に、
- 遊び
- スポーツ
- 体験活動
- 異学年交流
- 地域の大人との交流
を実施。

地域コーディネーター、協働活動支援員等を配置。

Evidence:
- https://www.town.kumano.lg.jp/3/2/7348.html

#### 地域学校協働 / 文化教育

教育要覧では、
- 筆づくり体験
- 書道
- 子ども司書
- 防災減災講座
- 工作 / 料理 / 異文化交流
等を地域教育として体系化。

Evidence:
- https://www.town.kumano.hiroshima.jp/www/contents/1686227945123/files/R6kyoikuyouran.pdf

2026年には県の大学生ボランティア派遣事業で、
熊野町民会館のミステリーナイトへ大学生が参加。

Evidence:
- https://www.pref.hiroshima.lg.jp/site/center/center-model-wakuwaku-wakuwaku-top.html

Assessment:
筆産業だけでなく、
文化体験 + 放課後SYSTEM + 多世代 / 大学生接続がある。

State: **HIGH_MATURITY / CULTURE_SYSTEM_CONNECTED**

### E. 坂町 — SMALL-TOWN AFTERSCHOOL MODEL

#### 放課後子ども教室 — CURRENT 2026

2026年2月広報で、
児童・ボランティア募集を確認。

あわせて
「友遊サタデー」3地区合同開催を確認。

Evidence:
- https://www.town.saka.lg.jp/2026/01/30/%E5%BA%83%E5%A0%B1%E3%81%95%E3%81%8B%EF%BC%9A-%E4%BB%A4%E5%92%8C8%E5%B9%B42%E6%9C%88%E5%8F%B7%EF%BC%88%E7%AC%AC834%E5%8F%B7%EF%BC%89/

教育行政方針では、
- 放課後子ども教室
- 子どもチャレンジ講座
- 留守家庭児童会
を「放課後子どもプラン」として一体運用。

Evidence:
- https://www.town.saka.lg.jp/2023/03/20/kyoikugyoseihoushin/

#### 部活動 — UNIQUE LOCAL MODEL

2026時点、県内で唯一「休日部活動を地域クラブへ全面移行しない」方針。
1995年度から外部指導員を導入し、
学校部活動の中で地域人材が指導に参加。

Evidence:
- https://www.fnn.jp/articles/-/1076152

Assessment:
単純な「地域クラブ移行率」では評価できない。
坂町は
**学校内に地域人材を入れる独自モデル**
として保持。

State: **HIGH_MATURITY / LOCAL_MODEL_DISTINCT**

## 33. Hiroshima Second Pass — Prefecture closeout

広島県23市町すべてについて、
First Passに加えSecond Passの成熟度 / 深度判断を付与可能な状態へ到達。

### Very high / model examples
- 福山市: CITY_WIDE_GROWTH_ROUTE
- 三原市: CIVIC_GROWTH_ROUTE
- 東広島市: MODEL_YOUTH_PARTICIPATION
- 呉市: YOUTH_INFRASTRUCTURE_EXPANDING
- 大崎上島町: EDUCATION_FIELD
- 大竹市: GROWTH_ROUTE_CONNECTED
- 安芸太田町: ACCESS_SUPPORT_MODEL
- 三次市: SYSTEM_CONNECTED
- 広島市: BIG_CITY_YOUTH_INFRASTRUCTURE

### High maturity
- 府中市
- 尾道市
- 世羅町
- 江田島市
- 廿日市市
- 北広島町
- 府中町
- 海田町
- 熊野町
- 坂町

### Still selective value
- 安芸高田市
- 庄原市
- 神石高原町
- 竹原市

### Hiroshima-specific finding

広島Second Passでは、
First Pass時点からSYSTEM SOURCEが比較的よく取得できていた。

Second Passの主な追加価値は:
1. 年齢接続
2. 子ども・若者が受益者から担い手へ変わる地点
3. 地域クラブ / 放課後 / 若者拠点の接続
4. 地域独自モデルの発見
5. CURRENTな制度運用確認

### Saturation judgment

広島県全体を無差別に再検索する段階は終了。

今後は:
- selective value地域
- 新しいCURRENT OPEN機会
- 新制度
- 新成長ルート
- 新Gateway
のみ差分更新。

## 34. Next geographic action

Next:
**兵庫 Second Pass**

岡山・広島で確立した基準:
- SYSTEM SOURCE
- YOUTH ACTION
- GROWTH ROUTE
- REGIONAL MODEL
- SATURATION

をそのまま適用。

兵庫はFirst Passで41市町を一巡済みのため、
全件再検索ではなく、
CheckpointのSecond Pass重点地域から優先する。


## 35. Hyogo Second Pass — Priority Harima / West Harima block 1

Date: 2026-10-09

Target:
- 高砂市
- 播磨町
- 小野市
- 西脇市
- 多可町
- 相生市
- 赤穂市
- 太子町
- 市川町
- 福崎町
- 神河町

Method:
First Pass重点地域について、
REGION_IDENTITY → SYSTEM SOURCE → YOUTH ACTION → GROWTH ROUTE → PUBLIC ACCESS
の順に差分確認。

### A. 高砂市 — VERY HIGH MATURITY / INDUSTRY + CIVIC YOUTH

#### 企業体験 — CURRENT 2026

高砂夏休み子ども教室（カネカ高砂工業所）:
- 工場バスツアー
- 製品学習
- カネカロンを使ったものづくり
- 企業社員が直接指導
- 小学生向け

Evidence:
- https://www.city.takasago.lg.jp/gyoseisite/kosodate_kyoiku/kenzenikusei_seishonen/2/12203.html

市の若者・青少年育成ページには、
2026:
- 三菱重工業での夏休み子ども教室
- 中学生サイエンスキャンプ
- 若者チャレンジ支援窓口
- 中高生世代学習応援
等も集約。

Evidence:
- https://www.city.takasago.lg.jp/gyoseisite/kosodate_kyoiku/kenzenikusei_seishonen/2/2/index.html

#### こども・若者政策参加 — CURRENT

2026-08-02:
市内小中学生13名が
「市長と話そう！高砂市がこんなまちになったらいいな」
へ参加。

子ども自身が
- 市の現状
- 将来
- 自分たちにできること
を考え、市長へ意見。

Evidence:
- https://www.city.takasago.lg.jp/soshikikarasagasu/kodomowakamonoseisakuka/seisaku_keikaku/1_1/14182.html

#### 若者未来会議 / 子ども・子育て・若者会議

高校生世代〜若者の居場所や政策を扱う若者部会を継続。
2026年度も子ども・子育て・若者会議を開催。

Evidence:
- https://www.city.takasago.lg.jp/gyoseisite/kosodate_kyoiku/kosodateshien/12063.html

Assessment:
工業都市資産が
小学生企業体験
→ 中学生科学
→ 高校生世代若者政策
へ接続。

State:
**VERY_HIGH_MATURITY / INDUSTRY_CIVIC_GROWTH_ROUTE**

### B. 播磨町 — ARCHAEOLOGY SYSTEM + AFTERSCHOOL

#### 放課後子ども教室「みんなでアソビバ！」 — SYSTEM SOURCE

2016年度から継続。
地域と学校の連携・協働体制構築事業として運用。

2026-07-28更新で現行制度として確認。

Evidence:
- https://www.town.harima.lg.jp/gakkokyoiku/haratakikata2025.html

#### 郷土資料館 親子体験教室 — CURRENT 2026

2026年度年間予定を公開。
例:
- 土器づくり
- 埴輪づくり
- 古代窯
- 大中遺跡の絵
- ミニ竪穴住居

小学生から中高生・大人まで参加可能な回もある。

Evidence:
- https://www.town.harima.lg.jp/kyodoshiryokan/kanko/kyodoshiryokan/kyoshitsu/taikenn.html
- https://www.town.harima.lg.jp/mobile/kyodoshiryokan/r8minitateanazyukyo.html

#### 大中遺跡 — LIVE HERITAGE SOURCE

2026年には実際の発掘調査現場も見学可能。
大中遺跡は町内中学生が発見した歴史を持つ。

Evidence:
- https://www.town.harima.lg.jp/kyodoshiryokan/0521osirase.html

Assessment:
First Passの「考古体験」は、
単発イベントではなく
郷土資料館年間SOURCE + 放課後SYSTEM
として構造化できる。

工業 / 海の公開子ども体験はまだ弱い。

State:
**HIGH_MATURITY_IN_CULTURE / INDUSTRY_ACCESS_GAP**

### C. 小野市 — ALL-SCHOOL COMMUNITY SYSTEM + LOCAL INDUSTRY EDUCATION

#### コミュニティ・スクール — CITY-WIDE SYSTEM

2025年度から
市立小・中・特別支援学校全13校で導入。

地域学校協働活動として:
- 見守り
- 環境整備
- 部活動支援
- 学習支援
- 体験活動
- 地域ゲストティーチャー
- トライやる支援
を位置付け。

Evidence:
- https://www.city.ono.hyogo.jp/kosodate_gakko/school/shochugakko/14129.html

#### 播州そろばん — CURRENT MULTI-AGE INDUSTRY CULTURE

2026-08-07、
第52回小野市珠算競技大会。

対象:
- 小学4年以下
- 小5・6
- 中高生
- シニア

小野市 / 商工会議所 / 珠算振興会が共同開催。

Evidence:
- https://www.city.ono.hyogo.jp/soshikikarasagasu/chiikishinkobu_sangyosozoka/gyomuannai/4/6/10682.html

Assessment:
そろばん産業は「見学イベント」より、
子どもが技能を継続して身につけ競技する文化として地域教育へ接続。

刃物 / ものづくりのOPEN_PUBLIC導線は引き続き差分探索対象。

State:
**HIGH_MATURITY / LOCAL_SKILL_SYSTEM**

### D. 西脇市 — Banshu-ori CONNECTION CONFIRMED

#### みらフェス 2026 — INDUSTRY / SCHOOL / UNIVERSITY GATEWAY

2026 current:
- 西脇高校: 科学体験、播州織小物
- 西脇工業高校: ものづくり
- 西脇北高校: 播州織ワークショップ
- 兵庫教育大学
- 光洋機械産業
- Panasonic
- NPO
等が子ども向け体験を提供。

Evidence:
- https://www.city.nishiwaki.lg.jp/miraie/ivent/reiwa_8/29951.html

Existing SOURCE:
Miraie / こどもプラザ（小1〜18歳）。

Assessment:
First Passで残っていた
「播州織 → 子ども体験」
の接続を2026 currentで確認。

地域高校が
地域産業を子どもへ翻訳する中間SOURCEになっている。

State:
**VERY_HIGH_MATURITY / TEXTILE_EDUCATION_GATEWAY**

### E. 多可町 — SUGIHARA PAPER AS SCHOOL-WIDE CULTURAL ROUTE

#### 杉原紙 — ALL-ELEMENTARY SCHOOL EXPERIENCE

2026:
多可町の全小学校で、
6年生が杉原紙を自ら紙すきし、
卒業証書を制作する取組を確認。

Evidence:
- https://www.town.taka.lg.jp/matsuies/topics/?pageID=2

4年生親子活動でも、
杉原紙を使ったうちわ制作。

Evidence:
- https://www.town.taka.lg.jp/matsuies/topics/?pageID=1

#### 杉原紙展示・体験工房 — PERMANENT SOURCE

町設置の展示・体験施設。
杉原紙研究所が管理運営。

Evidence:
- https://www.town.taka.lg.jp/about_taka/mokuzou/detail/id%3D18275

#### 那珂ふれあい館 — PUBLIC ACTIVITY SOURCE

参加者の年齢を含むWeb申込を備えたイベントSOURCE。

Evidence:
- https://www.town.taka.lg.jp/nakafure_app/

Assessment:
杉原紙は
学校教育
→ 親子活動
→ 常設体験施設
という複数導線で継承。

First Passの「学校内で濃いが公開導線不明」はかなり解消。

播州織 / 森林については追加余地あり。

State:
**HIGH_MATURITY / CULTURE_TRANSFER_SYSTEM**

### F. 相生市 — PERON AS CROSS-AGE REGIONAL CURRICULUM

2026:
- こどもの日ペーロン体験乗船
- 小学校のペーロン体験
- 相生産業高校1年生のペーロン体験
を確認。

Evidence:
- https://www.city.aioi.lg.jp/uploaded/attachment/25231.pdf
- https://www.city.aioi.lg.jp/soshiki/wakasanosho/2025gakkounoyousu.html

相生ペーロン海館は
体験乗船対応設備を備えた常設拠点。

Evidence:
- https://www.city.aioi.lg.jp/soshiki/chiikishinko/aioipe-ronkaikan.html

Assessment:
ペーロンは
一般親子
→ 小学生
→ 高校生
まで接続する地域文化教育資産。

造船産業の子ども向け公開体験はまだ弱い。

State:
**HIGH_MATURITY_IN_MARITIME_CULTURE / SHIPBUILDING_ACCESS_GAP**

### G. 赤穂市 — SALT / MARINE PERMANENT ACCESS

#### 海洋科学館・塩の国 — CONSTANT OPEN SOURCE

入館者は塩づくり体験が可能。
小中学生も利用可能。
常設施設として、
赤穂の塩産業 / 海 / 科学を直接体験できる。

Evidence:
- https://www.city.ako.lg.jp/edu/shougai/shisetsu/bunka/shionokuni.html

Assessment:
First Passで不足していた
「塩 → 公開子ども体験」の接続は、
常設SOURCEで解消。

Existing:
赤穂こどもエコクラブ。

Together:
環境
+ 海
+ 塩産業
の成長接続を保持。

State:
**HIGH_MATURITY / SALT_MARINE_IDENTITY_CONNECTED**

### H. 太子町 — HISTORY × DIGITAL YOUTH CO-CREATION

#### ぼうじぃ陣地とりゲーム — YOUTH CO-CREATION

聖徳太子ゆかりの地域伝説をもとにしたゲーム。

地域小学生を中心に実地版を体験。
その後、
- 町内小学生
- 太子高校生
を中心とするプログラミングクラブが
デジタル版を制作。

Evidence:
- https://www.town.hyogo-taishi.lg.jp/soshikikarasagasu/bunkazaityousa/boujii/7860.html

#### まちづくり出前講座 — MULTI-AGE LEARNING SOURCE

2026の講座一覧に:
- 太子の文化財
- ふるさとの歴史 / ふるさと探検
- 農業
- 防災
- ごみ / リサイクル
等。

小学生・中高生対象講座を複数確認。

Evidence:
- https://www.town.hyogo-taishi.lg.jp/material/files/group/2/kouhoutaishi_r804-2.pdf

Assessment:
First Passで薄かったが、
歴史資産が
「学ぶ」だけでなく
子ども / 高校生によるデジタル制作へ変換されている。

State:
**NOT_SATURATED / HISTORY_DIGITAL_ROUTE_FOUND**

### I. 市川町 — INDUSTRY ACCESS EXISTS, CHILD ACCESS REMAINS LIMITED

#### Ichikawa GOLF Studio — CONSTANT LOCAL INDUSTRY EXPERIENCE

町産ゴルフクラブ約30種を試打可能。
3歳以上入館可能。

Evidence:
- https://www.town.ichikawa.lg.jp/info/1781

#### 藤本技工「侍アイアン」クラフト体験

兵庫県観光公式系で公開。
- 12歳以上
- 工場 / 技術見学
- フィッティング
- ネームプレート制作
- 高額な本格商品体験

Evidence:
- https://www.hyogo-tourism.jp/experience/detail_5266.html

Assessment:
地域産業への一般公開導線は存在。
ただしGROWgleの「子どもが気軽に参加できる機会」としては
価格 / 目的の面でアクセス性が低い。

Therefore:
「ゴルフアイアン産業への接続なし」ではなく、
**CHILD_ACCESS_GAP** と判定する方が正確。

State:
**INDUSTRY_SOURCE_CONFIRMED / CHILD_ACCESS_GAP**

### J. 福崎町 — CULTURE IS STRONG, PUBLIC HANDS-ON GAP REMAINS

2026-10-07:
町内4小学校5・6年生が
妖怪を題材にした芸術鑑賞
「何かようかい～つながるあそび～」へ参加。

妖怪文化を
ダンス / ジャグリング / ダブルダッチ等へ変換。

Evidence:
- https://www.town.fukusaki.hyogo.jp/school/0000000897.html

First Pass:
- 農業
- 茶道
- 歴史遺産
- こども議会
等の学校地域体験を確認済み。

Assessment:
妖怪 / 柳田國男という地域色は学校教育へ強く入っている。
しかし一般家庭が直接申し込める
子ども向け妖怪 / 民俗 hands-on program は今回も強いCURRENT HITを確認できず。

State:
**SCHOOL_CULTURE_RICH / PUBLIC_ACCESS_GAP**

### K. 神河町 — NATURE + COMMUNITY SUPPORT SYSTEM

2026:
- 小1・4「ふるさと冬の自然体験」@峰山高原
- 大河内高原ハイキング
- 姫路日ノ本短期大学 出張オープンカレッジ
を確認。

Evidence:
- https://www.town.kamikawa.hyogo.jp/0000003819.html
- https://www.town.kamikawa.hyogo.jp/0000003921.html

Education system:
- かみかわっこ育て隊（学校支援ボランティア）
- 放課後子ども教室ボランティア
- 2026 中学校部活動地域展開
を教育課が運用。

Evidence:
- https://www.town.kamikawa.hyogo.jp/soshiki/2-22-0-0-0_7.html
- https://www.town.kamikawa.hyogo.jp/soshiki/2-22-0-0-0_1.html

伝統文化親子教室事業も2026募集を実施。

Evidence:
- https://www.town.kamikawa.hyogo.jp/0000001514.html

Assessment:
高原自然だけでなく、
学校支援 / 放課後 / 地域クラブ / 伝統文化のSYSTEM層が存在。

State:
**HIGH_MATURITY / NATURE_COMMUNITY_SYSTEM**

## 36. Hyogo priority block 1 conclusion

### Very high
- 高砂市
- 西脇市

### High maturity
- 播磨町（文化・考古）
- 小野市
- 多可町
- 相生市（ペーロン）
- 赤穂市
- 神河町

### Still high-value selective gaps
- 太子町: history/digital route newly found; more SYSTEM layer possible
- 市川町: industry exists but CHILD_ACCESS gap
- 福崎町: school culture rich but OPEN_PUBLIC hands-on gap

### Important Hyogo pattern

兵庫では、
地域資産そのものは非常に強い。

Second Passの主要課題は:
**「地域資産があるか」ではなく、
その資産に子どもがどの参加経路でアクセスできるか。**

Need to distinguish:
- SCHOOL_ONLY
- FAMILY / OPEN_PUBLIC
- PERMANENT_FACILITY
- HIGH_COST_SPECIALTY
- COMMUNITY_SYSTEM
- YOUTH_CO_CREATION

Next:
兵庫Second Pass block 2:
- 芦屋
- 伊丹
- 宝塚
- 丹波篠山
- 丹波
- 豊岡
- 香美
- 新温泉
- 南あわじ
- 洲本

with emphasis on
arts / airport / sake / stage / manga / ceramics / dinosaurs / storks / bags / fisheries / geo / puppetry.


## 37. Hyogo Second Pass — Priority block 2

Date: 2026-10-09

Target:
- 芦屋市
- 伊丹市
- 宝塚市
- 丹波篠山市
- 丹波市
- 豊岡市
- 香美町
- 新温泉町
- 南あわじ市
- 洲本市

### A. 芦屋市 — CITY-WIDE AFTERSCHOOL SYSTEM / CULTURE HANDS-ON GAP

#### あしやキッズスクエア — CURRENT 2026 SYSTEM SOURCE

2026-09-15更新。
市内在住の小学生なら参加可能。
小学校の教室・校庭を利用し、
- 遊び
- 宿題
- 体験プログラム
を提供。

市内8小学校区でスケジュールを持つ。

Evidence:
- https://www.city.ashiya.lg.jp/sports/kidssquare.html
- https://www.city.ashiya.lg.jp/kyoiku/kyoiku/index.html

#### 美術博物館 — CULTURE SOURCE

2026年度も児童作品展示を継続。
中学生以下は通常観覧無料。
体験学習室を備える。

Evidence:
- https://www.city.ashiya.lg.jp/bijutsu/top.html

Assessment:
First Passでは自然体験が先行したが、
Second Passで市域放課後SYSTEMを確認。

ただし
「芦屋の建築・美術・音楽」→「一般の子どもが手を動かす継続体験」
のCURRENT公開導線は今回も弱い。

State:
**HIGH_SYSTEM_MATURITY / CULTURE_HANDS_ON_GAP**

### B. 伊丹市 — AVIATION ACCESS CONFIRMED

#### 大阪国際空港こども見学ツアー — CURRENT 2026

2026年12月開催。
JALコース:
- グランドスタッフ体験
- 格納庫見学
- 空港施設見学
等。

Evidence:
- https://www.city.itami.lg.jp/SOSIKI/TOSHIKATSURYOKU/KUKOSEISAKU/event_1/48172.html

#### 大阪国際空港体験フライト2026

2026-10-02募集開始。
- 乗務員による航空教室
- 空港クイズ
- J-AIR特別体験フライト

Evidence:
- https://www.city.itami.lg.jp/SOSIKI/TOSHIKATSURYOKU/KUKOSEISAKU/event_1/50367.html

#### 文化継承

2026:
- こども茶道教室
- こどもいけばな体験
を市文化施策として実施。

Evidence:
- https://www.city.itami.lg.jp/SOSIKI/TOSHIKATSURYOKU/BUNKA/bunkadantaishoukai/itamishi_sadou_kyoukai/1579762199889.html
- https://www.city.itami.lg.jp/bunka_sports/2/8/1/14224.html

#### 酒文化

「清酒発祥の地 伊丹」体験プログラムは2026も継続。
ただし試飲を含む大人向け要素が強いため、
子ども向け酒造SOURCEへ自動昇格させない。

Evidence:
- https://www.city.itami.lg.jp/SOSIKI/TOSHIKATSURYOKU/TOSID/46737.html

Assessment:
空港は地域資産→子ども職業体験への接続が明確。
酒文化は「地域資産は強い / CHILD_ACCESS要個別確認」。

State:
**VERY_HIGH_MATURITY / AVIATION_GROWTH_SOURCE**

### C. 宝塚市 — MANGA / ANIMATION PERMANENT HANDS-ON SOURCE

#### 手塚治虫記念館 — CONSTANT CREATIVE SOURCE

館内「アニメ工房」で、
アニメ制作の初歩を体験できる。

Evidence:
- https://www.city.takarazuka.hyogo.jp/tezuka/4000014.html

2026:
- ゾートロープ制作
- ソーマトロープ制作
- アニメ工房
等、親子・子ども向け体験を実施。

Evidence:
- https://www.city.takarazuka.hyogo.jp/tezuka/4000002/4000483.html
- https://www.city.takarazuka.hyogo.jp/1060683/1060708/1028490/1043069/1063689.html

#### 地域歩き × アニメ制作

2026-10-17:
手塚治虫ゆかりの地を巡り、
記念館でアニメ制作に挑戦する親子参加歓迎コースを実施。

Evidence:
- https://www.city.takarazuka.hyogo.jp/1060683/1060708/1062145/1019710.html

Assessment:
First Passで残っていた
「手塚治虫 / 漫画・アニメ → 子ども体験」
の接続は解消。

舞台芸術（宝塚歌劇）側の子どもhands-on導線は別途GAP。

State:
**VERY_HIGH_MATURITY / MANGA_ANIMATION_CONNECTED**

### D. 丹波篠山市 — CRAFT SYSTEM + AFTERSCHOOL

#### 放課後子ども教室 — CURRENT 2026

2026-09-07更新。
篠山・岡野・城東・多紀・西紀・味間の各小学校区で実施。

- 学習
- 遊び
- スポーツ
- 文化活動
- 交流
を地域住民と行う。

Evidence:
- https://www.city.tambasasayama.lg.jp/soshikikarasagasu/bunkazaika/syougaigakusyuukakari/5587.html

#### 創造都市体験学習支援事業 — SYSTEM SOURCE

2026:
市内の学校・団体が、
工芸家 / 芸術家から体験的に学ぶ際の講師謝金等を支援。

Evidence:
- https://www.city.tambasasayama.lg.jp/soshikikarasagasu/shokokankoka/senryaku/18955.html

#### 丹波焼「陶の郷」 — PERMANENT OPEN SOURCE

2026年4月、TAMBA GATEWAY CENTERをリニューアル。
丹波焼を
- 見る
- つくる
- 使う
体験へ接続。

入園料無料化。
陶芸教室は子どもの造形学習にも対応し、
家族・個人で利用可能。

Evidence:
- https://www.city.tambasasayama.lg.jp/gyoseijoho/shichonoheya/shichonikki/kako/2026/4/30586.html
- https://tanbayaki.com/workshop/
- https://tanbayaki.com/

2026には小学生以上対象の
「丹波焼マスターが語る 窯処語り」も継続。

Evidence:
- https://www.city.tambasasayama.lg.jp/kanko_bunka/30687.html

#### 黒豆 / 農業

2026黒豆スクールは現行だが、
対象は農地所有 / 耕作者中心であり、
GROWgle CHILD SOURCEには数えない。

Evidence:
- https://www.city.tambasasayama.lg.jp/soshikikarasagasu/nomiyakoseisakuka/oshirase/30605.html

Assessment:
丹波焼はCHILD ACCESSが非常に明確。
一方、黒豆は地域資産の強さに対し
一般子どもの継続hands-on導線がまだ薄い。

State:
**VERY_HIGH_CRAFT_MATURITY / AGRI_CHILD_ACCESS_GAP**

### E. 丹波市 — DINOSAUR REGIONAL SOURCE UPGRADED

#### たんば恐竜博物館 — PERMANENT STEAM SOURCE

2025-07-12、
旧「丹波竜化石工房ちーたんの館」から
「たんば恐竜博物館」へリニューアル。

Evidence:
- https://www.city.tamba.lg.jp/soshiki/shokokanko/kanko/1-3/12597.html
- https://www.city.tamba.lg.jp/soshiki/furusatotejusokushinka/gyomuannai/10/12/13414.html

市は丹波竜関連を
子育て・教育・文化施策の一部として投資。

Evidence:
- https://www.city.tamba.lg.jp/soshiki/shokokanko/1/1704.html

博物館 / 美術館 / 図書館 / フィールドミュージアム等の
ミュージアム・ライブラリー連携では、
恐竜頭骨パズルや3D標本づくり等の体験型企画実績を確認。

Evidence:
- https://www.city.tamba.lg.jp/soshiki/shakaikyoikubunkazaika/gyomuannai/5/9788.html

2026広報では特別展「丹波と福井の恐竜たち」を確認。

Evidence:
- https://www.city.tamba.lg.jp/soshiki/sogosesakuka/gyomuannai/5/3/2/8nen/13205.html

Assessment:
丹波竜は単なる観光資産ではなく、
常設博物館 + 教育普及 + 体験企画を持つSTEAM SOURCE MASTER。

State:
**VERY_HIGH_MATURITY / DINOSAUR_STEAM_MODEL**

### F. 豊岡市 — NATURE + THEATER EDUCATION MODEL

#### 豊岡こうのとりプラン — CITY-WIDE EDUCATION SYSTEM

2026教育行政:
小3〜中3の「ふるさと教育」で
- コウノトリ
- ジオパーク
- 産業・文化
を共通課題とし、
ゲストティーチャー / 現地体験を実施。

Evidence:
- https://www.city.toyooka.lg.jp/kurashi/kyoikugakko/1014250/index.html

#### 演劇的手法によるコミュニケーション教育

2026:
小6・中1を中心に
演劇的手法を取り入れたワークショップ型授業を継続。

Evidence:
- https://www.city.toyooka.lg.jp/kurashi/kyoikugakko/1014250/1035174.html
- https://www.city.toyooka.lg.jp/kurashi/kyoikugakko/1014249/1001212/1037030.html

#### コウノトリ自然活動支援 — CURRENT 2026

地域生きもの調査への専門講師派遣を実施。
コウノトリ / 生物多様性をテーマにした
自然環境体験学習への助成も2026継続。

Evidence:
- https://www.city.toyooka.lg.jp/kurashi/gomikankyo/1019254/1017138.html
- https://www.city.toyooka.lg.jp/kurashi/gomikankyo/1019254/1005015.html

Assessment:
豊岡では自然と芸術が別カテゴリではなく、
「ふるさと教育 + 演劇的学び」として教育SYSTEMへ入っている。

かばん産業の一般子どもhands-onは今回CURRENT強HITを確認できず。

State:
**MODEL_REGION / NATURE_THEATER_EDUCATION**

### G. 香美町 — MARINE / GEO PUBLIC ACCESS CONFIRMED

#### 山陰海岸ジオパーク体験クルージング — CURRENT 2026

2026-08-01。
対象:
兵庫県在住、小4以上（小学生は保護者同伴）。

内容:
- 香住高校実習船「但州丸」
- 香住海岸 / 鎧の袖 / 百層崖等を船上から観察
- ちくわ作り体験（希望者）

主催:
- 兵庫県立香住高校
- 兵庫県但馬県民局
- 香美町立ジオパークと海の文化館
- 山陰海岸ジオパーク推進協議会

Evidence:
- https://web.pref.hyogo.lg.jp/tjk04/press/20260601.html

Assessment:
First Passで不足していた
海 / 漁業 / ジオ → CHILD OPEN PUBLIC
の接続を明確に確認。

高校実習船が子どもの学びへ転用されている点も重要。

但馬牛については家族向け観光モデルは存在するが、
CURRENTの低負担OPEN CHILD PROGRAMは追加確認余地あり。

State:
**HIGH_MATURITY / MARINE_GEO_CONNECTED**

### H. 新温泉町 — REGIONAL ASSETS FULLY CONNECTED

#### 但馬牧場公園 — PERMANENT NATURE / WORKS SOURCE

入園・駐車無料。
- 但馬牛
- 羊
- 山羊
- ウサギ
- 但馬牛ブラッシング
- 飼育体験
- 動物ふれあい
- 食品加工
- 年間50回以上のイベント

Evidence:
- https://www.tajimabokujyo.jp/?page_id=10
- https://www.tajimabokujyo.jp/?page_id=77

#### 山陰海岸ジオパークガイド養成講座 — CURRENT 2026

2026:
町外参加可。
1講座のみ参加可。
ジオパークについて学ぶ公開講座。
年齢下限は今回取得した一次情報では明示されないため、
CHILD OPENとしては自動判定しない。

Evidence:
- https://www.town.shinonsen.hyogo.jp/page/index.php?detail_mode=guide&mode=detail&page_id=aa6f506ef25a52466632d59aed1a9226

#### マリンスポーツ体験 — PUBLIC/GROUP SOURCE

夏季:
- カヌー
- SUP
- バナナボート
等。
教育委員会生涯教育課が受付。

Evidence:
- https://www.town.shinonsen.hyogo.jp/page/?mode=detail&page_id=73efbb1a3da788cfaaf9536561a8dc82

#### 浜坂漁業協同組合 — EDUCATIONAL FISHERY SOURCE

自然学校 / 校外学習向けに:
- 魚 / 海の講習
- 魚を触る
- 調理
- 食べる
をセット化。

Evidence:
- https://hamasaka.gr.jp/05event/01ryori.html
- https://hamasaka.gr.jp/

Assessment:
First PassのBACKLOGだった
- 但馬牛
- 海
- 漁業
- ジオ
が実際の体験SOURCEへ接続。

State:
**VERY_HIGH_MATURITY / REGIONAL_ASSET_CONNECTED**

### I. 南あわじ市 — TRADITIONAL CULTURE + INDUSTRY HANDS-ON

#### 淡路人形浄瑠璃 — CHILD CULTURE PIPELINE

2026:
子どもたちの淡路人形浄瑠璃絵画展。
142名 / 143点応募。

優秀作品は
淡路人形浄瑠璃後継者団体交流発表会で表彰。

Evidence:
- https://www.city.minamiawaji.hyogo.jp/soshiki/jyoururi/tenji.html

資料館では
- 木偶づくり講座
- 絵画サークル
を運営。

Evidence:
- https://www.city.minamiawaji.hyogo.jp/soshiki/jyoururi/ningyo.html

学校向けには、
兵庫県内小学校が淡路人形座で鑑賞・体験するための
バス費用補助制度も存在。

Evidence:
- https://www.city.minamiawaji.hyogo.jp/soshiki/taiiku/awaji-ningyo-experience1.html

一般向けには、
淡路人形座で
太夫 / 三味線 / 人形遣いの三業体験付きプログラムあり。
ただし追加料金が高いため、
HIGH_COST_SPECIALTYとして分類。

Evidence:
- https://www.city.minamiawaji.hyogo.jp/soshiki/shoukou/hyogo-fieldpavilion.html

#### 漁業体験 — OPEN REGIONAL INDUSTRY SOURCE

市内のベテラン漁師と漁船に乗り、
実際の水揚げ作業を体験する漁業体験プランを公開。

Evidence:
- https://www.city.minamiawaji.hyogo.jp/soshiki/suisan/taiken.html

Existing:
- 全15校区アフタースクール
- 子ども映画祭
- うずしお科学館
- 農 / 酪農体験

Assessment:
農漁業・人形浄瑠璃・映像・地域教育が複数経路で子どもへ接続。

State:
**MODEL_REGION / CULTURE_INDUSTRY_EDUCATION**

### J. 洲本市 — CAREER GATEWAY CURRENT / AGRICULTURE OPEN GAP

#### すもとオープンファクトリープラス 2026 — CURRENT

2026-11-15「いとなみマルシェ」。
中高生を明確な主要対象に含む。

- 農業
- 建設
- ガス
- 情報通信
- 金融
- 飲食
- 教育
- 福祉
- 公務
等の地域産業を
ワークショップ / 展示 / 物販で体験。

Evidence:
- https://www.city.sumoto.lg.jp/soshiki/7/38193.html

「地域の若者に、将来淡路島へ帰る選択肢を届ける」
ことを明記。

#### トライやる・ウィーク — INDUSTRY NETWORK

2026-05-18〜22。
多数の地域事業所が中学生を受入。

農林水産、動物、医療、ホテル、製造、行政等へ広く接続。

Evidence:
- https://www.city.sumoto.lg.jp/soshiki/33/15571.html

Assessment:
洲本の強みは
「地域産業を中高生へ見せるGateway」。

農業 / 海の一般家庭向けhands-onは、
市公式CURRENT情報からはまだ強く抽出できていない。

State:
**VERY_HIGH_CAREER_MATURITY / FAMILY_INDUSTRY_ACCESS_GAP**

## 38. Hyogo priority block 2 conclusion

### Model / very high
- 伊丹市: AVIATION_GROWTH_SOURCE
- 宝塚市: MANGA_ANIMATION_CONNECTED
- 丹波篠山市: CRAFT_SYSTEM
- 丹波市: DINOSAUR_STEAM_MODEL
- 豊岡市: NATURE_THEATER_EDUCATION
- 新温泉町: REGIONAL_ASSET_CONNECTED
- 南あわじ市: CULTURE_INDUSTRY_EDUCATION
- 洲本市: CAREER_GATEWAY

### High / selective
- 芦屋市: SYSTEM成熟、文化hands-onはGAP
- 香美町: 海・ジオ接続済み、但馬牛child accessは追加余地

## 39. Hyogo Second Pass emerging rule

兵庫のSecond Passでは、
「地域資産の存在」だけでは評価不足。

Need to preserve:
1. CHILD_ACCESS
2. ACCESS_MODE
   - OPEN_PUBLIC
   - SCHOOL_ONLY
   - GROUP
   - PERMANENT
   - HIGH_COST_SPECIALTY
3. LOCAL_ASSET_TO_EXPERIENCE
4. YOUTH_AS_PROVIDER / CO_CREATOR
5. CROSS_AGE_ROUTE

Examples:
- 丹波焼: PERMANENT + OPEN + SCHOOL
- 人形浄瑠璃: SCHOOL_SUPPORT + OPEN_HIGH_COST + CHILD_CREATION
- ペーロン: FAMILY + SCHOOL + HIGH
- ゴルフアイアン: INDUSTRY source exists but CHILD_ACCESS low
- 新温泉: multiple assets all connect to actual experience

Next:
兵庫First Passで重点指定されていないが
県全体のSYSTEM比較上必要な
- 神戸
- 尼崎
- 西宮
- 川西
- 三田
- 猪名川
- 加古川
- 明石
- 稲美
- 三木
- 加東
- 加西
- 上郡
- 佐用
- 宍粟
- 淡路
- 養父
- 朝来
等を
「全件再探索」ではなく成熟度判定中心で補完し、
兵庫県Second Pass closeoutへ進む。


## 40. Hyogo Second Pass closeout

Detailed checkpoint:
- `projects/GROWgle/HYOGO/CHECKPOINT_HYOGO_SECOND_PASS_2026-10-09.md`

State:
**HYOGO_SECOND_PASS_COMPLETE_SELECTIVE**

41市町についてFirst Pass後の重点Second Pass / 成熟度判定を完了。

兵庫で確立した追加原則:
**地域資産の存在ではなく、CHILD_ACCESSを評価する。**

Publication Gateも代表候補へ試験適用し、
SCHOOL_ONLY / HIGH_COST_SPECIALTY等をResearch Layerへ分離する運用が妥当と確認。

Next:
大阪Second Pass。


## Hayashima recovery pass — 2026-10-21

Dashboard / prior scan showed Hayashima with zero captured items.
Targeted Second Pass confirmed this was a research-gap, not an activity-gap.

Dedicated research:
`projects/GROWgle/OKAYAMA/HAYASHIMA_SECOND_PASS_2026-10-21.md`

Key correction:
- `HAYASHIMA = ZERO_DATA_GAP_CORRECTED / NOT_EMPTY`
- multiple current OPEN_PUBLIC activities
- recurring child PROGRAM / SYSTEM sources
- strong PARTICIPATE -> CONTRIBUTE youth growth route
- local IGUSA / hanagoza heritage experience
- current school-only digital / inclusion activity
- comprehensive regional club / sports-transition system

Current status:
`HAYASHIMA_SECOND_PASS = ACTIVE / STRONGLY_IMPROVED / NOT_SATURATED`

Do not treat the town event-index alone as sufficient coverage.


## Coverage-gap priority pivot — 2026-10-21

Second Pass regional order is no longer primarily sequential.

Current rollback / policy checkpoint:
`projects/GROWgle/CHECKPOINT_COVERAGE_GAP_PRIORITY_2026-10-21.md`

Priority:
`ZERO -> THIN -> UNEVEN -> NEAR_SATURATED`

Reason:
Hayashima showed that apparent zero coverage can be caused by fragmented sources and unresolved WATCH candidates rather than actual absence of opportunities.

This changes queue priority, not research depth or classification rules.

Next:
build a coverage-gap queue from the existing 12-prefecture corpus and recover the thinnest municipalities first.


## 41. Osaka Second Pass closeout

Detailed checkpoint:
- `projects/GROWgle/OSAKA/CHECKPOINT_OSAKA_SECOND_PASS_2026-10-14.md`
- `projects/GROWgle/OSAKA/CHECKPOINT_OSAKA_SECOND_PASS_PROGRESS_2026-10-14.md`

State:
**OSAKA_SECOND_PASS_COMPLETE_SELECTIVE**

Key findings:
- event countではなくPUBLIC Gatewayを優先
- industry / university / heritage / marineをREGIONAL_NETWORKで管理
- high-value / high-barrier activitiesはRESEARCH_ONLY
- KIX / 泉州OF / 古墳ネットワーク等は自治体境界を越えて保持
- Publication Gateが大都市圏でも有効

Next:
**Kyoto Second Pass**


## 42. Kyoto Second Pass started

Checkpoint:
- `projects/GROWgle/KYOTO/CHECKPOINT_KYOTO_SECOND_PASS_2026-12-23.md`

Initial focus:
- 京都市 traditional craft public access
- 宇治 / 宇治田原 / 和束 tea experience access
- 精華 / けいはんな research-city gateway

Key Kyoto rule:
**観光商品と子どもの通常掲載価値を分離する。**

State:
**KYOTO_SECOND_PASS_ACTIVE**
