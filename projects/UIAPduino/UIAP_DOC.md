# UIAP DOC（仮）

- 作成・調査基準日：2026-12-16 JST
- 状態：構想・技術試作（PoC）推奨 / 専用PCB・量産・販売仕様は保留
- 初期対象：UIAPduino Pro Micro CH32V003 V1.4
- 関連： [UIAPduino.md](./UIAPduino.md) / [UIAP_BASE.md](./UIAP_BASE.md)
- 本文は独立調査A・B・Cとその比較、追加調査・製品戦略の総括。実機試験結果ではない。

## 1. Purpose / 製品の位置づけ

PCを必要とせず、手持ちのスマートフォンやタブレットからUIAPduinoをプログラミングできるようにする。

DOCはBASEの付加機能に限定しない独立製品候補とする。BASEはGPIO可視化・実験・教育向け汎用ボード、DOCは開発・書き込みの環境を提供する装置。DOCを先に技術試作し製品化可能性を判断する選択肢を残す。BASEの既存仕様・CH32V203採用方針をこの文書によって変更しない。V006への変更提案があったという解釈も採らない（ユーザーがV203の言い違いだったと訂正済み）。

原則としてUIAPduino本体を恒久改造せず、従来のPC/USB開発環境に戻れること。書き込み後はDOCなしで自律動作する。obnizのように外部ブラウザからGPIOをリアルタイム制御する方式とは目的が異なる。

### 開発目標（採用済み仕様ではない）

- iPhone/iPadでコード編集・Arduino C/C++コンパイル・無線書き込み。
- 遠隔リセット・ワイヤレスシリアルモニター。
- PC不要、利用者月額課金なし、低価格、初心者が自力で利用・復旧できるUX。
- 最も望ましいのは端末とDOCのみでの完全オフライン開発。ただし技術試作・代替案まで完全オフラインに限定しない。
- 初版はV1.4のみを対象とし、他のボードや任意ライブラリの完全互換を約束しない。
- BIN転送専用機は初期技術試作として有用だが、PC不要の編集・ビルドがないまま販売する価値は未検証。

## 2. 独立調査 A / B / C

以下は報告書の品質に対する暫定評価であり、技術の実現可能性評価ではない。各調査は公開情報を中心とし、本プロジェクトでの独立実機試験はまだない。

| 検証 | 報告書評価 | 主な結論・寄与 | 留保 |
|---|---|---|---|
| A | C+ | コンパイル時間・メモリ・容量、通信性能、UXの定量評価 | 技術調査・一次資料・費用等不足。14日工程は採用しない |
| B | A+ | 全Q1–11の網羅、BOOT保全、WCH ABI、USB HID本命候補、段階別判断ゲート | 全資料を再監査していない。BOM・6–10週間は仮定 |
| C | A++ | V1.4のSWIO実機報告、RISC-V WASM GCC、Bluetooth SIG費用、HID実装、教室での共有設備という市場仮説 | 全資料・依存コードの監査と実機追試は未実施。価格・工数・市場性は推定 |

総合：構想B（限定した統合試作に着手可能）、完全オフラインC++ C（重大な未解決事項）、商用販売C（原価・需要・制度未確認）。致命的な技術的破綻は公開調査では発見されていないが、不存在を証明したわけではない。

証拠分類：VERIFIED＝本プロジェクトで実機または再現実行を確認、DOCUMENTED＝公式資料・ソース・公開実験記録に記載、INFERRED＝推論、UNCONFIRMED＝未確認、BLOCKED＝該当経路で確認済みの制約。第三者の実機報告はDOCUMENTEDとして扱い、独立追試と混同しない。

## 3. 対象ボード・書き込み前提

V1.4はCH32V003F4U6、RV32EC/QingKe V2A、Code Flash 16 KiB、SRAM 2 KiB、USB-C、ソフトウェアUSB Low Speed、工場出荷時rv003usb派生HIDブートローダー。電圧は3.3V/5V選択、初期5V。採用するArduinoコア・ボード定義・版を固定し、AVR用ライブラリとの全面互換を想定しない。

- D11/PD1：SWIO兼GPIO。書き込み時の占有、通常GPIO復帰、外付け負荷との競合を確認。
- D17/PD7：NRSTと基板のRESETボタンに関係する端子。リセット機能が有効な設定で、外部から適切なオープンドレイン相当回路でLOW制御する候補。5V側をESP32 GPIOに直結しない。
- 公開V1.4測定ではAPP 0x08000000–0x08003FFF（16 KiB）、BOOT 0x1FFFF000–0x1FFFF77F（1,920 B）。オプション領域も別。現物と版ごとに照合する。
- WCH工場ISPとUIAP独自HIDローダーは別。BOOTは書換不能なROMとみなさない。
- 公開記録の工場HID待機VID/PIDは1209:B803。通常アプリ用1209:D004や上流B003とは区別する。
- USB VBUSと5V端子の接続を踏まえ、二重給電・逆流・信号経由の逆給電を防止する。

## 4. 書き込み方式

### 4.1 SWIO：第一PoC候補

ESP32-C3等からD11/PD1を通してユーザーFlashを書き込む。WCH WebLink/minichlink系の既存コードは再利用候補。

2026-09-18の公開V1.4実験では無印ESP32から82ページの書き込み、プログラム実行、USBブートローダー再進入が報告されている。ビット誤りを読み戻しで検出・再試行した記録もある。C3、全16 KiB、全電圧・負荷、繰り返し利用での同等性は未確認。

WebLinkには機種依存の不安定性、端末文字欠落、unbrick未試験、読み戻し不足の経路がある。READMEと採用ソースを版固定し実装を監査する。

安全方針：
- ユーザーAPP領域のみ書き込み許可。任意アドレス、BOOT、option、保護解除、mass eraseを通常経路から排除。
- 受信完了・ボードID・長さ・ハッシュ・メモリ配置を検査してから消去。
- 読み戻し一致を完了条件とし、通信エラーを単なる不一致として処理しない。
- 書き込み時のみドライバを有効化し、通常時はHi-Zにする。5V/3.3V両方向の電圧整合、立ち上がり、競合を測定する。
- 中断後は旧プログラムが残ることを保証しない。既存HIDやSWIOから再試行できることを検証。
- 開発・サービス用にWCH-LinkE等と正しい復元イメージを確保。DOC自身のBOOT復旧は別途検証するまで約束しない。

### 4.2 USB HID：製品版の有力な比較候補

ESP32-S3のUSB OTG Host（Low/Full Speed、Control transfer）から、UIAPの工場HIDローダーを利用する方式。D11を占有せず、従来の書き込み経路を利用できる利点がある。

公開仕様ではLow Speed EP0のパケットサイズは8 B、HID Feature ReportはReport ID 0xAAを含む128 B。PC側ローダーはRAMスタブ送信、状態確認・読み戻しを行う。USBホストの一般HID対応だけでは互換性を保証しない。minichlink/ch32rv-boot、UIAP WebHID flasher、ch32-riscv-ugのプロトコル資料を移植元として検討。ESP-IDFの下位制御転送も候補。

S3側にUSB-C source CC、電流制限付き5V VBUS、ESD、電源切替、逆流防止、データ線等が必要。GET/SET_REPORT、STALL、タイムアウト、切断・再列挙、既存ローダーの保全を検証する。既存BOOTが壊れた場合はHIDだけでは救出できない。

### 4.3 RESET / USB抜き差し問題の追加調査（2026-12-16）

公式V1.4の「シームレススイッチ」は、USBを物理的に抜き差しせず、実行モードと書き込み待機モードを切り替える手法。対応スケッチのsetupに公式指定処理を入れる方法がある。例として公式手順で示された以下を参照する（採用コアで再確認し、ピンへの副作用を検証すること）。

    if (FLASH->STATR & (1<<14)) NVIC_SystemReset();
    SystemReset_StartMode(Start_Mode_BOOT);
    pinMode(PD4, OUTPUT);

この方式はスケッチが初期化処理に到達する等の条件があり、任意の既存スケッチや異常スケッチの復旧を保証しない。DOCのビルド時自動挿入は候補に過ぎず、PD4等のユーザー機能への影響を評価する。

| 方法 | スケッチ変更 | BOOT変更 | 評価 |
|---|---|---|---|
| D17 + 公式シームレススイッチ | 必要 | 不要 | 公式手法。外部制御との統合は未試験 |
| D17 + VBUS/対象給電制御 | 不要の見込み | 不要の見込み | 手動手順の電子化。実機未確認 |
| 公式USBホスト制御方式 | 不要 | 必要 | 既存BOOTを変更しない方針とは別案 |
| SWIOでBOOT起動制御 | 原則不要 | 不要 | 公開実験あり。RESET原因・条件を再確認 |
| SWIO直接書き込み | 不要 | 不要（APP限定） | 第一PoC候補 |

電子化案：対象電源OFF → D17をLOW → 給電ON → D17解放 → USB HID待機・列挙確認 → 書き込み。物理USB抜き差しを省略できる可能性があるが、D17の外部RESET設定、VBUS以外からの逆給電、放電、リセットタイミング、既存スケッチの状態を測定する。BASEで検討したN-MOSFETリセット制御の考え方は再利用候補であり、DOC回路は未確定。

結論：USB抜き差しは解決経路が複数ある設計課題であり、現時点で致命的破綻要因とはしない。ただし任意スケッチでのワンタップ復旧が実証済みとは扱わない。

## 5. コンパイル環境

最大の未解決技術は、iOS上で正しいUIAPduino Arduino C/C++生成物を作り、端末容量・時間・保守も成立させること。

- PC基準：採用コア、ボード定義、版、-march/-mabi、WCH拡張（xwchc等）、高速割り込みABI、startup、リンカ、ライブラリを固定。
- WASM：NoNamedCat/riscv-wasm-toolchain（GCC 15.2/Binutils 2.44/newlib 4.5の公開例、RV32EC/ILP32E指定あり）。UIAPduino固有ビルド、Safari実機、WCH属性は未検証。公開配布物の圧縮61.4 MBは参考で、実際のアプリ容量・RAMではない。
- ネイティブ：LLVM/Clang/LLDのin-process組み込み。ch32rv-toolchainはWCH向けパッチ・ランタイムの候補。LLVM-On-iOSの存在はRISC-V対応を保証しない（既存例のビルド対象を要確認）。上流RVE/ILP32E対応は実験的との資料あり。Arduino CLIをそのまま外部プロセス起動する方式には依存しない。
- 小型Linux：DOCまたは共有サーバーで既存Linuxツールチェーンを動作させ、ブラウザはUIに徹する。PC不要・インターネット不要を成立させる代替案。ARMビルド・性能・原価・起動時間は要検証。
- クラウド：初期の編集→コンパイル実証には使えるが、無料枠・サービス継続を製品の必須条件にしない。ソース保護、サンドボックス、課金上限も必要。
- Ruby/ブロック/専用VMは代替教材候補。Arduino C/C++互換の開発目標と混同しない。

検証：Blink、UART、タイマー割り込み、I2C、HID等をPC基準と比較。ELF属性、配置、RAM/Flash使用量、割り込み、実機挙動を確認する。異なるコンパイラ間のバイト完全一致は必須ではなく、機能・ABI・配置の同等性を重視する。古いiPhone/iPadも含めて初回/再ビルド時間、ピークRAM、容量、オフライン再起動を測る。

## 6. 無線方式・部品候補・制度

初期はWi-Fiを優先。ネイティブアプリでもWi-Fiを使えるため、ネイティブ＝BLEとはしない。

- DOCのWi-Fi AP：インターネット不要のBIN転送とログを検証。同一オリジンWeb UIでCORSを簡略化。平文HTTPのローカルページはService Worker等のセキュアコンテキスト要件を満たすとは限らない。
- 家庭・学校LAN：ネット併用に有利だが、端末間隔離・mDNS制限・iOSローカルネットワーク許可・誤接続を評価。
- Safari標準WebHID/Web Bluetoothを初期要件にしない。PWAでも自動解消しない。
- BLE：UX上有力で16 KiB転送に適する可能性はあるが、商用製品の認定費用が重大。BLEとWi-Fiでモニターの実効速度も比較。
- 個体ID/QR/物理確認、個別認証、通信切断・重複・再送、書き込み状態の保持、無認証書き込み防止を設計。ハッシュは送信者認証ではない。

| MCU | 用途候補 | 状態 |
|---|---|---|
| ESP32（無印） | 公開SWIO実験の再現 | 比較用 |
| ESP32-C3 | 低コストSWIO、Wi-Fi | 第一PoC候補 |
| ESP32-S3 | USB Host HID、SWIO比較 | 有力比較候補 |
| ESP32-S2 | Wi-FiのみのUSB Host | 代替候補 |
| ESP32-C6 | 新しい無線機能 | 必須性なし |

量産モジュール・型番は未確定。C3-MINI-1-N4XやS3-WROOM-1-N8等を候補とし、NRND、技適対象SKU、アンテナ条件、実装区分、JLCPCB在庫・価格・電源ピーク・基板面積を発注前に確認。

Bluetooth SIG：2026-03-01発効の公式料金表ではAdopter会員の製品認定費用が12,000 USD。仮に150円/USDで180万円（100台で18,000円/台、1,000台で1,800円/台）。認定済みモジュールの組み込みだけで自社製品の資格・費用が免除されるとは限らない。MFi・日本の技適とは別。Wi-Fi専用でBLE機能を提供しない構成の適用条件を販売前に確認する。開発試験と自社商用販売を区別する。

Apple：標準BLEのみなら通常MFi対象外。App Store 2.5.2等の規定、外部マイコン向け生成コードとiOS内コード実行の区別、審査用機材・説明、権限、Kidsカテゴリ等を確認。通常のDeveloper Programは年99 USD相当（地域料金は要確認）。承認を保証しない。

法規・OSS：技適取得済み無線モジュールは対象型式・アンテナ・使用条件・表示を照合。PSE等は製品構成に応じ確認。LLVMはApache-2.0 with LLVM Exceptions、ESP-IDFはApache-2.0を中心とする。Arduino CLIはGPL-3.0。GCC、runtime exception、Arduinoコア、各ライブラリ、WebLink、HID実装等を個別監査し、SBOM・通知・ソース提供・再リンク等の義務を整理。UIAP/Arduino名称・ロゴ・USB VID/PID利用権は別途確認。本文は法的確定判断ではない。

## 7. 開発ルート

| ID | 構成 | 判断 |
|---|---|---|
| DOC-0 | iPhone Safari + DOC Wi-Fi AP + 既知BIN + C3/SWIO | 最初の独立PoC。製品完成とは区別 |
| DOC-1 | Web + WASM GCC + Wi-Fi + SWIO | 第一フル開発検証候補 |
| DOC-2 | ネイティブ + LLVM + Wi-Fi + SWIO | 並行コンパイラ検証候補 |
| DOC-3 | S3 + USB HID | 書き込み経路の比較・製品本命の可能性 |
| DOC-4 | 小型Linux + ローカルWeb IDE + 書き込み装置 | オフラインC++のバックアップ |
| DOC-5 | クラウドビルド + ローカル転送 | 検証・オンライン代替。継続費要評価 |

通信と書き込み、コンパイラとUIは分離し、必要に応じて組み替えられるよう設計する。上表は検証候補で採用決定ではない。Bluetoothは初期商用構成で原則見送り候補。BASEへの内蔵や多機種対応は将来検討とする。

## 8. 競合・UIAPduinoを選ぶ意味

無線書き込み自体は差別化にならない。Arduino Cloud（対応機種・初期設定・OTAプラン条件あり）、M5Stack UiFlow2（ブロック/MicroPython）、micro:bit MakeCode（iOS無線転送）、ESP32 MicroPython WebREPL（初期設定後のローカル実行/ファイル転送）、Plynx等の既存環境がある。C++、完全オフライン、スマホのみ、クラウド費用、対象機種、復旧の条件はそれぞれ異なる。現行プラン等は導入時に再確認する。

### 個人用途

単発・少数の作品、無線IoT、高性能が必要ならESP32を直接利用する方が有利な場合が多い。UIAPduinoは16 KiB/2 KiB、無線なしという制約があるが、安価な自律動作機器、5V系用途、過剰な通信機能が不要な作品、限られた資源での組み込み学習に適する場合がある。多数の完成作品へ低価格ボードを残す場合や親子工作で価値が高まり得る。すべての作品でESP32と同等の機能・省電力を得られるという意味ではない。

### 多人数向け教育・開発インフラ

DOCは開発設備（無線・書き込み・場合によってコンパイル）と実行機器（安価なUIAPduino）を分離する。DOCを再利用し、作品ごとにUIAPduinoを持ち帰る構成が仮説上の強み。教室・工作会、継続的な製作、多数の組み込み端末開発で評価する。

共有コンパイルサーバー案（DOC Station仮称、未採用）：教室内の1台のLinux機/既存PCにビルド環境・教材・保存・書き込み先管理を集約し、生徒はスマホ/タブレットのブラウザから使用。複数DOCで書き込み。インターネット不要運用も候補。個々のiOSへのコンパイラ移植を避けられるが、サーバー管理・セキュリティ・同時ビルド・端末分離・学校LAN・授業中の待ち時間が課題。生徒のコード・学習履歴管理はアクセス制御とプライバシーを前提にする。

共有PC＋従来USB書き込みやmicro:bit、ESP32の既存環境も比較対照とする。多機種対応のUniversal DOCは将来構想。共通化はUI/通信/教材/ビルド管理層を中心とし、機種別書き込みバックエンドを分離。BASEのような仕様膨張を避けるため、初版で多機種対応を追わない。

## 9. 経済性・需要の仮説

検証Cの参考価格：UIAPduino 290円/枚、DOC仮売価3,980円、ESP32-C3開発ボード例1,122円（掲載時在庫切れ例）、micro:bit V2 4,400円。価格は比較用仮定・過去掲載例で、現行実売の保証ではない。

N＝作品数（作品ごとに1枚残す）、D＝DOC台数の場合：
- UIAP方式 = 290N + 3,980D
- ESP32方式 = 1,122N
- DOC1台ならNが5以上で上記条件の部品費比較が逆転する。安価なESP32製品を選んだ場合や無線機能が必要な作品では結果が変わる。
- 30人・各1作品・DOC3台：20,640円 vs 33,660円（差13,020円）。
- 同条件でDOC10台：48,500円 vs 33,660円（DOC方式が14,840円高い）。
- 作品を残さず基板を使い回す授業、周辺部品、教材、サーバー、PC、工数、物流等は別。待ち時間と授業効率を無視しない。

検証Cの100台仮原価（簡易ケース、検査、物流等を含む概算、正式見積なし）：C3/SWIO 1,290–2,780円/台、S3/HID 1,530–3,300円/台。開発費、税、販売手数料、保証、サポート等は別。無線認定費が別途必要な場合は加算。5/100/500台等の数量別Gerber/BOM/CPL見積を取る。EconomicとStandardの実装費を混同しない。

市場仮説は未検証。2会場程度で初回点滅までの時間、教師介入数、再書込み、班内待ち時間、持ち帰り、価格提示後の有償導入意思を対照群と比較する。3年間等の総所有コスト（TCO）で比較する候補を残す。

## 10. 技術検証計画 / 合格ゲート

専用PCB前に市販開発ボードを使用。UIAP V1.4同版3枚（異常系試験用含む）、無印ESP32/C3/S3 USB-OTG開発ボード、WCH-LinkE、電流制限電源、適切な双方向整合・USBケーブル、測定器、iPhone/iPad、基準PCを候補とする。購入・実験はまだ実施していない。

| 段階 | 内容 | 合格条件（提案） |
|---|---|---|
| 0 | 現物・PC基準ビルド・BOOT保全 | コア版、ELF/BIN、USB descriptor、APP/BOOT/optionの読み出し可能範囲と基準記録、復旧手順確立 |
| 1 | SWIO公開実験追試・C3移植 | 全APP領域の範囲検査・読み戻し一致、BOOT/option不変、電圧・GPIO競合なし |
| 2 | S3 HID比較 | 手動BOOT進入→B803列挙→Feature Report→書込・照合・再起動。その後D17/給電で自動進入を別検証 |
| 3 | iPhoneから無線転送のみ | 受信長・ハッシュ一致、誤機器・無認証・重複拒否、切断再接続 |
| 4 | 無線書込・異常系・RESET | 正常系100回を初期試験目標、原因不明失敗は調査、誤成功・永久故障ゼロ、全中断から再試行、BOOT不変 |
| 5 | コンパイラ単体（1–4と並行可） | 5種の基準サンプルのABI・配置・実機挙動、古い端末での容量・時間・安定性 |
| 6 | 編集→ビルド→書込統合 | 初見者がエラー修正・書込・取り外し・動作確認できる |
| 7 | UART/HIDログ・遠隔RESET | ログ欠落の可視化、書込中リセット排他、対応スケッチ条件の明示 |
| 8 | オフライン | 初回取得済み/未取得、キャッシュ消失、再起動、ネットなし新規ビルドを区別して検証 |
| 9 | 製品化レビュー | 技術・制度・ライセンス・採算・需要を独立に通過 |

UX暫定目標：コンパイル15–30秒程度、書き込みP95 15秒以内、編集後のビルド＋書き込み全体30秒以内を参考に実測。転送5秒以内も仮目標。相互に成立するか計測して調整する。95%成功は初期実験の参考に留め、製品信頼性の合格基準にはしない。100回試験は量産故障率の証明ではなく、発売前にはより多くの反復と端末・基板マトリクスが必要。

### 中止・方針変更条件

- BOOT破損、範囲外書き込み、読み戻し不一致の誤成功、電気的損傷、復旧不能が1件でもあれば出荷停止。
- SWIO競合・電圧条件が解けなければHIDへ変更または対応条件を限定。HID自動進入が解けなければSWIO・手動仕様等を再比較。
- iOSビルド同等性が取れなければLinux/クラウド/認定ライブラリ等を比較し、完全オフラインC++の表示を見直す。
- 審査・無線認定・OSSが売価内で成立しなければWi-Fi/Web専用、キット等へ変更。
- 価格提示後の有償需要とサポート込み採算が成立しなければ量産見送り。共有PC・既存製品を使う方が合理的な場合はDOC開発に固執しない。

## 11. 主な根拠・再調査先

2026-12-16の会話中に参照・検証候補として抽出した公開資料。全ページ・全コミット・適用条件を独立監査したものではない。変更され得る情報は採用時に再確認。

- UIAP V1.4公式（仕様、開発、シームレススイッチ、復旧）：https://www.uiap.jp/uiapduino/pro-micro/ch32v003/v1dot4
- UIAP V1.4回路図：https://www.uiap.jp/doc/UIAPduino-Pro-Micro-CH32V003-V1dot4-sch.pdf
- WCH CH32V003：https://www.wch-ic.com/products/CH32V003.html
- V1.4 SWIO実験：https://github.com/ch32-riscv-ug/wch-protocols/blob/main/protocols/link-to-target.ja.md
- BOOT配置・HID実測：https://github.com/ch32-riscv-ug/wch-protocols/blob/main/protocols/custom-bootloader.ja.md
- rv003usb：https://github.com/cnlohr/rv003usb
- WCH WebLink：https://github.com/Subjective-Reality-Labs/WCH_WebLink
- S3 SWIO例：https://github.com/Ishu1519/esp32s3-ch32-programmer
- UIAP WebHID Lab：https://tarosay.github.io/uiap-hid-web/
- UIAP WebHID flasher：https://github.com/tarosay/uiap-hid-web/blob/main/docs/lib/flasher/rv003usb_webflasher.js
- ch32rv-boot：https://docs.rs/crate/ch32rv-boot/0.23.1
- ArduinoCore-CH32RV：https://github.com/ch32-riscv-ug/ArduinoCore-CH32RV
- UIAP HID upload資料：https://github.com/ch32-riscv-ug/ArduinoCore-CH32RV/blob/v0.34.0/docs/uiapduino-hid-upload.ja.md
- CH32RV toolchain：https://github.com/ch32-riscv-ug/ch32rv-toolchain
- RISC-V WASM GCC：https://github.com/NoNamedCat/riscv-wasm-toolchain
- LLVM RISC-V：https://llvm.org/docs/RISCVUsage.html
- LLVM-On-iOS：https://github.com/light-tech/LLVM-On-iOS
- LLD API：https://lld.llvm.org/NewLLD.html
- Arduinoビルド工程：https://docs.arduino.cc/arduino-cli/sketch-build-process/
- ESP32-S3 USB Host：https://docs.espressif.com/projects/esp-usb/en/latest/esp32s3/usb_host.html
- Apple審査：https://developer.apple.com/app-store/review/guidelines/
- Apple開発者登録：https://developer.apple.com/programs/whats-included/
- Apple MFi：https://mfi.apple.com/en/faqs
- Apple LAN権限：https://developer.apple.com/documentation/technotes/tn3179-understanding-local-network-privacy
- Bluetooth SIG認定：https://www.bluetooth.com/develop-with-bluetooth/qualify/
- Bluetooth SIG料金：https://www.bluetooth.com/fee-schedule/
- 技適FAQ：https://www.telec.or.jp/faq/
- JLCPCB PCBA料金：https://jlcpcb.com/help/article/pcb-assembly-price
- Arduino Cloud：https://cloud.arduino.cc/
- M5Stack UiFlow2：https://uiflow2.m5stack.com/
- micro:bit iOS：https://microbit.org/get-started/user-guide/ble-ios/
- MicroPython ESP32：https://www.micropython.org/resources/docs/en/latest/esp32/quickref.html
- Plynx：https://www.plynx.cc/
- UIAP価格例：https://www.switch-science.com/products/9914
- micro:bit価格例：https://www.switch-science.com/products/7952

## 12. 現在の判断と次の作業

GO：市販ボードによる独立PoC、PC基準の作成、SWIO保全・RESET・HID比較、iOSコンパイラの並行検証。
HOLD：専用PCB、量産発注、正式販売仕様、BLE商用採用、コンパイラ・MCUの最終選定。
候補：個人の継続工作だけでなく、教育・工作会の共有開発設備としての価値を検証する。

この文書の保存は構想・調査結果の記録であり、各候補の採用承認や開発着手・購入・発注・試験の実施を意味しない。BASEの設計文書とは分離して今後更新する。
