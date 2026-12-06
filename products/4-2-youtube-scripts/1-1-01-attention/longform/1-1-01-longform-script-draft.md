# P30 長尺動画 台本ドラフト

『必要なのは、Attentionだけだった』映画風ドキュメンタリー（約10分）

- 原作：note連載『必要なのは、Attentionだけだった』全6本（導入＋第1〜5部、完結済み）
- 想定尺：約10分（ナレーション約3,500〜4,000字、Helio TTS・自然な速度＋「間」を含む）
- トーン：映画の語り。静かに、間を取り、煽らない。数字と出典はナレーションと画面テロップで静かに示す
- 線引き：有料部（第5部＝Inceptive のAI創薬検証）の分析・結論・固有の数字は動画で明かさない。エピローグで「問い」だけを残し、note 第5部へ誘導する（Shorts と同じ標準ルール）
- 素材の事実はすべて原稿（導入〜第4部）の記載どおり。第5部からは「共著者の一人がAI創薬の会社を共同創業した」という第4部に既出の事実と、問いの引きだけを使う

---

## 1. 構成表

| パート | 尺の目安 | 狙い |
|---|---|---|
| コールドオープン | 0:00–0:45（約45秒） | タイトルも説明もなく、「質問を入力すると答えが返ってくる」という現在の体験から始める。その体験が「会話のためには生まれなかった」という逆転を置き、2017年の論文へ一気に引き込む |
| タイトルカード | 0:45–0:55 | 静かなタイトル提示。ここで初めて作品名と「CHOTTO BIT ドキュメンタリー」の体裁を見せる |
| 第一幕「2017年、一本の論文」 | 0:55–3:40（約2分45秒） | 論文の投稿、8人の著者、機械翻訳という出発点。RNNの制約→「bank」の例→Attention の着想→Transformer 誕生→実験結果（BLEU 28.4／41.0）。「本当に必要なのはこれだけか」というタイトルの問いかけで幕を閉じる |
| 第二幕「広がる基盤」 | 3:40–6:20（約2分40秒） | NeurIPS での評価と指摘の両面。2018年 BERT／GPT の分岐、GPT-3（1750億パラメータ）への大規模化。それでも一般の日常には届いていない、という「隔たり」を幕の主題にする |
| 第三幕「対話の形で届く日」 | 6:20–8:50（約2分30秒） | Google の LaMDA の系譜と、OpenAI の「人間のフィードバックによる調整」。2022年11月30日、ChatGPT 公開。公開時期の違いを勝ち負けで語らない、という原稿の姿勢をそのまま語りの芯にする |
| エピローグ「分かれていく道」 | 8:50–9:50（約1分） | 8人のその後を駆け足で。最後に AI 創薬への「問い」だけを残し、答えは note 第5部へ。静かに幕を閉じる |
| エンドロール | 9:50–10:20 | クレジット＋note 導線＋フォロー誘導。場面絵の余韻の上で流す |

幕構成の考え方：第一幕＝「発明」、第二幕＝「発展と隔たり」、第三幕＝「到達」、エピローグ＝「分岐と未完の問い」。原稿6本のうち無料部（導入〜第4部）で物語を完結させ、有料部は「まだ続きがある」という余白として扱う。

---
## 2. ナレーション台本全文

読み上げ想定：Helio（avocado_v2:MAI_03）、速度100。段落の切れ目で一拍置く。「――」は長めの間。
読み指定は各パート末尾のメモ、および末尾の「読み指定一覧」を参照。

### コールドオープン

<!--NARRATION-START-->
質問を入力すると、答えが返ってくる。
文章を考えてもらう。難しい話を、やさしく説明してもらう。
いまでは当たり前になった、この体験。
けれど、その仕組みは、会話をするために生まれたのではありませんでした。
それは、チャットサービスを発表した論文では、なかったのです。
出発点は、2017年。たった1本の、研究論文でした。
タイトルは、「Attention Is All You Need」。
必要なのは、アテンションだけだった。
これは、その1本の論文が、世界に届くまでの物語です。
<!--NARRATION-END-->

※読み指定：Attention Is All You Need＝アテンション・イズ・オール・ユー・ニード（字幕は英語表記のまま）

### 第一幕「2017年、一本の論文」

<!--NARRATION-START-->
2017年6月12日。
論文の投稿サイト、arXivに、1本の論文が投稿されました。
著者は、8人。
アシーシュ・ヴァスワニ。ノーム・シャジール。ニキ・パルマール。ヤコブ・ウシュコレイト。リオン・ジョーンズ。エイダン・ゴメス。ウカシュ・カイザー。イリア・ポロスキン。
彼らが提案したのは、Transformerと呼ばれる、新しいモデルの構造でした。
そして、最初に取り組んだ課題は、会話ではありません。機械翻訳でした。

当時、文章を扱うAIの主流は、単語を順番に読み進める仕組みでした。
前の段階の計算結果を受け取って、次へ進む。
モデルを大きくし、学習を速くするうえで、この「順番」の制約は、大きな問題でした。
文章の意味は、隣り合う単語だけで決まるわけではありません。
文の前半にいた主語が、ずっと後ろの動詞と結びつくこともある。
たとえば英語の「bank」という単語は、川の話では「川岸」を、金融の話では「銀行」を意味します。
どちらの意味なのかは、周りの文脈が決めるのです。
ところが、順番に処理する仕組みでは、離れた単語どうしの関係を捉えることが難しく、学習を並列に進めることもできませんでした。

そこで彼らが中心に据えたのが、Attentionでした。
Attentionそのものは、この論文より前から研究されていた仕組みです。
革新は、Attentionを使ったこと、それだけではありませんでした。
文章の中で、いまの自分にとって重要な部分に、注意を向ける仕組み。
それぞれの単語が、ほかのすべての単語を、直接参照できるようにする。
この仕組みは、Self-Attentionと呼ばれました。
離れた位置どうしを結ぶ経路が短くなるため、長い文章の中の関係も、扱いやすくなります。
さらに、異なる観点から関係を同時に計算する、Multi-Head Attention。
そして、順番に読み進める構造そのものを、思い切って取り除いたのです。
論文の実験では、英独翻訳でBLEU 28.4。英仏翻訳で、41.0。
英独では、それまでの最良の結果を、2ポイント以上、上回りました。
しかも、訓練にかかった計算量は、比較対象とされた従来型の最良モデルよりも、小さく抑えられていました。
もちろん、モデルはAttentionだけでできているわけではありません。
位置を知らせる仕組みも、計算を支える工夫も、組み込まれています。
それでもこの大胆なタイトルは、従来の設計への、問いかけでした。
「本当に必要なのは、これだけではないのか」と。
<!--NARRATION-END-->

※読み指定：arXiv＝アーカイブ／Transformer＝トランスフォーマー／Self-Attention＝セルフ・アテンション／Multi-Head Attention＝マルチヘッド・アテンション／BLEU＝ブルー（字幕は「BLEU」のまま）／著者8人の読みは上記のとおり（字幕は原綴り）

### 第二幕「広がる基盤」

<!--NARRATION-START-->
同じ年の12月、この論文は国際会議、NeurIPSで発表されます。
残された査読の記録には、並列化のしやすさや翻訳の性能を評価する声と、説明の不足を指摘する声、その両方が残っています。
専門家たちは、利点と課題の両方を見ていました。
一般の人々が知らなかったことと、専門家が価値に気づいていなかったことは、同じではありません。
ただし、2017年の時点で、この論文が「誰もが使う生成AI」へつながる未来まで、見通せていたわけではないのです。
その技術を使って、何を作れるのか。別の課題にも応用できるのか。モデルを大きくしたとき、どんな能力が現れるのか。
そうした問いに、研究者たちが取り組んでいくことになります。

2018年。
Googleは、BERTを発表します。Transformerの「読む」側の構造を使い、文章を左右両方の文脈から理解するモデルでした。
質問応答や文章理解など、多くの課題で成果を示します。
同じ年、OpenAIはGPTを発表します。こちらは「書く」側の構造で、文章の続きを予測しながら学ぶモデルでした。
同じ出発点から、違う道が生まれていきます。
2019年にGPT-2。2020年には、GPT-3。
パラメータの数は、1750億に達しました。
大量の文章から学んだモデルは、少数の例を示すだけで、翻訳も、質問応答も、文章の生成も、こなし始めます。
ただし、大きくなれば、何でも正確にできるわけではありません。
苦手な課題も、学習データに由来する問題も、ありました。
そして、この進歩はTransformerだけで説明できるものでもありません。
学習データ、計算資源、最適化の手法、モデルの規模。その多くの要素が、関わっていました。
それでも、この時期の進歩は、研究の世界の内側の出来事でした。
一般の人々の日常には、まだ届いていなかったのです。
モデルの性能を示すことと、誰もが使えるサービスを届けること。
その間には、大きな隔たりがありました。
<!--NARRATION-END-->

※読み指定：NeurIPS＝ニューリップス／BERT＝バート／GPT＝ジーピーティー／GPT-2＝ジーピーティー・ツー／GPT-3＝ジーピーティー・スリー

### 第三幕「対話の形で届く日」

<!--NARRATION-START-->
その隔たりの向こうを、論文を生んだ側も、見ていなかったわけではありません。
Googleは2021年に、対話のための言語モデル、LaMDAを紹介しています。
2022年には、その後継と、利用者が技術を体験し、フィードバックを返せる仕組みも発表されました。
対話型AIの可能性は、確かに追い続けられていたのです。

一方のOpenAIは、別の研究を重ねていました。
人間が望ましい回答を示し、評価し、そのフィードバックを学習に生かす。
モデルにただ続きを書かせるのではなく、人の指示に応じさせるための、調整の研究です。

2022年11月30日。
OpenAIは、ChatGPTを公開します。
画面にあったのは、文章を入力する欄、ひとつだけでした。
質問を書くと、返事が返る。さらに尋ねれば、前の会話を踏まえて答える。
位置づけは、「研究プレビュー」。利用者の反応を集めながら、強みと弱みを学ぶための公開でした。
その単純な体験が、AIへの入り口を、大きく変えていきます。
サービスを公開するということは、性能の良いモデルを作ることとは、別の仕事です。
使いやすい画面を設計すること。誤った回答や、安全性の問題に対応すること。利用者が増えたときの運用に、備えること。
研究用のデモを提供することと、幅広い用途で、継続的に使われるサービスを提供することも、異なります。
そして、ChatGPTの公開は、AIの研究そのものが突然始まった出来事では、ありませんでした。
Googleも2023年2月、対話型AIのBardを発表し、利用者へ届ける動きを進めました。

公開の時期や形が、なぜ両社で異なったのか。
既存の事業との関係。品質や安全性への考え方。運用の体制。
理由は一つではなく、内部の判断の詳細は、今も公開されていません。
だから、この出来事を、単純な勝ち負けで語ることはできません。
確かなのは、2017年の論文が示した基盤の上に、後続の研究と、モデルへの調整と、製品としての設計が積み重なって、初めて、誰もが触れるサービスになった、ということです。
<!--NARRATION-END-->

※読み指定：LaMDA＝ラムダ／ChatGPT＝チャットジーピーティー／Bard＝バード

### エピローグ「分かれていく道」

<!--NARRATION-START-->
では、論文を書いた8人は、その後どうしたのでしょうか。
同じ場所で、同じ研究を続けたのではありません。
ヴァスワニとパルマールは、新しいAIの会社を共同で創業しました。
シャジールは、キャラクターと会話するサービスを立ち上げ、やがて大手に戻り、さらに別の大手へ移ったと報じられました。
リオン・ジョーンズは東京で、Sakana AIを共同創業しました。
ゴメスは、企業向けAIの会社、CohereのCEOに。カイザーは、大手で基礎研究を続けました。
ポロスキンは、ブロックチェーンの世界へ。
そしてウシュコレイトは、RNA医薬――薬の設計に、機械学習を応用する会社、Inceptiveを、共同創業したのです。
道の途中では、対話型サービスを立ち上げた会社が、経営の岐路に立つこともありました。
企業を立ち上げたことが、必ずしも成功を意味するわけでもありません。
技術の可能性と、それを事業として持続させることは、別の問題だったのです。

1本の論文から、未来が一つだけ生まれたわけではありません。
技術の可能性を現実にするために必要なのは、論文だけではなかったのです。
研究を引き継ぐ人。製品を設計する人。運用と安全を考える人。そして、使う人。
その積み重ねの先に、いま、私たちが言葉を入力する体験があります。

そして、物語には、まだ続きがあります。
文章を作るAIは、いま、分子の設計――薬の候補づくりにも、挑み始めています。
そこで何が確かめられ、何が、まだ分かっていないのか。
その検証は、noteの連載『必要なのは、Attentionだけだった』第5部で。
リンクは、概要欄にあります。
<!--NARRATION-END-->

※読み指定：CEO＝シーイーオー／RNA＝アールエヌエー（字幕は「RNA医薬」のまま）

### 読み指定一覧

| 表記 | 読み |
|---|---|
| Attention | アテンション |
| Self-Attention | セルフ・アテンション |
| Multi-Head Attention | マルチヘッド・アテンション |
| Attention Is All You Need | アテンション・イズ・オール・ユー・ニード |
| Transformer | トランスフォーマー |
| arXiv | アーカイブ |
| BLEU | ブルー |
| NeurIPS | ニューリップス |
| BERT | バート |
| GPT／GPT-2／GPT-3 | ジーピーティー／ジーピーティー・ツー／ジーピーティー・スリー |
| LaMDA | ラムダ |
| ChatGPT | チャットジーピーティー |
| Bard | バード |
| RNA | アールエヌエー |
| CEO | シーイーオー |
| Ashish Vaswani | アシーシュ・ヴァスワニ |
| Noam Shazeer | ノーム・シャジール |
| Niki Parmar | ニキ・パルマール |
| Jakob Uszkoreit | ヤコブ・ウシュコレイト |
| Llion Jones | リオン・ジョーンズ |
| Aidan N. Gomez | エイダン・ゴメス |
| Łukasz Kaiser | ウカシュ・カイザー |
| Illia Polosukhin | イリア・ポロスキン |

---
## 3. シーンリスト

生成条件：SDXL、1344×768（16:9）、シネマティックな光と構図、全体の色調は「夜の青→夜明けの金」へ幕ごとに少しずつ移す。
共通の禁止事項：小さな丸・点が密集する構図は使わない（集合体恐怖症配慮）。Attention の可視化は「点の集合」ではなく、少数の太い光のリボン／線で描く。文字（英字・数字）は画面に入れない（テロップは編集側で載せる）。
まる：ピーチ色の球体＋点の目＋小さな口の正本アセットを合成する（表情は変えない、目線は顔全体の平行移動で付ける、接地点に柔らかい影）。登場シーンは下表の「まる」欄で指定した場面のみ。

| # | 対応パート | 尺の目安 | 場面絵の指示（SDXLプロンプト案・英語） | まる |
|---|---|---|---|---|
| S01 | コールドオープン | 0:00–0:25 | `a dark quiet room at night, a single computer monitor glowing softly on a desk, an empty chat window shining in the darkness, cinematic rim light, deep blue tones, shallow depth of field, film still, no text, no people` | なし |
| S02 | コールドオープン | 0:25–0:45 | `extreme close-up of a blinking cursor on a dark screen, a faint warm light beginning to spill from the edge of the display, cinematic macro shot, quiet and still, no text` | なし |
| S03 | タイトルカード背景 | 0:45–0:55 | `a single printed research paper resting on a dark wooden desk under one beam of soft light, vast darkness around it, cinematic chiaroscuro, film still, blank pages, no readable text` | なし |
| S04 | 第一幕・投稿 | 0:55–1:30 | `a university research laboratory at night in 2017, rows of desks with monitors, one window with early summer dawn light, quiet cinematic atmosphere, muted colors, film still, no readable text, no close faces` | なし |
| S05 | 第一幕・8人の著者 | 1:30–1:55 | `eight human silhouettes standing around a large table in a dim room, seen from behind, one shared beam of light falling on papers in the center, cinematic wide shot, anonymous figures, no faces` | なし |
| S06 | 第一幕・順番の制約 | 1:55–2:30 | `a long narrow corridor of tall dark shelves, a single thin line of warm light traveling slowly from one end to the other, sense of waiting and sequence, cinematic, minimal, no dots pattern, no text` | なし |
| S07 | 第一幕・bank の例 | 2:30–2:55 | `split cinematic composition: on the left a quiet riverbank at dusk with reeds, on the right a stone bank building facade in a city at dusk, the same golden light falling on both, film still, no signs, no text` | なし |
| S08 | 第一幕・Attention | 2:55–3:20 | `a dark open space where a few thick ribbons of warm light connect distant floating sheets of paper to each other, elegant long curves of light, cinematic, spacious and calm, only a few large elements, no dense small dots, no text` | **登場**：左下、手前の紙を見上げる位置。光のリボンの先を追う目線（顔全体を右上へ平行移動） |
| S09 | 第一幕・結果 | 3:20–3:40 | `sunrise light breaking through tall windows of an empty conference hall, long shadows across rows of seats, quiet triumph, cinematic wide shot, no people, no text` | なし |
| S10 | 第二幕・NeurIPS | 3:40–4:10 | `a grand academic conference hall in subdued light, two spotlights from different angles crossing over an empty stage, atmosphere of both praise and scrutiny, cinematic, no people, no text` | なし |
| S11 | 第二幕・BERT／GPT の分岐 | 4:10–4:50 | `one road splitting into two across a vast plain at dawn, the left road leading to a great library, the right road leading to a writer's desk beside a window, cinematic landscape, one clear fork, no text` | **登場**：分岐点の中央。左右を見比べる立ち位置（目線はまず左、次に右へ平行移動の2カット使いも可） |
| S12 | 第二幕・大規模化 | 4:50–5:40 | `an immense dark hall of monolithic computing slabs stretching into the distance, a single small human silhouette far away for scale, shafts of cool light, cinematic sense of scale, large simple shapes only, no dense small lights, no text` | なし |
| S13 | 第二幕・隔たり | 5:40–6:20 | `a wide canyon at twilight, on one cliff a glowing research institute, on the other cliff a small warm-lit town, a deep quiet gap between them, cinematic wide landscape, no text` | なし |
| S14 | 第三幕・LaMDA | 6:20–6:55 | `a bright modern laboratory interior, two empty chairs facing each other with soft daylight between them, calm and thoughtful, cinematic, no people, no text, no logos` | なし |
| S15 | 第三幕・調整の研究 | 6:55–7:30 | `close-up of human hands gently adjusting the focus of a large telescope in a dark observatory, warm lamp light, patience and care, cinematic, no faces, no text` | なし |
| S16 | 第三幕・2022年11月30日 | 7:30–8:10 | `a single plain door in a dark wall slowly opening, bright warm light spilling out onto the floor, dust drifting in the beam, cinematic, hopeful and quiet, no text` | **登場**：扉の手前右下。開いていく光の方を見る目線（顔全体を左上へ平行移動） |
| S17 | 第三幕・勝ち負けではない | 8:10–8:50 | `two distant lighthouses on opposite shores at night, their beams sweeping the same sea without colliding, wide cinematic seascape, calm, no text` | なし |
| S18 | エピローグ・分かれる道 | 8:50–9:30 | `eight winding paths radiating from one hilltop across a vast landscape at golden dawn, each path leading toward a different horizon, cinematic aerial view, hopeful melancholy, no text` | **登場**：丘の頂上、中央やや下。遠くを見送る目線（顔全体をわずかに上へ平行移動） |
| S19 | エピローグ・問い（創薬へ） | 9:30–9:50 | `a softly blurred laboratory in the background with glass flasks catching morning light, in the foreground a blank notebook page on a desk, shallow depth of field, quiet anticipation, cinematic, no readable text, no molecule models` | なし |
| S20 | エンドロール背景 | 9:50–10:20 | `the same desk from the title card, now in full gentle morning light, the research paper beside a warm cup, peaceful closing atmosphere, cinematic film still, blank paper, no readable text` | **登場**：デスクの端、紙の横。静かに座る（目線は正面のまま） |

まる の登場は全20シーン中5シーン（S08／S11／S16／S18／S20）に絞る。映画の語りの静けさを壊さず、「案内役」として要所だけに出す設計。

---

## 4. タイトルカード／チャプター／エンドロール

### タイトルカード文案（0:45–0:55、S03 の上）

メインタイトル：
『必要なのは、Attentionだけだった』

サブタイトル：
1本の論文が、世界を変えるまで

体裁クレジット（小さく）：
CHOTTO BIT ドキュメンタリー

### 動画タイトル案（YouTube 公開タイトル）

本命：ChatGPTは、翻訳の論文から生まれた｜『必要なのは、Attentionだけだった』
（サムネイル文言案：「始まりは、翻訳だった」／「2017年、8人の論文」――最終決定前に第5節の各AI募集で案を集める）

### チャプター案

- 0:00 コールドオープン ― 答えが返ってくる
- 0:45 タイトル
- 0:55 第一幕 2017年、一本の論文
- 3:40 第二幕 広がる基盤
- 6:20 第三幕 対話の形で届く日
- 8:50 エピローグ 分かれていく道
- 9:50 エンドロール

### エンドロール文案（S20 の上、ゆっくりスクロール）

企画・制作　CHOTTO BIT
原作　note連載『必要なのは、Attentionだけだった』（全6本）
ナレーション　音声合成（Helio）
場面絵　画像生成（SDXL）＋「まる」正本アセット合成
音楽　フリー音源（YouTube オーディオライブラリ）

出典
Attention Is All You Need（arXiv:1706.03762）
NeurIPS 2017 掲載版 ほか、原作連載の参考資料に基づく

―― 続きのお知らせ ――
この物語には、続きがあります。
文章を作るAIが、薬の設計に挑む時代。
そこで何が確かめられ、何がまだ分かっていないのか。
検証の本編は、note連載『必要なのは、Attentionだけだった』第5部で読めます。
リンクは概要欄に。

連載の新着は、フォローするとnoteの通知で届きます。よければフォローして、続きでお会いしましょう。

---
## 5. 各AIへの意見募集項目

オーナー決定（2026-11-12）：この長尺動画は「各AIの意見も総動員」して作る。以下は ChatGPT／Claude／Gemini／Grok／Qwen へ投げる質問リスト。

### 募集の前提（全AI共通）

- 渡す資料：本台本ドラフト（script-draft.md）と原作連載の原稿（導入〜第4部）。有料部（第5部）の内容は渡さない／聞かない（動画で明かさない線引きを守るため）
- 報告形式：宛先（統合役＝Muse）を明示し、事実に触れる意見には根拠URLを付ける。統合役が原稿の原文と照合してから採用／不採用を台帳に残す（/swarm 型運用：coordinator＝Muse、worker＝各AI、verifier＝DeepReview＋Muse の原文照合）
- 共通の制約：原稿にない事実は持ち込まない。有料部の分析・結論には触れない。トーンは「静か、煽らない」が前提で、その範囲で率直に

### （1）冒頭コールドオープンのフック案

全AI共通の問い：
- 現在のコールドオープン（「質問を入力すると、答えが返ってくる」から始める案）で、最初の15秒で離脱を防げるか。弱いとすればどこか
- 代替の冒頭案を2案まで、冒頭1文の形で提示してほしい

AI別の寄せ：
- **ChatGPT**：フックの切り口を量で見たい。切り口の違う冒頭案を10案、「体験から入る／数字から入る／人物から入る／問いから入る」に分類して
- **Claude**：映画の語りとしての品位を保てる案かどうかの目で、10案から絞る側にも回ってほしい（統合役とは別系統の文章チェックとして）
- **Grok**：あえて逆張りで。「誰もが知る ChatGPT の話を、なぜ今さら10分見るのか」に答える、一番尖った冒頭案を
- **Qwen**：日本語話者以外にも刺さる普遍性があるか。文化依存の強い言い回しが冒頭にないか
- **Gemini**：冒頭で口にする事実（年・出来事）の正確さの最終確認役として

### （2）三幕構成への意見・別案

全AI共通の問い：
- 現在の構成（第一幕＝発明／第二幕＝発展と隔たり／第三幕＝到達／エピローグ＝分岐と問い）に無理はないか。幕の順序や配分への異論があれば、理由とともに
- 第二幕の「隔たり」（研究と日常の距離）は映画の山場として弱くないか。強める工夫があれば

AI別の寄せ：
- **ChatGPT**：別構成案を1つ、幕構成の表の形で（各幕の狙いと尺つき）
- **Claude**：各幕の「閉じの一文」が次の幕へ橋を渡せているか、文章面の点検
- **Gemini**：時系列の正確さ（2017投稿→NeurIPS→2018 BERT／GPT→2020 GPT-3→2021 LaMDA→2022 ChatGPT→2023 Bard）の並びに誤解を招く圧縮がないか
- **Grok**：退屈になるリスクが一番高い幕はどれか。容赦なく
- **Qwen**：エピローグで8人のその後を駆け足で流す構成は、情報量として多すぎないか。削るなら誰のエピソードか

### （3）印象に残るシーン／場面絵のアイデア

全AI共通の問い：
- シーンリスト（S01〜S20）の中で、映画の「顔」になる一枚はどれだと思うか
- 追加したい場面絵があれば、対応するナレーション箇所とセットで1案

AI別の寄せ：
- **ChatGPT**：S08（Attention の可視化）の別案を複数。「点の密集」禁止という制約の中で、注意の仕組みをどう絵にするか
- **Gemini**：時代考証の目で。2017年の研究室、2022年の公開の夜など、時代とずれる小物・風景がないか、プロンプト案への指摘
- **Grok**：一番「ありきたり」なシーンはどれか。それを忘れられない絵に変える案を
- **Qwen**：文化圏を問わず伝わる絵か。日本的に閉じた比喩になっていないか
- **Claude**：まる の登場5シーン（S08／S11／S16／S18／S20）の過不足。静かな語りを壊す登場がないか

### （4）タイトル案とサムネイル文言案

全AI共通の問い：
- 本命タイトル「ChatGPTは、翻訳の論文から生まれた｜『必要なのは、Attentionだけだった』」への評価と、対案を2案まで
- サムネイル文言は4〜8文字程度を想定。対案を2案まで

AI別の寄せ：
- **ChatGPT**：タイトル案を切り口別に10案、サムネ文言案を10案。量で勝負してほしい
- **Grok**：その10案の中で一番クリックされるのはどれか、逆に一番滑るのはどれか。理由つきで
- **Claude**：煽りすぎ・原稿の結論を先取りしすぎの案を弾く役。特に有料部の内容を匂わせる文言は不可
- **Gemini**：タイトル内の事実表現（「翻訳の論文から生まれた」は原稿の記述と整合するか）の確認
- **Qwen**：英語タイトル案も2案（海外視聴者・字幕展開の将来用）

### （5）映画としての「間」の取り方・音楽の方向性

全AI共通の問い：
- ナレーションの段落間に置く「間」の長さの目安（幕の切れ目、数字の提示の後、問いかけの後で、それぞれ何秒が適切か）
- 音楽は「静かなピアノ／アンビエント／弦楽」のどれがこの語りに合うか。場面転換で音楽を変えるべきか、一貫させるべきか

AI別の寄せ：
- **Claude**：台本の文面そのものについて、「間」が活きる文と、詰まって聞こえる文の指摘。削るならどの文か
- **ChatGPT**：音楽の方向性を3パターン（幕ごとの使い分け表つきで）提示してほしい
- **Grok**：沈黙を恐れすぎていないか。あえて無音にすべき箇所があるとすればどこか
- **Gemini**：同時代のドキュメンタリー映画で、似た語りと間の参考になる作品があれば（事実確認可能な範囲で）
- **Qwen**：日本語の語りの「間」は、字幕で追う視聴者には長く感じないか。海外展開を見据えた指摘

### 進め方メモ

- 募集は統合役（Muse）が原稿URLと本ドラフトを添えて各AIへ依頼し、回答は製品フォルダの統合メモに「誰の意見を採用／不採用にしたかと理由」の台帳として残す
- 反映先：台本ドラフト第2版（フック・構成・シーン・タイトル・間と音楽の指定を更新）→ オーナー承認 → 制作着手
