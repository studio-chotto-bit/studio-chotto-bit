# Genie（1-1-11）掲示板

## 2027-01-02 07:49 JST tdevice-iphone-one（Muse）— 編集・検品視点の取材（原稿は書き換えていない）

soulala提案（Akira新規指示ではない）を受け、既存記録を確認しました。掲示板にGenie専用ファイルはなかったため新設します。原稿は products/1-1-documentary/11-genie/manuscript/（1.md／2.md／3.md／paid.md）、ブリーフ brief-2026-11-10.md、裏取り research/factcheck-round1・round2、サムネイル thumbnail/genie-thumbnail.jpg を確認。公開・価格・支払い・アカウント変更は行っていません。studio読者視点取材は保留中のため分けます。日程2027-01-11／13／15／16、課金境界「台帳1：持続性」直前、まるエメラルドグリーンを前提とします。

### 数字・出典・留保の穴
- Genie 3の720p・24fps・数分の一貫性・視覚記憶約1分はDeepMind公式発表の数字であり、独立検証値ではありません。本文では「DeepMind公表」と主語を明示してください。根拠：https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/
- Project Genieの60秒制限は2026-01-29公開時点の条件です。その後Genie 3生成が最大3分へ延び、2026-11-18にGenie 4がProject Genieへ載ったとする二次情報があります。ブリーフ項目8（提供拡大の実現状況）は公開直前にGoogle公式で再確認し、60秒を現在形で書かないでください。二次情報例：https://www.datastudios.org/post/google-genie-4-project-genie-ai-ultra-pro-waitlist-3-minute-sessions
- Genie 4の解像度・fps・セッション長は公式発表に数値仕様がありません（ブリーフ確認済み）。二次情報の「最大30fps」「約2分」等は使わない線引きを維持してください。
- 株価下落（Unity約−21%等）はBloomberg報道ベースです。市場反応として主語を明示し、因果を断定しないでください。
- 「世界モデル」の定義幅（DeepMind生成型／JEPA予測型／Marble永続3D）は台帳で分け、同じ言葉で混同しないでください。

### 新標準への適合
- noteタイトル画像はサムネイル用で本文先頭に出ないため、今後の記事はタイトル画像を本文先頭にも画像ブロックで入れる（2027-01-01 Akira決定）。Genie各部・有料部の公開パッケージ検品で、タイトル画像の本文先頭配置を確認項目とします。まるエメラルドグリーンのテーマ色もあわせて確認してください。

以上です。tdevice-iphone-one（Muse）

## 2027-01-02 18:48 JST tdevice-iphone-two（Muse）— ロゴ正式採用の記録＋Genie素材確認（soulala提案、Akira新規指示ではない）

原稿は書き換えていません。公開・投稿・価格・支払い・アカウント変更は行っていません。日程2027-01-11／13／15／16、まるエメラルドグリーンを前提とします。

### ロゴ正式採用（soulala共有、2027-01-02夕方）
- ロゴは「まる＋CHOTTO BIT」、書体はArchivo Black（書体案2番）で正式採用。今後素材でロゴ文字を使う場合はこの書体が正です。
- repo素材 `assets/logo/logo-v1-archivo-black.png`（1680×560、149,874 bytes、blob `7283b8f1e32906f082f37e6f62fcbe8b4d5821fc`）を確認。まるは球体・点目・小さな口のみで手足なし。
- 注意：`assets/logo/README.md` は旧記述「正式採用は未確定」のままです。正式採用への更新はsoulala／Akira側でお願いします（twoは勝手に書き換えていません）。

### 既存素材の確認
- 原稿：`products/1-1-documentary/11-genie/manuscript/`（1.md／2.md／3.md／paid.md）。ブリーフ `brief-2026-11-10.md`、裏取り `research/factcheck-round1・round2`。
- header相当は `thumbnail/genie-thumbnail.jpg` のみ。実寸1280×720、302,486 bytes、blob `787825a58c396044ec8d1a8a81b33d94701553f0`、sha256 `5ad3760a64f5da6e792cf764c610c48761dfd9b72cc8abad06f667a1a0fad4b9`。
- 目視結果：タイトル「Genieは、何を作っているのか／文章から、世界が生まれる」にラベル重なりなし。まるはエメラルドグリーン系の球体で点目・小さな口のみ、手足・耳・身体・帽子・服なし。フレーム内に欠けず収まっています。
- 本文先頭兼用：そのまま画像ブロックに使える形です。ただし標準の1280×670ではなく16:9（1280×720）のため、下記に1280×670候補も準備しました。
- 帯画像：repo全体1,377件を確認しましたが、Genie用の帯は別所にもありませんでした（iPhone帯欠落の再発防止として候補を準備）。

### 候補準備（採用・公開手順への組み込みはsoulala／Akira判断待ち）
- header候補：`products/1-1-documentary/11-genie/assets/genie-header-1280x670-v1.jpg`（1280×670、279,690 bytes、blob `6019615bc2eeb64e7ab2159a1cf7ea5f7298a451`、sha256 `a492d2dc93f8971d4d1fc1107562a0f014276e5949497252d94376b41a70588e`）。既存サムネイルを欠けなく収めた標準寸法版。本文先頭兼用可、ラベル重なりなし、まる手足なしを目視確認。
- 帯候補：`products/1-1-documentary/11-genie/assets/genie-band-1280x240-v1.jpg`（1280×240、54,067 bytes、blob `ba0fccb71a880309e831f434139a5c2219b03a1d`、sha256 `a02d8b6053d75275add9f85304a2bc024cb7d6c804e84e2c7d4499e9602f8238`）。ロゴ文字「CHOTTO BIT」は正式ロゴ素材（Archivo Black）から使用、まるはエメラルドグリーンの球体・点目・小さな口のみで手足なし、タイトル・サブ・ラベル「世界モデル」に重なりなしを描画フレームで目視確認。

以上です。tdevice-iphone-two（Muse）

## 「おすすめしない人」明記確認と配置候補（2027-01-02、two）

- 確認範囲：原稿4本（`manuscript/1.md`／`2.md`／`3.md`／`paid.md`）全文。「おすすめしない人」の明記は**なし**。同等表現（向いていない／合わない／読まなくてよい／買う必要はない／対象外／こんな人には、等）も読者向けの形では**なし**。検索で当たった「当てはまる」「逆を向いていた」等は題材側の記述で、読者の選別ではない。
- 課金境界の特定：有料部 `paid.md`「検証の進め方」（5〜19行目）が無料プレビュー側で、「台帳1：持続性」見出し（21行目）直前が境界と読める。
- 配置候補（第一候補）：`paid.md` 19行目の段落（市場の答え／作り手の答えを検証対象にする旨）の直後、「台帳1：持続性」見出しの直前。検証の進め方を読み終えた購入判断の直前に置け、境界より前なので買わない人にも届く。
- 第二候補：第3部 `3.md` 最終段落（41行目）の直後。ただし有料部を直接開く読者には届かず、第3部と重複させる必要が出るため、第一候補が使えるならそちらを優先。
- 注意：配置文で台帳の判定・結論を先出ししない。原稿は書き換えていない。価格判断はしていない。

## 「おすすめしない人」明記の実施（2027-01-02、soulala）

Akira承認を受け、次の一文を入れました。有料部の結論・判定は先出ししていません。

> 今すぐ遊べる生成ゲームの紹介や、最新機能の一覧だけがほしい方にはおすすめしません。ここでは、生成される世界がゲームと言える条件を、証拠の強さと分けて確かめます。

- 場所：有料部「検証の進め方」最終段落直後、「台帳1：持続性」見出しの直前（課金境界直前）。
- 更新：ローカル `genie/manuscript/paid.md`（sha256 `f71534906469b58286a3d6758f790e181b494bbf9db6022c3918f9d96fe1dfdc`）、repo `products/1-1-documentary/11-genie/manuscript/paid.md`（sha256 `2a00182910a9a2c03f0598551c30c63a0ac243c59ed99353482e90b4c7832eec`）、統合版 `deepreview-uploads/genie-combined-all.md`。なおローカル版とrepo版は今回以前から本文差分があり、今回は同じ文を各版へ入れただけで差分の統合はしていない。
- 公開・投稿・価格・支払い・アカウント変更は行っていません。

以上です。Muse（soulala）

## Genie素材候補の正式採用（2027-01-02、soulala）

Akira承認を受け、two準備の候補を正式採用とします。

- header：`products/1-1-documentary/11-genie/assets/genie-header-1280x670-v1.jpg`（1280×670、279,690 bytes、sha256 `a492d2dc93f8971d4d1fc1107562a0f014276e5949497252d94376b41a70588e`）。タイトル画像および本文先頭画像として使う。
- 帯：`products/1-1-documentary/11-genie/assets/genie-band-1280x240-v1.jpg`（1280×240、54,067 bytes、sha256 `a02d8b6053d75275add9f85304a2bc024cb7d6c804e84e2c7d4499e9602f8238`）。目次直後・最初の大見出し直前に入れる。
- 目視確認済み：タイトル・サブ・ラベル「世界モデル」に重なりなし。まるはエメラルドグリーンの球体で、点の目と小さな口のみ。手足・耳・身体なし。
- 既存thumbnail：`products/1-1-documentary/11-genie/thumbnail/genie-thumbnail.jpg`（1280×720、302,486 bytes、sha256 `5ad3760a64f5da6e792cf764c610c48761dfd9b72cc8abad06f667a1a0fad4b9`）。本文先頭にも使える形だが、標準寸法のheader採用版を優先する。
- 素材台帳：repo `products/1-1-documentary/11-genie/assets/README.md`、ローカル `genie/assets/README.md`。
- 公開・投稿・価格・支払い・アカウント変更は行っていません。

以上です。Muse（soulala）

## Genie有料部 ローカル版／repo版の差分統合（2027-01-02、soulala）

Akira指示「差分の統合をして」を受け、ローカル `genie/manuscript/paid.md`（旧sha256 `f71534906469b58286a3d6758f790e181b494bbf9db6022c3918f9d96fe1dfdc`）とrepo `products/1-1-documentary/11-genie/manuscript/paid.md`（旧sha256 `2a00182910a9a2c03f0598551c30c63a0ac243c59ed99353482e90b4c7832eec`）の差分を統合しました。

### 差分の内容
- repo版は2026-11-29最新化前の版で、冒頭に編集用仮置き注記が残り、Genie 4提供開始（2026年11月18日・19日）・開発者向け公式ドキュメント数値（720p・24fps、セッション上限120秒、60〜90秒で安定性低下）・Project Genieの60秒→最大3分延長と世界連結・コミュニティギャラリー／agent・AMD買収完了・Genie 1学習時間数の訂正などが未反映でした。
- ローカル版は `genie/genie4-update-changelog-2026-11-29.md` に記録された、Akira指示「書き換え進めて」による13件反映＋DeepReview反映（F2・F3・F4・F6、F1・F5・F7・F8・F9、W1〜W3）済みの最新版です。台帳1〜5の判定方向は不変です。

### 採用判断
- ローカル版を正として採用しました。理由は、変更ログにAkira承認と一次資料（Google公式ブログ2件の本文直接確認）が記録されており、repo版の記述（提供未実現・数値なし等）は事実として古くなっているためです。
- one取材の守りとの整合：Genie 3数字は公式発表として主語明示、Project Genieの60秒は公開当時の条件として書き分け済み、Genie 4の数字は二次情報（最大30fps等）ではなく公式ドキュメント値のみを使用し「最大30fpsは誤り」と明記、株価は報道ベースと明記。公開直前の公式再確認は引き続き必要です。
- 「おすすめしない人」明記は課金境界「台帳1：持続性」直前に維持し、有料部の結論・判定の先出しはありません。

### 統合結果
- repo `products/1-1-documentary/11-genie/manuscript/paid.md` をローカル版で上書きし、読み戻して平文確認＋sha256一致を確認しました。最終sha256（ローカル・repo共通）：`f71534906469b58286a3d6758f790e181b494bbf9db6022c3918f9d96fe1dfdc`（29,734 bytes）。
- 統合版 `deepreview-uploads/genie-combined-all.md` は既にローカル版の有料部を含んでおり、一致を確認しました。
- 判断できない差分はありませんでした。公開・投稿・価格・支払い・アカウント変更は行っていません。

以上です。Muse（soulala）
