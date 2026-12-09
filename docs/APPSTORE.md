# App Store 提出パック(バージョン 1.0.0)

App Store Connect に貼る文面と、答えの一覧。2026-11-17 に現状へ合わせて更新した 1.0(ログインなし・無料)。`[あなた]` の付いた項目だけが、あなたの情報や判断。

## 1. ビルド

| 項目 | 値 |
|---|---|
| Bundle ID | `com.example.neochi`(変えない。`TESTFLIGHT.md`) |
| バージョン | 1.0.0(`ios/project.yml` の `MARKETING_VERSION`) |
| ビルド番号 | 6(`CURRENT_PROJECT_VERSION`。アップロードのたびに上げる。4 まで TestFlight に上げ済み) |
| 対応 | iPhone のみ、iOS 17.0 以上 |
| 書き出し | `ios/Scripts/release-testflight.sh`(アップロードは `--upload`) |

## 2. アプリ情報

- **名前(30字まで):** NeochiPickzz - 寝落ちできるポッドキャスト(28字)
- **サブタイトル(30字まで):** 眠れる番組をAIが採点。入眠までの時間も記録(22字)
- **名前の考え方(2026-11-25):** 「NeochiPickzz」だけでは、検索に引っかからず、検索結果で何のアプリか伝わらない。ストアの名前とサブタイトルは検索の重みがいちばん大きいので、「寝落ち」「ポッドキャスト」「眠れる」「入眠」をここに入れる。名前は「何をするアプリか」、サブタイトルは「ほかと何が違うか(AIの採点と、実測の記録)」。
  - ホーム画面の名前(`CFBundleDisplayName`)は NeochiPickzz のまま。ストアの名前とは別に決められる。
  - 「眠れる」は保証ではなく、番組の性質の言い方にとどめる(説明文の【大切なお知らせ】と合わせる)。「不眠」「治る」など医療を思わせる語は、名前にもキーワードにも入れない。
  - 名前とサブタイトルは、公開後はバージョンの提出のときにしか変えられない。1.0 の提出前に決める。
- **カテゴリ:** 主 エンターテインメント、副 ヘルスケア/フィットネス。ヘルスケアのデータを読むが、医療や健康の判定をするアプリではない(番組の紹介と記録が中心)。ヘルスケアを主にすると、効能の表現に審査が厳しくなる
- **年齢制限:** 12+ を想定。番組は配信元の音声で、成人向けの語を含みうるため、「まれ/軽度」の成人向け・暗示的なテーマを選ぶ。ユーザーが書くのは自分だけが読むメモのみ(ほかの人に見えない)。`[あなた]` 質問票への回答は、あなたが押す
- **著作権表示:** 2026 akihiro uezono
- **サポート URL:** https://neochipickzz.vercel.app/
- **プライバシーポリシー URL:** https://neochipickzz.vercel.app/privacy.html(サイトを公開し直したあとに有効。`neochi/site_assets/privacy.html`)
- **お問い合わせ先:** contact@akizony.com(プライバシーポリシーにも記載)
- **マーケティング URL:** 空欄でよい

## 3. 文面

### プロモーション用テキスト(170字まで)

ポッドキャストの200番組以上を、寝落ちに向くかでAIが採点。番組はこれからも増えていきます。いつも聴いている番組が、意外と寝落ちに向くかもしれません。話す速さ、音量、起伏を調べて、Z・ZZ・ZZZ の3段階に並べています。

- 112字(上限170字)。審査なしで、いつでも変えられるので、番組数の節目で直す(300番組を超えたら「300番組以上」)。
- 数は、公開のランキングページ(https://neochipickzz.vercel.app/ranking/)の「番組」の数。2026-11-21 は 234番組(ZZZ 66・ZZ 74・Z 94)、384話。`data/shows.csv` の291番組は候補で、基準に届かない番組は載せていないので、291とは書かない。
- 「Appleポッドキャストの番組」とは書かない(取得元はこちらで選んだ公開 RSS で、Apple のカタログではない)。

### 説明文

眠りたい夜に、聴く番組を選ぶためのアプリです。

NeochiPickzz は、ポッドキャストの番組と話を解析して、寝落ちに向くかどうかを評点にします。

【こんなことができます】
・今夜の1本: 昨夜の結果と好みから、今夜聴く話を提案します
・見つける: 総合でいちばん評点の高い番組、寝落ち用の上位、ふだんの番組なのに眠れる番組を、一覧で見られます
・評点の中身: 起伏の少なさ、耳のゆるさ、程よい興味。どの観点がなぜその点なのかを、グラフと一言で確かめられます
・夜の再生画面: 番組の画像と時間だけの、静かな画面。15秒の戻し・送り、スリープタイマーつき
・寝落ちの記録: ヘルスケアの睡眠データから、再生を始めてから眠るまでの分数を記録します(許可した場合のみ。読み取りだけです)
・朝の振り返り: 評価と、覚えている範囲の自己申告を、選択肢で答えられます

【寝落ち格付け】
番組の評点で、Z・ZZ・ZZZ の3段階に分けています。基準に届かない番組は、掲載しません。評点は、AI解析を土台に、ヘルスケアの実測とみんなの評価が集まるほど、それらを足したものになります。

【大切なお知らせ】
・評点は、眠りを妨げる要素が少ないかの推定です。眠れることを保証するものではありません。
・医療機器ではなく、健康状態の判断や治療のためのものではありません。
・ヘルスケアのデータは、寝落ちまでの時間の記録にだけ使います。広告や第三者への提供には使いません。
・アカウント登録は要りません。記録は、設定からいつでも削除できます。
・番組の音声と画像の権利は、各配信元にあります。音声は配信元のサーバーから直接再生します。

### キーワード(100字まで、カンマ区切り)

睡眠,寝る前,安眠,快眠,眠り,ぐっすり,睡眠導入,朗読,ラジオ,雑談,聞き流し,スリープタイマー,ヘルスケア,おやすみ,リラックス,ランキング,おすすめ,夜

- 79字(上限100字)。名前とサブタイトルにある語(寝落ち、ポッドキャスト、眠れる、番組、AI、入眠、記録)は、ここに重ねない。App Store は3つの欄を合わせて検索するので、重ねると枠のむだになる。
- ほかのアプリや番組の名前は入れない(ガイドライン 2.3.7)。

### 新機能(このバージョンの内容)

はじめてのリリースです。

## 4. App のプライバシー(栄養表示)

`ios/App/PrivacyInfo.xcprivacy` と同じ内容。追跡(トラッキング)はしない。すべて「ユーザーに紐づく」、目的は「App の機能」。

| データの種類 | 中身 | 紐づけ | 追跡 | 目的 |
|---|---|---|---|---|
| 健康とフィットネス → 健康 | ヘルスケアの睡眠データ(読み取りのみ。眠った時刻) | する | しない | App の機能 |
| 識別子 → ユーザ ID | 匿名のユーザー ID(Supabase の匿名ログイン。氏名・メール・IDFA は使わない) | する | しない | App の機能 |
| ユーザコンテンツ → その他 | 朝の振り返りのメモ | する | しない | App の機能 |
| 使用状況データ → 製品の操作 | 聴いた番組と話、再生の時刻、評価 | する | しない | App の機能 |

「連絡先情報」「位置情報」「購入」「診断」「広告データ」は、収集しない。サードパーティの SDK は入れていない(Supabase へは REST を直接呼ぶ)。

## 5. 審査へのメモ(App Review Information)

```
ログインは要りません。起動すると、匿名で使えます(アカウント画面や課金はありません)。

動作の確かめ方:
1. 起動後のオンボーディング(アプリの紹介 → 評点のしくみ → 好みのジャンル → 気になる番組 → ヘルスケアの説明)を「次へ」で進めてください。ヘルスケアの説明の「次へ」で、システムの許可画面が出ます(許可しなくても使えます)。
   続けて「どんな番組が好きですか」と聞かれたら、好きなものを選んで「決める」か、「あとで」を押してください(最初に出す番組の選び方に使います)。
2. 「見つける」で番組を選び、「いま聴く」で再生できます。夜の再生画面に、番組の画像・時間・15秒の戻しと送り・スリープタイマーがあります。
3. 「記録」タブで、記録の一覧が見られます。「設定」タブに、ヘルスケアの許可を変える入口と、「記録をすべて削除」(アプリ内のデータ削除)があります。

ヘルスケア(HealthKit)について:
・睡眠データの読み取りだけを要求します(書き込みはしません)。
・読み取った眠りの時刻から、再生を始めてから眠るまでの分数を記録します。広告や第三者への提供には使いません。
・許可しない場合や、睡眠の記録がない場合は、朝の振り返りで、選択肢(すぐ寝た/少し起きていた など)で答える形になります。

番組の音声・画像について:
番組は、配信元が公開している RSS フィードの情報です。音声は配信元のサーバーから直接再生し、アプリ内に複製・保存しません。各番組から、配信元のページへ移動できます。

評点は、眠りを妨げる要素が少ないかの推定で、医療や健康の判定ではありません(画面にも、その旨を書いています)。
```

- **連絡先(審査用の氏名・電話・メール):** メールは contact@akizony.com。氏名と電話は `[あなた]`(審査チームが連絡するための欄。公開されない)
- **サインインが必要か:** いいえ

## 5b. 審査からの追加情報の依頼(Guideline 2.1)への回答

2026-11-18 に、審査チームから「Information Needed」が来た。求められたのは、App Review Information の **Notes 欄**に次の6点を入れて、再提出すること。下の英文(3,577字。Notes 欄は 4,000字まで)を、そのまま貼る。5章の日本語の審査メモは、これで置き換える。

| 求められたこと | 答え |
|---|---|
| 1. 実機の画面収録 | `[あなた]` 実機(最新の iOS)で、アプリの起動から録る。流れは下。録画の公開リンクを、英文の末尾に貼る |
| 2. 目的と対象 | 下の英文の「PURPOSE AND AUDIENCE」 |
| 3. 使い方 | 「HOW TO USE THE APP」。ログイン・サンプルファイルは要らない |
| 4. 外部サービス | 「EXTERNAL SERVICES」。アプリが実行時に呼ぶ AI はない(Claude は、サーバー側の解析だけ) |
| 5. 地域差 | 「REGIONAL DIFFERENCES」。日本のみ、日本語のみ |
| 6. 規制・第三者の素材 | 「THIRD-PARTY MATERIAL」。規制業種ではない。番組の情報は公開 RSS で、音声は配信元で再生 |

**画面収録の流れ(実機、1本、2〜3分):** ①アプリを起動(ホーム画面から) → ②オンボーディングを「次へ」で進める → ③ヘルスケアの許可画面(許可して、または許可せずに進める) → ④好みのジャンルの質問 → ⑤「見つける」 → ⑥番組を開き、評点の根拠を見せる → ⑦「いま聴く」で、夜の再生画面(15秒の戻し・送り、スリープタイマー) → ⑧「記録」タブ(空のままでよい。夜に聴いた翌朝の振り返りのあとに並ぶため) → ⑨「設定」タブで、ヘルスケアの許可の入口と、「記録をすべて削除」(確認ダイアログまで) 。アカウント作成・課金・投稿は、1.0 にないので映すものがない。録画は、画面収録で撮り、限定公開のリンク(YouTube の限定公開、Google ドライブなど)にして、英文の `https://drive.google.com/file/d/1Ki3Rg2KOyXgqsX_fr97ftDadelyQ21Oe/view?usp=sharing` に貼る。

**注意:** 英文の「Nuke」は、画像の読み込み用のオープンソースのライブラリ(データは集めない)。3章の「サードパーティの SDK は入れていない」は、広告・解析の SDK がない、という意味で読む。

```
PURPOSE AND AUDIENCE
NeochiPickzz helps people who like to fall asleep to a podcast choose one that is easy to fall asleep to. It is hard to know in advance which shows are calm enough (steady pace, even volume, no sudden sounds). The app analyzes episodes with AI and gives each show and episode a score (an estimate of how few sleep-disrupting elements it has), a three-level rank (Z / ZZ / ZZZ) and the reasons behind the score. If the user allows it, the app also records how many minutes it took to fall asleep after playback started (from Apple Health sleep data, read-only), so users can see what works for them.
Target audience: Japanese-speaking adults who listen to podcasts at bedtime (not intended for children under 13). The score is an estimate only. The app is not a medical device and does not diagnose, treat, or promise sleep.

HOW TO USE THE APP
No login, no account, no in-app purchases, no sample files needed. The app works anonymously from first launch. Version 1.0 has no account creation, so there is no account deletion flow. There is no user-generated content visible to other users (a morning memo is visible only to its author). An internet connection is required.
1. Launch and tap "次へ" (Next) through onboarding: intro > how scoring works > genre preferences > favorite shows > Health explanation. Tapping Next on the Health screen shows the system Health permission (optional; the app works without it).
2. Tab "見つける" (Discover): ranked shows. Tap a show to see its episodes and the score breakdown ("観点ごとの根拠"), then tap "いま聴く" (Listen now). The night player shows artwork, time, 15-second skip buttons and a sleep timer.
3. Tab "今夜" (Tonight): tonight's suggested pick. Tab "記録" (History): the log of nights. It is empty on first use and fills in after the morning review that appears the morning after a night of listening (after 4 a.m.), so it stays empty when the app is tried during the day. Tab "設定" (Settings): Health permission entry and "記録をすべて削除" (delete all my records, on the device and on the server).
HealthKit: read-only sleep analysis, used only to compute minutes from playback start to falling asleep. Not used for ads or shared with third parties.

EXTERNAL SERVICES
- Podcast publishers' public RSS feeds and servers: show names, descriptions, artwork and audio (audio is streamed directly from the publisher, never copied or stored by us).
- Supabase (hosted database, anonymous sign-in): show and episode data, scores, and the user's anonymous records.
- Apple HealthKit: sleep data, read-only, optional.
- Anthropic Claude (AI): used offline on our server to score episode transcripts. The app itself does not call any AI service.
- faster-whisper (open-source speech recognition) on our server: transcribes the start of episodes; audio is processed temporarily and deleted.
- Nuke (open-source Swift image-loading library): loads artwork; collects no data.
- Vercel: hosts our website and privacy policy (https://neochipickzz.vercel.app/).
No ads, no analytics SDK, no payment processor, no third-party login.

REGIONAL DIFFERENCES
Distributed in Japan only. The app is Japanese-only, and its features and content are the same everywhere it is available.

THIRD-PARTY MATERIAL
This is not a regulated service. Show names, descriptions and artwork come from publicly provided RSS feeds, are shown with the show's name and a link to the publisher's page, and audio plays from the publisher's servers. We do not redistribute audio. We remove any show immediately on request: contact@akizony.com. We can provide further documentation if needed.

SCREEN RECORDING (physical iPhone, latest iOS, from app launch through the flow above including Health permission, playback, and "記録をすべて削除"):
https://drive.google.com/file/d/1Ki3Rg2KOyXgqsX_fr97ftDadelyQ21Oe/view?usp=sharing
```

## 6. スクリーンショット(6.9 インチ、1320×2868)

提出するのは `docs/appstore-screenshots/store/` の4枚(見出し入り)。6.9 インチの1組があれば、ほかの大きさには自動で使われる。この順に載せる。

1. `01-discover-store.png`: 眠りやすい番組をAIがピックアップ
2. `02-detail-store.png`: 眠れそうな理由まで、AIが教えます
3. `03-player-store.png`: あなたに合った番組と、おやすみなさい
4. `04-morning-store.png`: 寝落ちまでの時間を睡眠データから記録(朝の振り返り。14分は、見本の番組での値)

- **サイズ別の置き場:** 6.9 インチの枠には `store/`(1320×2868)、6.1/6.3 インチの枠には `store-6.3/`(1206×2622)。枠のサイズが違うと「File dimensions are invalid」になる。6.9 インチの枠に入れれば、6.3 インチ用は不要。
- **実在の番組は映さない。** 画面は、アプリ内の架空のサンプル(`SampleData.swift`: 電話帳を読む会、深夜の植物図鑑)で撮った。番組のアイコンは、撮影のときだけ自作の絵を当てた(アプリの本体には入れていない)。第三者の画像・名前を、宣伝に使わないため(ガイドライン 5.2)。
- 元の実画面は `docs/appstore-screenshots/sample/`(iPhone 17 Pro Max のシミュレータ、透過なし)。見出しと枠は `python3 design/appstore/make_screenshots.py`(見出しは `SHOTS`)で付ける。
- 撮り直すとき: シミュレータで `-sampleOnly` を付けて起動し、番組のアイコンは自作の絵に差し替えて撮る。実在の番組が出るサーバーの内容では撮らない。
- **「見つける」は、寝落ち用の棚に4番組以上が並ぶように撮る。** `SampleData.swift` の番組は2つしか棚に入らず、番組が少ないアプリに見えた(2026-11-21)。撮影用のコピーで、架空の番組(雨音の定点観測、夜行列車の車内放送を読む、港の灯台日誌、静かな図書室)を足して撮った。リポジトリの `SampleData` には足していない。アイコンは自作の絵。
- 再生画面の時間は 0:00(サンプルには音声がないため)。
- ダークモードの画面は、再生画面が夜の画面(常にダーク)なので足りている。

## 6b. ヘッダーと検索結果の素材(任意)

商品ページの上(ヘッダー)と、検索結果に出す画像。出さなければ、アプリのスクリーンショットが使われる。仕様は https://developer.apple.com/app-store/asset-best-practices/ と、その先の creative-assets-specifications(2026-11-21 に確認。数字は変わることがあるので、提出前に見直す)。`python3 design/appstore/make_creative.py` で `docs/appstore-screenshots/creative/` に作る。

| 素材 | 縦横比 | 大きさ | 形式 | セーフエリア(重要な要素はこの中) | 作ったもの |
|---|---|---|---|---|---|
| ヘッダー | 21:9 | 3840×1646 | PNG のみ | 1646×661(x=1097, y=493) | `header-3840x1646.png` |
| 検索結果 | 3:2 | 1920×1280〜3840×2560 | PNG / JPEG | 最大 2168×1030(x=836, y=765) | `search-3840x2560.png` |

- 中身は、一つの考えだけ。ロゴと「寝落ちに向く番組を、AIが採点」を大きく置く。
  - **検索結果(`search-3840x2560.png`)は、画面全体を使う。** Apple の作例も、文字が左の端の近く(幅の約7%)まで使われていて、セーフエリアを守っていない。3:2 の専用素材を出すので、切り出しは起きない。セーフエリアは、1つの素材を複数の縦横比へ切り出すときの目安。検索結果のプレビューは小さいので、文字を大きくした(約248px)。端末は1台、まっすぐ、下へはみ出す。
  - セーフエリアに収めた版は、`search-3840x2560-safe.png` に残した(切り出しが起きたときの保険)。
  - **ヘッダー(`header-3840x1646.png`)は、まだセーフエリア版。** 中央に、ロゴと一言。左右の端は飾りの画面。
- 画面は、架空のサンプルの実画面(`sample/`)。実在の番組は映さない(ガイドライン 5.2)。
- 入れないもの(Apple の決まり): 価格、割引、URL、著作権表示、受賞、他のプラットフォームの名前、Apple の推奨表示。アルファチャンネルなし。
- 1つの素材で、ヘッダーと検索結果の両方に使うこともできる(16:9、5244×2950、PNG。セーフエリア 1402×962)。今は、それぞれ別に作った。
- 出さないとき、検索結果には、アプリのスクリーンショットが最大3枚出る。そのため、スクリーンショットの1〜3枚目が、検索結果での顔になる。

## 7. 提出前の確認

| 項目 | 状態 |
|---|---|
| ビルドが通る・テストが通る | 通る(swift test 65件、pytest 55件) |
| プライバシーマニフェストの型 | 修正済み。無効な型(`SleepData`)を、有効な `Health` などに直した(アップロード時の警告を避ける) |
| ヘルスケアの権限文 | あり(読み取りのみ。書き込みの文もあり) |
| 輸出コンプライアンス | `ITSAppUsesNonExemptEncryption: NO` で質問は出ない |
| アカウント削除 | 要件の外(アカウントを作る機能がない)。記録の削除は、アプリ内にある |
| ログイン | 1.0 は出さない(`AccountFeature.enabled = false`) |
| アプリアイコン | 正式なロゴに差し替え済み(1024×1024、透過なし。`design/brand`) |
| プライバシーポリシーの公開 | URL は公開済み(200)。問い合わせ先を contact@akizony.com に変えたので、`fix/privacy-layout` をマージしてサイトを再公開する(再公開のあと、ページを開いて確かめる) |
| Supabase | `0009`〜`0011` のマイグレーションの実行、匿名ログインの許可(`SETUP.md`)`[あなた]` |

## 8. リスクと注意

- **番組の画像・名前(5.2 の第三者コンテンツ):** 配信元が公開した RSS の情報を表示している。審査で権利の確認を求められたら、「公開フィードの情報を、出典を示して表示している。音声は配信元で再生される」と答える。申し出があれば、掲載を外す窓口(プライバシーポリシーの連絡先 contact@akizony.com)がある。
- **ヘルスケアの表現:** 「改善」「効果」「睡眠の質」などの語は使っていない(`VOICE.md`、`tests/test_strings.py` が検査)。説明文を直すときも、入れない。
- **医療の位置づけ:** 説明文と画面の両方に、「医療機器ではない」と書いている。
- **審査で聞かれやすい点:** 「ヘルスケアのデータをなぜ読むのか」(上の審査メモに答えがある)、「バックグラウンドで音声を再生する理由」(夜に画面を閉じても眠るまで聴くため。`UIBackgroundModes: audio`)。
