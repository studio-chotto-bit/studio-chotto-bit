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
