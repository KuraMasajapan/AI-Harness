# Assault Gear 2.2 現代Windows対応 静的調査報告（第1段階）

調査方法：zipを展開し、テキストとして読むのは `.cpp/.h/.dsp/.cfg/.ini/.iss/.txt` だけ（コメントはCP949、つまり韓国語として解読）。EXE・DLL・インストーラー・ツールは一切実行していない。ビルド、修正、削除、外部接続もしていない。
以下、【事実】はファイルで確認できたこと、【推測】は根拠からの判断。パスの共通プレフィックスは次の略記を使う：`C/` = `code/燃烧战车_Client/燃烧战车_Client/AssaultGear_Client/`、`S/` = `code/燃烧战车_Server/燃烧战车_Server/AssaultGear_Server/`、`P/` = `client/AG2.2/AG2.2/`。

## 結論サマリー

| 項目 | 評価 |
|---|---|
| 現代Windows対応の実現可能性 | **可能（中〜大規模）**。クライアント・サーバーとも完全なC++ソースとVC6プロジェクトがある。障害は DirectDraw7/Direct3D7 の描画層、VC6/MFC42 の環境、Netmarble 依存、Access/ODBC DB の4点 |
| 原作の操作感の維持 | **見込みは高い**。移動・接地・傾斜・落下・地形破壊は、描画APIに依存しない整数のピクセルマスクで処理されている（`GMap.cpp`、`Tank.cpp`、`BaseObject.cpp`）。60fps固定ステップ（`Game.cpp:469`）を守れば描画層だけ差し替えられる |
| 主な技術的障害 | ①DX7固定機能パイプライン（`xD3D.cpp`、`Display.cpp`）②16bit色と800x600固定（`ClientDlg.cpp:1042-1079`）③ハードコードされた接続先と認証（`Global.cpp:67-75`）④機体・武器パラメータがコード内ハードコード（`UserStruct.cpp:162 SetGameParam`、`Weapon*.cpp`）⑤クライアント権威の物理（`Room.cpp:2803 OnAction`）⑥権利関係が不明 |
| 推奨ルート | **C（原作を検証用に動かし、Hangfireは独立実装）**。ただし物理部分（上記3ファイル）は「仕様書兼リファレンス実装」として移植・突合する。権利が確認できればAへの切り替えも検討余地あり |
| 次に進む前の確認 | ①ソースと素材の権利（Netmarble／Sina iGame／元開発元）②隔離VM（Win11、ネット遮断）で原作を動かす許可 ③Hangfire側の言語・エンジン ④「原作準拠」の判定基準（フレーム単位一致か、体感一致か） |

---

## 1. 構成と不足ファイル

**【事実】**
- `code/INFO.txt`：「Microsoft Visual C++ 6.0 で完全にコンパイルできる。ソースは韓国語」と記載（中国語）。
- クライアント：`C/Client/Client.dsp`（MFCダイアログアプリ、`/machine:I386`、`/MT`）。`.cpp/.h` は約218/249本。`Debug/` にはビルド中間ファイル（`.obj/.sbr/.pdb/.pch`）が残っている。
- サーバー：`S/Server/Server.dsp`（MFC SDI、IOCP）。DBは ODBC 経由（`UserDB.cpp`、`ItemDB.cpp` など）。
- 共通コード：`C/Common` と `S/Common` の中身は同一（diffで差分なし）。`Action`、`CommMsg`、`UserStruct`、`ExHandle`。
- 素材：`C/_BIN/Client/`（340ファイル、79MB）。`Map/map01-15.spr`、`Data/Tank01-10.spr`、`Weapon01-29.spr`、`Effect*.spr`、`Sound/*.wav`、`Music/*.ogg`、`Image/`、`Interface/`。
- 配布物：`P/`（`AGear_Setup.exe` 54MB、`Server/AGearServer*.exe`、`NetmarbleTestDB.mdb`、`Netmarble/Avatar/*.dll`、`tools/*`、`bmp Sprite unpack.zip` 53MB）。

**ソースが無い（バイナリのみ）もの【事実】**
- `S/Server/SockEngine.lib`（`MySocket.cpp:9` の `#pragma comment(lib,"SockEngine.lib")`）：サーバー通信エンジン本体。
- `Common/ExHandle_Debug.lib`、`ExHandle_Release.lib`：例外ハンドラ（`ExHandle.cpp:42-44`）。クラッシュ時に `Netmarble\Avatar\ErrReport.exe` を呼ぶ（`ExHandle.cpp:79`）。
- `C/Client/SoundLib/ogg*.lib`、`vorbis*.lib`：Xiph の Ogg/Vorbis（BSDライセンス。ソースは入手可能）。
- `C/Client/JpegLib`：ヘッダーのみ。libjpeg の lib は見当たらない【推測】リンク時に不足する可能性がある。
- `C/VC6 LIB/Lib.zip`：MFC42 の静的 lib（Microsoft の再配布物）。
- `NMCrypt.h` はヘッダーのみ。実装は見当たらない。
- DirectX 7 SDK（`ddraw.lib`、`dxguid.lib`、`d3d.h`）は同梱されていない。

## 2. 言語・ビルド環境・依存

**【事実】**
- C++（VC6方言）+ MFC 4.2。文字コードは MBCS（`/D "_MBCS"`）、ソースのコメントと文字列は CP949。
- 描画：DirectDraw7 + Direct3D7 Immediate Mode（`xD3D.cpp:13-14` で `ddraw.lib`/`dxguid.lib` をリンク、`xD3D.cpp:404` で `DirectDrawCreateEx`、`D3DDEVICEDESC7` を使用）。旧系統として `Display.cpp:39` の `DirectDrawCreate` も残っている。
- 音：DirectSound（`dsound.h`）、MCI（`MciMedia.cpp`）、Ogg Vorbis。
- 入力・時間：`winmm` の `timeGetTime`（`SyncFPS.cpp`）、IME（`IME.h`、`imm32`）。
- サーバー：WinSock2 IOCP（`SockMan.cpp:41` の `LoadLibrary("WS2_32.DLL")`）、MFC の CDatabase/ODBC。`P/info.txt` には「ODBC 32bit のシステムDSN `NetmarbleTestDB` を Access Driver で作る」とある。

## 3. Windows 11 対応の難易度（A）

| 作業 | 分類 | 根拠 |
|---|---|---|
| VC6 → 現行 MSVC（VS2022）へのプロジェクト移行（MBCS、`for` スコープ、MFC42→MFC14 など） | 中程度 | `.dsp` 形式、`/GX`、`/YX` 時代のコード |
| ソースの文字コードを CP949 → UTF-8 へ変換（文字列リテラルを含む） | 軽微〜中程度 | コメントと UI 文字列が韓国語 |
| DirectDraw7/D3D7 描画層の置き換え（D3D9/11 か SDL など） | **大規模** | `xD3D.cpp`、`xTexture.cpp`、`D3DPlane.cpp`、`D3DSprite.cpp`、`Display.cpp`、`GMap.cpp` の `UpdateMask(LPDIRECTDRAWSURFACE7…)`（421行目） |
| 排他フルスクリーンと16bit色（`ClientDlg.cpp:1079` の `InitD3D(...,16,...)`、`xD3D.cpp:421` の `DDSCL_EXCLUSIVE…ALLOWMODEX`）。Win11 では互換シムやラッパー（dgVoodoo2 など）頼みになる | 中程度（ラッパーなら軽微） | `xD3D.cpp:528` が 565/555 ピクセル形式に依存 |
| 32bit → 64bit 化 | 中程度、ただし任意 | `/machine:I386`。32bitのままでも Win11 で動く |
| Netmarble 依存の除去（SSO、Avatar DLL、ErrReport、Halo メッセージ） | 中程度 | `Global.cpp:68-75`、`ServerCommy.cpp:39-61`、`ExHandle.cpp:79`、`P/Netmarble/Avatar/*.dll` |
| SockEngine.lib の差し替え（ソースなし。現行 MSVC とリンクできない可能性が高い） | 中程度〜大規模 | `MySocket.cpp:9` |
| Access/ODBC 32bit → SQLite などへ移行 | 中程度 | `*DB.cpp`、`P/Server/agear.cfg` |
| libjpeg、NMCrypt の不足分の補完 | 軽微〜不明 | 第1節 |

【推測】最短で「動かすだけ」なら、32bit VC6 バイナリ + DX7ラッパー + ローカルサーバー（隔離VM）でいける見込み。ただし今回は実行していないので未検証。

## 4. 解像度・描画倍率・UIとゲーム内座標（B関連）

**【事実】**
- 画面は 800x600 固定（`ClientDlg.cpp:1042-1043` の `screen_width = 800`）。D3D の既定値は 640x480（`xD3D.cpp:381-382`）で、Init 時に上書きされる。
- 色深度 16bit（`ClientDlg.cpp:1079`）。リフレッシュレートは 60Hz を要求（`ClientDlg.cpp:1078` の `WantRefreshRate = 60`）。
- ゲーム内のワールド座標＝マップのピクセル座標。描画時は `MapPixelRate = 0.05f`（`GMap.cpp:36`）で 3D 空間に変換し、カメラの Z（`Camera.cpp:52`、`CamZp`）でズームする。
- 画面とマップの変換：`GMap::ScreenPointToMapPoint`（`GMap.cpp:1359`、`D3D.Transform_ScreenToWorld` を使用）、`MapPointToScreenPoint`（1413行）。
- マップはセル（`MAP_CELLWIDTH 128`、`GMap.h:18`）単位のテクスチャに分割されている。
- UI は MFC ダイアログ + ビットマップボタン（`GraphButton.cpp`、`MyButton.cpp`、`res/*.bmp`）。ゲーム画面の HUD は D3D スプライト（`Tank::DrawPlayerInfo`、`Tank.cpp:3519`）。

**評価【推測】**
物理はマップのピクセル座標だけで完結している。画面座標が関わるのはカメラ投影とマウス／UI の変換だけなので、解像度・倍率・アスペクト比の変更は描画層と `Camera.cpp` の範囲で済む。注意点は「800x600 で見える範囲」が対戦の読み合いに影響すること。視野は原作どおりの範囲に制限するオプションを設けるべき。

## 5. 移動・接地・傾斜・落下・地形破壊の所在（B）

**【事実】**
- 接地判定：`CGMap::CheckGroundContact`（`GMap.cpp:1651`。1486行の旧版はコメントアウトされている）。8bit マスク `pMask` を走査して `CONTACTINFO`（`cx`、`cy`、`angle`、`bGroundHit`、`bMustDrop`、`bNoGround`、`bOutOfMap`）を返す。
- 着地点探索：`GetFirstGroundPoint`（`GMap.cpp:1432`）、`GetFirstGroundPoint_ByStart`（1461行）。
- 傾斜と移動可否：`CTank::GetTankMoveStatus`（`Tank.cpp:396`）。登坂の上限は `MAXCLIMBANGLE 65.0f`（`GMap.h:24`）。上限を超える斜面では `SlideDelta = ±1` で滑る。
- 水平移動：`CTank::CanMoveHorz`（`Tank.cpp:674`）。1ピクセル刻みで、段差は4px以下、角度差は40°未満（`Tank.cpp:695`、`703`）。実際の移動は `MoveHorz`（712行）。
- 燃料消費：`MoveTankLeft/Right`（`Tank.cpp:623/649`）。傾斜で増え、夜間マップでは左が×1.5、右が×1.7（左右で係数が違う。原作のバグか仕様かは不明）。
- 落下：`CTank::MoveVert`（`Tank.cpp:754`）。`AutoMoveAction`（821行）の中で `DropCount++` → `MoveVert(1)`（863-868行）。
- ジャンプ：`CTank::Jump`（`Tank.cpp:798`）→ `CBaseObject::SetMove_Jump`（`BaseObject.cpp:236`、`Gravity 0.18f`）。
- 弾道：`SetMove_Parabola`（`BaseObject.cpp:194`、`Gravity 0.18f`）、`GetNextMoveInfo`（335行。風は `Wind/100` を毎フレーム加算）。風の換算は `SetWind`（180行、`wind/9.5f`）。反射は `CGMap::CheckGroundReflect`（`GMap.cpp:1844/1895`）。
- 地形破壊：各武器が `GMap.BeginMask()` → `SetMask(x,y,&MaskImage,spnum)` → `EndMask()`（例：`Weapon01.cpp:136-142`、`Weapon10.cpp:389`、`Weapon28.cpp:190`、`WItem_HMissile.cpp:144`）。穴の形は `Data/MaskImage.spr` のスプライト。破壊不能な地形はマップ spr の第2レイヤ（`GMap::LoadMap` の `RemixMask(&spr,2,2)`、`GMap.cpp:167-190`）。
- 時間刻み：`SyncFPS.Init(60)`（`Game.cpp:469`）で固定ステップ。遅れたらフレームをスキップ（`SyncFPS.cpp` の `FrameSync`、`Game.cpp:942-947`）。

**評価（B）**
- 【事実】物理の入力は `pMask`（CPU側のバイト配列）と整数座標・float 定数だけで、D3D に依存していない。
- 【要注意・事実】`GMap::UpdateMask`（421/499行）はマスク変更を DDraw サーフェス／テクスチャに書き戻す処理で、描画と物理の境界にある。ここを分離すれば、描画だけ差し替えられる。
- 【要注意・推測】同期はターン制＋全クライアントで決定論的にシミュレーションする方式（`RandVal[]` を共有し、`Tank.cpp` の射撃で `RandVal[shootno+1]%8-4`）。float の丸め（`FLOATROUND2/4`、`RADIAN 0.01745f`）に依存しているので、コンパイラや x87→SSE2 の違いで結果がずれうる。VS2022 で再ビルドするなら `/arch:IA32 /fp:precise` 相当の検証が必要（`xD3D.cpp:424` の `DDSCL_FPUPRESERVE` がコメントアウトされている点も関連）。
- 結論：**描画と解像度だけの改修で原作挙動を保つことは可能**。ただし「60fps固定ステップ」「float演算の再現」「UpdateMask の分離」の3条件が要る。

## 6. ステージ・機体外観・武器設定の差し替え（C）

| 対象 | データ差し替えで済むか | 根拠 |
|---|---|---|
| ステージの見た目と地形 | **データだけで可**（同サイズ・同枚数構成なら） | `Map/mapNN.spr`：レイヤ0=背景、1=地形＋マスク、2=破壊不能部。形式は独自の「93XYZ sprite」 |
| ステージの追加、BGM、天候 | **プログラム変更が必要** | `GMap::Create` の switch でファイル名を固定（`GMap.cpp:97-120`）。天候演出は `BackObj_*.cpp` とマップ番号で分岐（`LoadMap`）。サーバー側にも `MAX_MAPNUM` がある（`Room.cpp:1579`） |
| 機体外観 | **データだけで可**（フレーム構成と砲塔原点が同じなら） | `Data/TankNN.spr`。砲塔のオフセットはコード内（`Tank::InitTank`、`Tank.cpp:206-`、例：`TI_TurDX=-1, TI_TurDY=-22`） |
| 機体性能 | **プログラム変更が必要** | `SetGameParam`（`Common/UserStruct.cpp:162`、例：`TankParam[1].Defence=1.10f`、`MoveFuel=0.13f`）。サーバーとクライアントの両方に同じコードを持つ |
| 武器設定 | **プログラム変更が必要** | 武器ごとのクラスにハードコード（`Weapon01.cpp:63` の `DamagePower=62; DamageRange=55`、`WItem_Grenade.cpp:68` など）。挙動もクラスごとに異なる |
| 武器エフェクト画像 | データだけで可 | `Data/WeaponNN.spr`、`Effect*.spr` |
| 素材の抽出 | ツール同梱（未実行） | `P/bmp Sprite unpack.zip`（中身はBMP展開物と思われる【推測】） |

## 7. 外部サーバー・認証・通信（D）

**【事実】**
- 接続先が固定：`Global.cpp:68` の `g_ServIP("218.145.96.202")`、`g_ServPort=8101`（127.0.0.1 はコメントアウト）。
- 自動ログインの既定値：`Global.cpp:74-75` の `g_LoginID("[Enter]")`、`g_LoginPass("1111")`。
- Netmarble SSO のクッキー：`g_AuthCookie`/`g_DataCookie`/`g_CpCookie`（`Global.cpp:70-73`）。`NMCrypt.h` も関連。
- Web 連携：`ClientDlg.cpp:847` の `assaultgear.netmarble.net`、`Client.cpp:72` の `netmarble.net`、`WebProfileDlg.cpp:123` の `http://61.78.51.62/...`、`P/Server/agear.cfg` の `igame.sina.com.cn`。
- サーバー間通信：`RegisterWindowMessage("NetmarbleHalo…")`（`ServerCommy.cpp:42-61`）。Netmarble の管理ツールとの連携で、単体運用なら不要【推測】。
- DB 接続：`P/Server/agear.cfg` に DSN、ユーザー名、パスワードが平文で入っている（`Sqladmin`/`net885`、`123456` など。`*DB.cpp` にもコメントで残っている）。
- 権威：サーバーはクライアント申告の座標と燃料をそのまま採用する（`Room.cpp:2803` の `OnAction` の `ACT_TANKMOVE`）。チェックしているのは砲塔角だけ。

## 8. リスク（D）

- **安全性**：`P/` に出所不明の EXE と DLL が多い（`AGear_Setup.exe`、`Tank Account Editor .exe`（.NET）、`风之数据库浏览修改器V1.1.exe`、`MDB Viewer Plus.exe`、`Netmarble/Avatar/*.dll`、`ErrReport.exe`、`DSETUP.dll`）。`_BIN` の EXE が同梱ソースからビルドされたという保証もない。SHA-256 の先頭は `AGearServer.exe` が bacce6d3…、`AGearServer_Release.exe` が 15f01f09…、`AssaultGear.exe` が 57b0c899…。扱いは「隔離VM＋ネット遮断」のみにする。あるいはソースから自前でビルドし、同梱バイナリは使わない。
- **権利**：原作は Netmarble（韓国）のタイトル。中国版は Sina iGame が配布していた（`AssaultGear.iss` の `AppPublisher`）。ソースは流出物の可能性が高い【推測】。Netmarble の各種 DLL、Netmarble と Sina のロゴ／URL、BGM・SE・スプライトも同じ扱い。商用はもちろん、公開リポジトリに置くこと自体も要確認。Ogg/Vorbis（BSD）と libjpeg（IJG）は問題なし。MFC42 lib は Microsoft の VC6 ライセンスに従う。
- **依存**：SockEngine.lib と ExHandle.lib はソースがなく、保守できない。DX7、VC6、Access Jet 32bit はいずれもサポート切れ。
- **通信**：平文の独自プロトコル、クライアント権威の移動、平文の DB 認証情報、固定 IP（現在の持ち主は不明）。そのままインターネットに公開すると不正やなりすましに弱い。
- **保守性**：約6.5万行【推測】規模のMFCコード。物理・描画・ネットがグローバル（`Game`、`GMap`、`D3D`）で結合している。コメントは韓国語（CP949）。

## 9. 推奨開発ルート（E）

| 観点 | A：原作を現代化して基盤にする | B：既存Hangfireを原作準拠に改良 | C：原作を検証用に動かし、Hangfireは独立実装 |
|---|---|---|---|
| 操作感の再現度 | 最高（同じコード） | 中（差分を手で詰める） | 高（原作と並べて突合できる） |
| 工数 | 大（描画層、Netmarble除去、SockEngine代替、VC6移行） | 中〜大（Hangfire次第） | 中（物理だけ移植＋比較ツール） |
| 権利リスク | **最大**（流出ソースが製品の中核になる） | 小 | 小〜中（コードを製品に入れなければ参照扱いにできる。要法務確認） |
| 保守性 | 低（2004年のMFC設計を背負う） | 高 | 高 |
| Hangfire独自化（ステージ・機体・武器のデータ化） | 要改造（第6節のハードコードが多い） | 容易 | 容易（最初からデータ駆動で設計できる） |

**推奨：C。** 進め方は次のとおり。
1. 隔離VM で原作クライアントとサーバーをローカルで動かす（`g_ServIP` を 127.0.0.1 にしたビルドか、同梱バイナリ）。移動・落下・弾道・穴あけの記録（座標ログ／リプレイ）を取る。
2. Hangfire 側には `CheckGroundContact`、`GetTankMoveStatus`、`CanMoveHorz`、`MoveVert`、`GetNextMoveInfo`、`SetMask` の**仕様**（定数 65°、4px、40°、0.18、wind/9.5/100、60fps）を移植する。同じ入力で同じ軌跡になるか、自動テストで突合する。
3. 権利がクリアになった場合だけ、A（原作コードの直接流用）を再検討する。

Bは、Hangfire の現在の物理が原作と根本的に違う場合（ピクセルマスク方式でない等）は結局 C と同じ作業になるので、優先度は低い。

## 10. 次に進む前に必要な確認

1. ソースと素材の入手経路、利用権限（Netmarble と Sina iGame の権利、流出物かどうか）。参照目的だけでも可かどうか。
2. 隔離した Windows 11 VM（ネット遮断）で、原作バイナリを実行してよいか。同梱バイナリか、ソースからの自前ビルド（VC6 と DX7 SDK の入手が必要）か。
3. Hangfire の現在の技術スタックと、物理の実装方式。
4. 「原作準拠」の合格基準（フレーム単位で一致させるか、体感で一致すればよいか。夜間燃料の左右差のような原作の癖も再現するか）。
5. オンライン対戦の要否（要るならサーバー権威への作り替えが必要）。
