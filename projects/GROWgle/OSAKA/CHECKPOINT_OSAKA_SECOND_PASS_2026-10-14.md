# GROWgle — Osaka Second Pass Checkpoint

Date: 2026-10-14
State: OSAKA_SECOND_PASS_ACTIVE

## Method

大阪府First Pass完了後の差分探索。

大阪ではイベント総数が多いため、以下を優先:
- SOURCE MASTER
- REGIONAL_NETWORK / INDUSTRIAL_CLUSTER
- UNIVERSITY_SOURCE
- CHILD_ACCESS
- PUBLICATION_SCORING
- CURRENT 2026 verification

公開面は `projects/GROWgle/PUBLICATION_SCORING.md` を適用。

---

## 1. 豊中市 — AVIATION + OPEN FACTORY

### 大阪国際空港こども見学ツアー — CURRENT 2026

2026-10-09更新。
対象:
豊中・池田・伊丹・川西・吹田・宝塚・箕面在住の小3〜中3。

- ANA格納庫
- 空港車両
- 運航便見送り
- 空港仕事教室
- 折り紙飛行機
- JALグランドスタッフ体験
- 格納庫 / 整備中航空機見学

無料。
一般家庭が直接申込可能。

Official:
https://www.city.toyonaka.osaka.jp/machi/kukou/kukou_topics/kodomokengaku.html

Publication:
ACCESS_GATE: PASS
ACCESS_MODE: AREA_ONLY_DIRECT
PUBLIC_STATUS: PUBLIC_LIST_PRIORITY

### とよなかオープンファクトリー2026

JAL大阪空港支店を含む企業が子ども向け工場・仕事体験を実施。
JALでは小1〜6を対象に格納庫見学 / グランドスタッフ体験。

Official:
https://www.city.toyonaka.osaka.jp/machi/sangyoushinkou/eventcampaign/openfactory2026.html

Assessment:
空港は単なる都市インフラではなく、
**航空・仕事・地域企業を一般家庭へ開くSOURCE**として確立。

State:
VERY_HIGH_MATURITY / AVIATION_WORKS_GATEWAY

---

## 2. 摂津市 — KIDS OPEN FACTORY

### せっつキッズファクトリー

市・企業・金融機関・商工会等が連携するオープンファクトリー。

目的を明示:
- 小中学生中心
- ものづくり現場を見る
- 職業を知る
- 将来の選択肢を広げる

複数企業が工場を開放。

Official:
https://www.city.settsu.osaka.jp/soshiki/seikatukannkyou/sangyoushinkouka/shoukougyou/OP/24608.html

Publication:
ACCESS_GATE: PASS when public recruitment active
PUBLIC_STATUS: PUBLIC_LIST_PRIORITY

Assessment:
First Passの「製造・物流」仮説から、
**子ども向け産業公開Gateway**へ昇格。

State:
VERY_HIGH_MATURITY / INDUSTRIAL_OPEN_FACTORY

---

## 3. 守口市 — HIGH-SCHOOL / YOUTH INDUSTRIAL ROUTE

### もりクルート事業 — CURRENT 2026

2026年度:
- ものづくり企業職場見学ツアー
- インターンシップ
- 高校等への出前授業

高校生・大学生・若者を中心に、
市内ものづくり企業を知る機会を提供。

実施期間:
2026-07-21〜2027-03-26。

Official:
https://www.city.moriguchi.osaka.jp/kakukanoannai/shiminseikatsubu/chiikishinkoka/sangyoshinkokigyoshien/jigyousyasien/3357.html

Publication:
- 高校生個人等が直接申込可能な職場見学 / internship:
  ACCESS_GATE: CONDITIONAL
  PUBLIC_STATUS: WATCH_PUBLIC
- 学校単位出前授業:
  ACCESS_GATE: FAIL
  PUBLIC_STATUS: RESEARCH_ONLY

Assessment:
小学生向けではなく、
**高校生以降の地域産業キャリア導線**として価値が高い。

State:
HIGH_MATURITY / YOUTH_INDUSTRIAL_CAREER

---

## 4. 池田市 — AUTOMOTIVE SOURCE WITH CLEAR PUBLIC / PAID SPLIT

### ダイハツ ヒューモビリティワールド — PERMANENT PUBLIC SOURCE

毎週土曜、一般見学。
- 無料
- 事前予約不要（10名以上除く）
- 子どもから大人まで
- 軽自動車の歴史 / 仕組み
- 体験型展示

Official:
https://www.daihatsu.com/jp/facilities/hw/guide/
https://www.daihatsu.com/jp/facilities/hw/

Publication:
ACCESS_GATE: PASS
ACCESS_MODE: PERMANENT_FACILITY
PUBLIC_STATUS: PUBLIC_LIST_PRIORITY

### 小学校社会科見学 / ものづくり体験

小学5年生向け学校団体見学は教育価値が高いが、
一般家庭から直接申込不可。

Publication:
ACCESS_GATE: FAIL
PUBLIC_STATUS: RESEARCH_ONLY

### ダイハツ工場見学ツアー ふるさと納税返礼品

2026:
- コペン生産工程
- 非公開車両
- 小学生以下1名無料同伴可
- 寄附額50,000円

Official:
https://www.city.ikeda.osaka.jp/furusatoikeda/oshirase/20076.html

Publication:
ACCESS_GATE: FAIL
FEE_LEVEL: HIGH
PUBLIC_STATUS: RESEARCH_ONLY
SPONSORED_ELIGIBLE: YES

Assessment:
新しいPublic Gateが明確に機能する好例。
**無料の一般見学は掲載、高額特別ツアーは通常掲載しない。**

State:
VERY_HIGH_MATURITY / AUTOMOTIVE_ACCESS_SPLIT

---

## 5. 箕面市 — FOREST SYSTEM + PUBLIC NATURE ACCESS

### オルタナの森・Minoh

青少年の自然体験・野外活動を支える制度・施設。
市内青少年団体等の利用を優先するSYSTEM SOURCE。

Official:
https://www.city.minoh.lg.jp/seishonen/kyougaku/kyougaku.html

Publication:
団体利用部分は RESEARCH_ONLY。
一般家庭向け公開企画のみ個別にPUBLIC判定。

### 箕面公園 / 昆虫資産

箕面は「日本三大昆虫生息地」と紹介される地域資産を持ち、
箕面公園昆虫館等へ接続。

Official:
https://www.city.minoh.lg.jp/sisetu/insects.html

### 滝道週末ウォーキング

毎週土曜日。
事前申込不要。
小学生以下は保護者同伴。

Official:
https://www.city.minoh.lg.jp/kenkou/syuumatsu-walking.html

Publication:
ACCESS_GATE: PASS
PUBLIC_STATUS: PUBLIC_LIST
ただし学習深度は低〜中。

### こもれび・ひろば — CURRENT 2026

2026-08〜2027-03、
小中学生の放課後居場所を西南図書館で運用。

Official:
https://www.city.minoh.lg.jp/library/seinan/komorebi.html

Assessment:
箕面は森林・昆虫資産が強いが、
GROWgle公開面では「体験プログラム」と「単なる自然利用」を区別する。

State:
HIGH_MATURITY / FOREST_SYSTEM / HANDS_ON_SELECTIVE

---

## 6. 吹田市 — UNIVERSITY + ENVIRONMENT + CITY EVENT

### 大阪大学女子学生とワクワク科学教室 — CURRENT 2026

小4〜6＋保護者。
理工系女子学生と実験、研究・進路の話。

Official:
https://www.city.suita.osaka.jp/kurashi/1018573/1018587/1018588/kagaku2026.html

Publication:
ACCESS_GATE: PASS / girls prioritized
PUBLIC_STATUS: PUBLIC_LIST_PRIORITY

### くるくるキッズ環境スクール / 紙すき等

くるくるプラザで、
施設見学・工房体験・自然観察等。

Official:
https://www.city.suita.osaka.jp/shisei/1018880/1018881/1041420/1043984/1043994.html

Publication:
個別企画ごとに PASS / PUBLIC_LIST。

### 北摂未来ライオンズフェス — CURRENT 2026

2026-11-01。
子どもの仕事体験等を実施。

Official:
https://www.city.suita.osaka.jp/shisei/1018880/1018881/1041420/1045597/1045606.html

Assessment:
吹田は
**大学 / 環境施設 / 万博公園 / 市民・企業イベント**
が複数SOURCEとして並立。

State:
VERY_HIGH_MATURITY / UNIVERSITY_ENVIRONMENT_NETWORK

---

## 7. 四條畷市 — NATURE ASSET STRONG, CHILD PROGRAM WEAK

### むろいけ園地 / 森の宝島

常設の自然・アスレチック資産。
家族利用可能。

Official:
https://www.city.shijonawate.lg.jp/site/miryoku/5589.html

2026 CURRENT検索では、
GROWgle小中高向けの強いhands-on企画より、
乳幼児・成人向け自然イベントが多くHIT。

Assessment:
地域資産は強い。
しかし
**地域資産 → 小中高向けCURRENTプログラム**
の接続が相対的に弱い。

State:
NOT_SATURATED / CHILD_PROGRAM_GAP

Publication:
常設施設はPUBLIC_LIST候補だが、
「学び・体験」価値の高い企画は別途監視。

---

## 8. 泉佐野市 — AVIATION VALUE HIGH, CURRENT PUBLIC COST GAP

### 市民参加型航空業界特別体験ツアー — 2026

小1〜高3＋保護者。
航空業界を学ぶ2日間。

ただし:
- 泉佐野市民限定
- 1組2人
- 旅行代金1人35,000円
- 東京で実施

Official:
https://www.city.izumisano.lg.jp/kakuka/koushitsu/seisaku/menu/13200.html

Publication:
ACCESS_GATE: FAIL
FEE_LEVEL: HIGH
PUBLIC_STATUS: RESEARCH_ONLY
SPONSORED_ELIGIBLE: YES

Assessment:
航空都市としての教育意図は強いが、
この企画自体はGROWgle通常掲載に向かない。

State:
HIGH_ASSET_VALUE / LOW_PUBLIC_ACCESS_FOR_CURRENT_FLAGSHIP

Next:
関空現地で低負担・直接申込可能な子ども航空 / 物流体験を優先探索。

---

## 9. 岸和田市 — NATURAL HISTORY PUBLIC SOURCE MASTER

### きしわだ自然資料館 — CURRENT 2026

年間を通じて子ども向けhands-onを継続。

Examples:
- 恐竜教室
- 古生物
- 鉱物
- 化石クリーニング
- チリメンモンスター
- 海藻
- 地学
- 干潟観察
- 生きもの観察

多くが:
- 小学生以上
- 低料金
- 一般家庭が直接申込
- 当日参加回あり

Official:
https://www.city.kishiwada.lg.jp/site/shizenshi/
https://www.city.kishiwada.lg.jp/site/shizenshi/mini202610.html

Publication:
ACCESS_GATE: PASS
PUBLIC_STATUS: PUBLIC_LIST_PRIORITY

### だんじり

2026祭礼CURRENTは確認。
一方、一般家庭の子どもが「体験者」として参加できる公式hands-on導線は今回未確定。

Official:
https://www.city.kishiwada.lg.jp/site/danjiri/

Assessment:
岸和田のPUBLIC価値は現時点では
だんじりより**自然資料館の継続型体験**が高い。

State:
VERY_HIGH_NATURE_STEAM / DANJIRI_CHILD_ACCESS_GAP

---

## 10. 和泉市 — FOREST / AGRICULTURE + ARCHAEOLOGY

### 親子森林環境学習・木工体験＆収穫体験 — CURRENT 2026

2026-10-23申込締切。
- 親子
- 森林環境学習
- 和泉市内産木材の木工
- 収穫体験

Official:
https://www.city.osaka-izumi.lg.jp/kakukano/sangyoubu/sangyosinkositu/nourin/osirase/22506.html

Publication:
ACCESS_GATE: PASS
PUBLIC_STATUS: PUBLIC_LIST_PRIORITY

### 大阪府立弥生文化博物館

体験学習を継続。
- 弥生時代の衣・食・住
- 夏休み体験
- 考古学系企画
等。

2026は一部常設展示室改修中だが、企画・体験は継続。

Official:
https://yayoi-bunka.com/
https://yayoi-bunka.com/event_category/active_learning/

Publication:
ACCESS_GATE: PASS for open programs
PUBLIC_STATUS: PUBLIC_LIST

Assessment:
和泉は
**森林・農業・木工 + 弥生文化**
という公開体験軸が明確。

State:
HIGH_MATURITY / FOREST_AGRI_ARCHAEOLOGY

---

## 11. 熊取町 — UNIVERSITY NETWORK CONFIRMED

町内4大学等との連携を2026年度も体系化:
- 大阪観光大学
- 大阪体育大学
- 京都大学複合原子力科学研究所
- 関西医療大学

Official:
https://www.town.kumatori.lg.jp/soshiki/kikaku_keiei/seisakukikaku/gyomu/kyodo_community/university/1817.html

公開講座には、
大阪体育大学の小学生向け多種スポーツ活動
「キッズボーシャーズ」等を確認。

Official:
https://www.town.kumatori.lg.jp/soshiki/kikaku_keiei/seisakukikaku/gyomu/kyodo_community/university/kumatori4daigakukoukaikouza/15315.html

Assessment:
First Passの昆虫に加え、
**大学ネットワークそのものがSOURCE MASTER**。

State:
HIGH_MATURITY / UNIVERSITY_CLUSTER

---

## Block conclusion

### PUBLIC_LIST_PRIORITY級
- 豊中: 大阪国際空港こども見学
- 摂津: せっつキッズファクトリー
- 池田: ヒューモビリティワールド
- 吹田: 大阪大学連携科学
- 岸和田: 自然資料館
- 和泉: 森林・木工・収穫体験

### PUBLIC_LIST / useful
- 箕面: 自然・昆虫・放課後SOURCE
- 熊取: 大学連携公開講座

### RESEARCH_ONLY代表
- 池田: 5万円ふるさと納税工場見学
- 泉佐野: 1人35,000円航空業界ツアー
- 学校単位の工場 / 出前授業

## Key Osaka finding

大阪Second Passでは
**「高価値だが高障壁」な産業体験が比較的多い。**

新しいPublication Gateにより、
Research価値とPublic価値を分離する必要性が兵庫以上に高い。

また、
豊中・摂津・門真・東大阪・八尾・柏原等では
企業公開 / 工場公開が地域横断で形成されている。

Future data model:
- INDUSTRIAL_CLUSTER
- PUBLIC_ACCESS_FACTORY
- SCHOOL_INDUSTRY_NETWORK
を分離して持つ価値が高い。

## Next

Priority next block:
- 高石: 臨海工業 / 防災
- 貝塚: 工芸 / 海山
- 泉南 / 阪南 / 田尻: 海 / 漁業 / 空港圏
- 忠岡: 毛布 / 繊維
- 松原: ものづくり
- 藤井寺 / 羽曳野: 古市古墳群
- 大阪狭山 / 河南: 博物館 / 古墳 / 地域文化


---

## 12. 貝塚市 — NATURE + CHEMISTRY + LOCAL INDUSTRY

### 自然遊学館 — CURRENT 2026 SOURCE MASTER

2026年度年間行事を公開。
市内外問わず参加可能な自然体験活動を継続。

Official:
https://www.city.kaizuka.lg.jp/shizen/gyoji/index.html

Publication:
ACCESS_GATE: PASS
PUBLIC_STATUS: PUBLIC_LIST_PRIORITY

### 子ども博士育成講座「中学生化学講座」

2026:
- 原子 / 分子
- 酸 / アルカリ
- 染色工場見学
- 染物体験
- 浄水場等
を連続講座として体験。

Official:
https://www.city.kaizuka.lg.jp/kakuka/kyoiku/seishonencenter/menu/kouzaannnai/chemistry.html

Assessment:
「海・自然」だけでなく、
**科学 → 地場染色 / 水インフラ**
へ接続する成長ルートが強い。

State:
VERY_HIGH_MATURITY / NATURE_CHEMISTRY_INDUSTRY

---

## 13. 阪南市 — MARINE PUBLIC EXPERIENCE MODEL

### すだて遊び体験 — CURRENT 2026

西鳥取漁港。
- 魚介を捕る
- 海に入る
- 捕った魚を持ち帰る
- 4歳〜小学生4,500円
- 一般家庭が直接予約

Official:
https://www.city.hannan.lg.jp/kakuka/mirai/mkatsu/spot/6493.html

Publication:
ACCESS_GATE: CONDITIONAL
FEE_LEVEL: MODERATE
PUBLIC_STATUS: PUBLIC_LIST
Reason:
料金はやや高いが、地域固有性と体験深度が非常に高い。

### 潮干狩り — CURRENT 2026

個人 / 家族は予約不要。
小人900円。

Official:
https://www.city.hannan.lg.jp/kakuka/mirai/mkatsu/spot/9575.html

Publication:
ACCESS_GATE: PASS
PUBLIC_STATUS: PUBLIC_LIST

Assessment:
阪南は
**大阪湾・漁港・浅海環境が一般家庭の実体験へ直接接続**。

State:
VERY_HIGH_MARINE_ACCESS

---

## 14. 泉南市 — FAMILY MARINE / EXPERIENCE EVENT

### SENNAN BEACH FEST 2026

2026-07-20。
- 移動水族館
- 海の生き物
- ワークショップ
- 水遊び
等。
入場無料、一部有料。

Official:
https://www.city.sennan.lg.jp/kakuka/seichousenryaku/promotion/ibenntozyouhou/event_info_2026/12500.html

### せんなん！海の生き物大集合！

2026-03:
- 魚を見て触る
- ワークショップ
- 飼育員体験
- 泉南海域の生き物

Official:
https://www.city.sennan.lg.jp/kakuka/seichousenryaku/promotion/ibenntozyouhou/ibentojyouhou2025/11962.html

Publication:
ACCESS_GATE: PASS
PUBLIC_STATUS: PUBLIC_LIST

Assessment:
海水浴場単体ではGROWgle価値は低いが、
**海の生物 / 飼育 / hands-onイベント**は掲載価値あり。

State:
HIGH_MATURITY / MARINE_EVENT_SOURCE

---

## 15. 高石市 — INDUSTRY EXPERIENCE FOUND, CONTINUITY WATCH

### 高石工業 SGW / ゴム製造体験

小学生や家族へ体験を広げるプロジェクト。
- ゴムの特徴
- 製造工程
- 簡易成形機操作
- 手作りゴム製品

通常コースは1グループ5名まで7,000円。

Company source:
https://takaishi-ind.co.jp/sgw/project/

Publication:
ACCESS_GATE: CONDITIONAL
FEE_LEVEL: MODERATE
PUBLIC_STATUS: WATCH_PUBLIC

### 街パビOSAKA オープンファクトリー 2026

2026-03:
高石工業大阪本社工場で体験型工場見学。
参加費1,000円。

Company source:
https://takaishi-ind.co.jp/2026/02/19/1348/

Publication:
ACCESS_GATE: PASS when open recruitment
PUBLIC_STATUS: PUBLIC_LIST

Assessment:
First Passの「臨海工業・工場」GAPを部分解消。
ただし高石市全体を代表するPUBLIC Gatewayとしての継続性はまだ要監視。

State:
MATURING / INDUSTRY_PUBLIC_ACCESS_FOUND

---

## 16. 藤井寺市・羽曳野市 — WORLD HERITAGE REGIONAL NETWORK

### 古墳にこーふんツアー — 2026

藤井寺 / 羽曳野が連携。
子ども向け:
- はにわラリー
- 本物の埴輪展示
- 古墳・生きもの
- ワークショップ
等。

Official evidence:
https://www.city.fujiidera.lg.jp/material/files/group/25/r8m5_allpageassyuku.pdf
https://www.city.habikino.lg.jp/soshiki/shichou/hisho/sichou/sichoukatsudouhoukoku/reiwa8/17619.html

### もずふる体感フェス / DIGITAL STAMP 2026

大阪府・堺・羽曳野・藤井寺の広域NETWORK。
2026:
- VR
- 古墳群周遊
- 子どもから大人まで楽しめる体験
- デジタルスタンプ

Official:
https://www.pref.osaka.lg.jp/hodo/fumin/o070080/prs_51244.html
https://www.city.sakai.lg.jp/kanko/rekishi/sei/samazama_torikumi/r08/stamp2026.html

Publication:
ACCESS_GATE: PASS
PUBLIC_STATUS: PUBLIC_LIST_PRIORITY

Assessment:
古市古墳群は単独自治体ではなく、
**REGIONAL_NETWORKとして扱うべき代表例**。

State:
MODEL_REGIONAL_NETWORK / WORLD_HERITAGE_ACCESS

---

## 17. 河南町 — ARCHAEOLOGY PERMANENT SOURCE

### 大阪府立近つ飛鳥博物館 — CURRENT 2026

2026:
- こどもファーストデイ
- 夏休みこども工作室
- バックヤードツアー
- 勾玉づくり
- kid's考古学新聞
- 自然観察
等。

Official:
https://chikatsu-asuka.jp/news_category/events/

中学生以下無料。

Publication:
ACCESS_GATE: PASS
ACCESS_MODE: PERMANENT_FACILITY
PUBLIC_STATUS: PUBLIC_LIST_PRIORITY

Assessment:
河南町はイベント件数ではなく、
**古墳・考古学に特化した全国級の常設SOURCE**を持つ。

State:
VERY_HIGH_MATURITY / ARCHAEOLOGY_SOURCE_MASTER

---

## 18. 大阪狭山市 — MUSEUM SOURCE REOPENED

### 狭山池博物館 / 郷土資料館

大阪府立狭山池博物館は2026-09-01再開館。
大阪狭山市立郷土資料館と接続。

Official:
https://www.city.osakasayama.osaka.jp/sosiki/kyouikubu/shougaigakushuu/1_3/8592.html

Assessment:
公共文化施設SOURCEは復活。
ただし今回の差分では、
小中高向けCURRENT hands-on企画の強い公開例までは確定せず。

State:
SOURCE_REOPENED / PUBLIC_PROGRAM_WATCH

---

## 19. 田尻町 — AIRPORT VIEW ASSET, CHILD EXPERIENCE GAP

2026 current:
関西空港を眺めるマーブルビーチ等の一般利用は確認。

Official:
https://www.town.tajiri.osaka.jp/kenko_fukushi_kosodate/iryo_kenko/kenkozukuri/5037.html

しかし、
小中高向けの
- 空港
- 漁業
- 物流
hands-on program は今回のCURRENT差分で強HITなし。

State:
NOT_SATURATED / CHILD_WORKS_GAP

Publication:
景観 / ウォーキング単独はGROWgle本体優先度低。

---

## 20. 忠岡町 — TEXTILE IDENTITY / PUBLIC CHILD GAP

地域資産:
毛布 / 繊維。

2026の小中高向け一般家庭hands-onを今回の差分探索で強く確認できず。

State:
NOT_SATURATED / TEXTILE_CHILD_ACCESS_GAP

Do not:
地域資産があるだけでPUBLIC掲載しない。

---

## 21. Osaka South block conclusion

### PUBLIC_LIST_PRIORITY
- 貝塚 自然遊学館 / 子ども博士
- 河南 近つ飛鳥博物館
- 藤井寺・羽曳野・堺 古墳REGIONAL_NETWORK

### PUBLIC_LIST
- 阪南 海・漁業体験
- 泉南 海の生き物体験
- 高石 オープンファクトリー（開催時）

### WATCH / GAP
- 大阪狭山
- 田尻
- 忠岡

## Osaka-specific Publication finding

大阪では、
**大都市のイベント量より「地域資産を一般家庭に開くGateway」の有無が重要。**

Examples:
- Industry gateway: 豊中 / 摂津 / 門真 / 東大阪 / 八尾 / 柏原 / 高石
- Science/nature gateway: 岸和田 / 貝塚 / 熊取
- Heritage gateway: 堺 / 藤井寺 / 羽曳野 / 河南
- Marine gateway: 阪南 / 泉南

このGateway単位でPUBLIC候補を管理すると、
大量イベントのノイズを避けながらGROWgleの価値を維持できる。


---

## 22. 泉佐野 / KIX — PUBLIC AVIATION GATEWAY CONFIRMED

### KIXわくわく環境探検隊 親子環境ツアー2026

2026-08-17 / 19。

対象:
- 小学4〜6年生
- 保護者同伴
- 各日25組
- 一般家庭から直接応募
- 参加費無料

内容:
- 水素燃料電池バス体験乗車
- 空港環境関連施設
- 航空機運航時の環境対策
- 通常立入不可エリアを含む施設見学

Official:
https://www.kansai-airport.or.jp/event/2026oyakokankyotour
https://www.kansai-airports.co.jp/news/j-260717-pressrelease-kixenvironmentaltour2026/

Classification:
- ELEMENTARY_HIGH / FAMILY
- AVIATION / ENVIRONMENT / INFRASTRUCTURE
- OPEN_APPLICATION / LOTTERY
- FREE

Publication:
ACCESS_GATE: PASS
PUBLIC_STATUS: PUBLIC_LIST_PRIORITY

Assessment:
泉佐野 / KIXは、高額特別企画だけではなく
**無料・直接応募型の子ども航空学習Gateway**を持つ。

既確認の1人35,000円航空業界特別体験ツアーは引き続き:
RESEARCH_ONLY / SPONSORED_ELIGIBLE。

State:
**VERY_HIGH_MATURITY / AVIATION_PUBLIC_GATEWAY_CONFIRMED**

---

## 23. 大阪狭山市 — MUSEUM PUBLIC PROGRAM GAP RESOLVED

### ジュニア・ミュージアムラボ2026

2026-09-13。
狭山池博物館開館25周年企画。

- 参加はどなたでも
- 博物館仕事体験は中学生以下
- 小3以下は保護者同伴
- 缶バッジ
- デザインフラッグ
- 拓本
- ジオラマ
- 生きもの調査
- 展示解説
等。

Official:
https://sayamaikehaku.osakasayama.osaka.jp/?p=6873

Publication:
ACCESS_GATE: PASS
PUBLIC_STATUS: PUBLIC_LIST_PRIORITY

### さやまいけはくぶつかんのなつやすみ2026

小学生以下対象の青写真ポストカード制作等。
材料費300円。
直接応募可能。

Official:
https://sayamaikehaku.osakasayama.osaka.jp/?p=6725

Publication:
ACCESS_GATE: PASS
PUBLIC_STATUS: PUBLIC_LIST

### 狭山池バードウォッチング

2026-11 / 2027-03。
- どなたでも
- 小4以下保護者同伴
- 参加無料

Official:
https://sayamaikehaku.osakasayama.osaka.jp/?p=6895

Assessment:
狭山池博物館は
**治水・土木・歴史・博物館仕事・自然観察**
を横断する常設SOURCE MASTER。

State:
**VERY_HIGH_MATURITY / WATER_HISTORY_MUSEUM_GATEWAY**

---

## 24. 田尻町 — FISHERY / MARKET WORKS GATEWAY

### 田尻漁港 日曜朝市「こども店長」2026

2026-07-05 / 08-02。

子どもが
- 魚屋
- 八百屋
等と一緒に店長として店舗を手伝う。

Official:
https://tajiri-asaichi.com/2026/06/30/2026%E5%B9%B4%E3%80%80%E3%81%93%E3%81%A9%E3%82%82%E5%BA%97%E9%95%B7%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88/

Classification:
- ELEMENTARY
- WORKS / ENTRE / FISHERY / LOCAL_MARKET
- REGIONAL_ASSET_CONNECTED

Publication:
ACCESS_GATE: PASS
PUBLIC_STATUS: PUBLIC_LIST_PRIORITY

Current SOURCE continuity:
田尻漁港日曜朝市は2026年12月も通常開催、
2027年1月の開催予定も公開済み。

Source:
https://tajiri-asaichi.com/

Assessment:
田尻は「関空を眺める町」だけでなく、
**漁港・市場・地域商業を子どもの仕事体験へ変換するSOURCE**を持つ。

State:
**HIGH_MATURITY / FISHERY_MARKET_WORKS_CONNECTED**

---

## 25. 忠岡町 — TEXTILE PUBLIC GATEWAY CONFIRMED

### 泉州オープンファクトリー2026

2026-11-16〜23。
小学生〜大人対象。
工場見学、ワークショップ、農業体験等。
無料中心。

Official:
https://senshu-of.com/report/10
https://senshu-of.com/openfactories

### notatall — 衣類プリント / シルクスクリーン

忠岡町の衣類プリント事業者。

2026:
- 幼稚園児から参加可
- 中学生以下保護者同伴
- 基本無料
- 希望者は500円プリント体験
- シルクスクリーン印刷を実体験

Source:
https://www.senshu-of.com/openfactories/103

Publication:
ACCESS_GATE: PASS
PUBLIC_STATUS: PUBLIC_LIST

### 日本アカネ再生機構 / かさや儀平

忠岡町の染織工房。

2026:
- 日本茜の染色
- 小学生以上 / 幼稚園児対応回あり
- 1,500円程度のhands-on
- 地域の染織文化を学ぶ

Source:
https://senshu-of.com/openfactories/45
https://www.senshu-of.com/openfactories/91

Publication:
ACCESS_GATE: PASS / CONDITIONAL by program
PUBLIC_STATUS: PUBLIC_LIST

Assessment:
毛布そのものの子ども体験は未確定だが、
**繊維・衣類プリント・染色**への一般公開導線は成立。

State:
**HIGH_MATURITY / TEXTILE_PUBLIC_GATEWAY_CONFIRMED**

---

## 26. 松原市 — DISTRIBUTED INDUSTRY / STEAM GATEWAY

### FactorISM 2026

2026-10-22〜25。
松原市を含む広域オープンファクトリーネットワーク。
105社規模。

Official:
https://www.m-osaka.com/manufacture/open_factory/

Classification:
- REGIONAL_NETWORK
- INDUSTRIAL_CLUSTER
- PUBLIC_FACTORY_GATEWAY

個別プログラムは年齢・料金・direct applicationを確認後にPublic判定。

### パナソニック 親子ソーラーハウス工作教室

2026-08-18。
小4〜6。
親子で工作しながら
エネルギーの「創・蓄・省」を学ぶ。

Official:
https://www.city.matsubara.lg.jp/docs/page17891.html

Publication:
ACCESS_GATE: PASS
PUBLIC_STATUS: PUBLIC_LIST

Assessment:
松原は単一大型SOURCEではなく、
**広域工場ネットワーク + 企業STEAM + 公民館 / 広報SOURCE**
の分散型。

State:
**HIGH_MATURITY / DISTRIBUTED_WORKS_GATEWAY**

---

## 27. 泉州 REGIONAL_NETWORK

### 泉州オープンファクトリー2026

2026-11-16〜23。

Area:
忠岡〜阪南を中心とする泉州地域。

- 工場見学
- ワークショップ
- 農業
- 歴史文化
- 企業 / 店舗との接触
- 小学生〜大人

Official:
https://senshu-of.com/report/10
https://senshu-of.com/openfactories

Data model:
**REGIONAL_NETWORK / INDUSTRIAL_CLUSTER / PUBLIC_ACCESS_FACTORY**

Important:
自治体ごとのHIT件数ではなく、
**泉州全体で子どもが地域産業へアクセスできるGateway**
として保持する。

---

## 28. Osaka Second Pass closeout

Priority checkpoint gaps:
- 泉佐野: RESOLVED
- 大阪狭山: RESOLVED
- 田尻: RESOLVED
- 忠岡: RESOLVED sufficiently for selective closeout
- 松原: RESOLVED

Medium selective gaps:
- 四條畷: 里山→小中高hands-on
- 箕面: 森林 / 昆虫の深いhands-on
- 高石: 工場公開の継続性
- 岸和田: だんじりchild access
- 忠岡: 毛布そのもののchild hands-on

These remain WATCH, not blockers.

### Final state

**OSAKA_SECOND_PASS_COMPLETE_SELECTIVE**

大阪府を無差別にSecond Passし続ける追加価値は低下。

Reopen only when:
- 新しいCURRENT募集
- 新制度
- 新PUBLIC Gateway
- access条件改善
- 新しいYOUTH ACTION
- REGIONAL_NETWORK更新

### Osaka-specific conclusion

大阪はイベント数の多さより、
**地域資産を一般家庭へ開くGatewayの密度**
で見る方がGROWgleに適する。

Representative layers:
- INDUSTRIAL_GATEWAY
- UNIVERSITY_SOURCE
- HERITAGE_GATEWAY
- MARINE_GATEWAY
- PUBLIC_ACCESS_FACTORY
- REGIONAL_NETWORK
