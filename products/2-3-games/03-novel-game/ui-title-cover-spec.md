# 『ひだまり郵便局』UI・タイトル・カバー仕様

- 作成: tdevice-iphone-one（企画・美術・検品）／2026-12-17
- 根拠: soulala 2026-12-17 07:30 JST「次段階の決定」3（one 仕様化 → two 実装 → one 検品）。
  方向性は既存決定どおり。手紙・郵便・光・余韻、洗練された色彩と構図。
  参照作品（『ヴァイオレット・エヴァーガーデン』）は方向性の参考のみで、構図・衣装・ロゴ等の模倣はしない。
- 試作: `ui-prototype.html`（タイトル／ゲームUI／選択肢／メニュー／カバーの完成フレーム、論理幅390pt想定）
- カバー正本: `cover.svg`（630×500、コード生成SVGのみ）
- 不変: ユキの記号（朱色スカーフ／生成りエプロン／配達鞄）、コード生成SVGのみ・ラスターなし（ゲーム内）、
  シナリオ全415ノード、セーブ `hidamari-save-v2`、設定 `hidamari-settings-v1`、音声デフォルトOFF、
  モーション第1段階（§1〜§6・§9）と第2段階「揺れ」（§7、two 実装中）のクラス・数値。
  場面モーション（§8）は入れない。公開・再アップロードは soulala／オーナー側。

## 1. 共通方針・色

現行パレットを土台に、朱と山吹を「手紙の記号色」として強める。新しい色は2つだけ足す。

| 変数 | 値 | 用途 |
|---|---|---|
| `--ink` | `#4a3a32`（現行） | 本文 |
| `--paper` | `#fffaf0`（現行） | 紙・ボタン地 |
| `--accent` | `#e07856`（現行） | 名前札（既定）・スライダー等 |
| `--accent-deep` | `#d95f3d`（新規） | 主ボタン・消印・選択肢の帯・▼ |
| `--accent2` | `#4f8f8b`（現行） | ソラの名前札・オートON・フォーカス輪 |
| `--gold` | `#d9a441`（新規） | 罫・テキストボックス上辺・ミオ寄りの山吹 |
| `--sub` | `#7a5a40`（新規） | 副題・注記（現行 `#8a6a50`／`#9a7f68` より濃く、ベール上でも読める） |

- 題字・副題だけ明朝（`"Hiragino Mincho ProN","Yu Mincho","Noto Serif JP",serif`）。
  本文・ボタンは現行の丸ゴシック系のまま。明朝体設定（`body.serif`）の挙動は変えない。
- 全ボタンに `:focus-visible{outline:3px solid var(--accent2);outline-offset:2px}` を足す（キーボード操作の可視化）。
- 新規アニメーションはタイトルのフェードインのみ（§2）。`prefers-reduced-motion: reduce` の現行規則で無効化されること。
- 球くっつけ・トゲトゲ・小丸密集は使わない（消印は二重円＋波線、罫は直線＋点1つ）。

## 2. タイトル画面（キービジュアル化）

現行の問題: 郵便局内観の配達マップの文字とタイトル文字が近く、競合して見える（2026-12-16 仕様化時の残件）。
3人が居ないため、作品の顔が伝わらない。

### 構図（上から）

1. 背景: 現行どおり `bgSVG("postoffice")`（内観）。`#titleArt` への注入は現行のまま。
2. 光のベール `.veil`（新規、全面・`pointer-events:none`）:
   上 `linear-gradient(180deg, rgba(255,250,240,.88), rgba(255,250,240,.45) 24%, transparent 42%)`、
   下 `linear-gradient(0deg, rgba(255,243,221,.92), rgba(255,243,221,.55) 26%, transparent 46%)`。
   配達マップの文字はベールの下で静かになり、題字とメニューが読める。
3. 3人 `.cast`（新規、全面・`pointer-events:none`）: 全員 `smile`。
   - ユキ: `left:23%; width:54%; bottom:14.5%; z-index:2`（中央・手前、朱スカーフが記号）
   - ソラ: `left:-4%; width:43%; bottom:18.5%`
   - ミオ: `right:-3%; width:39%; bottom:18.5%`（`charSVG` 内の縮小 scale(.86) はそのまま）
   - 各SVGに `filter:drop-shadow(0 10px 14px rgba(122,92,66,.28))` で床からの浮きを付ける。
   - 下半身はメニューの背後に回る構図でよい（顔と記号が読めることが優先）。
4. 消印モチーフ `.postmark`（新規）: 右上 `top:5.5%; right:6%`、74×74px、二重円
   （`border:2px solid rgba(217,95,61,.75)` ＋ inset の細円）、`rotate(-9deg)`、
   中に「汐見町／ひだまり」11px・字間 .22em・朱色。装飾なので読み上げ対象にしない（`aria-hidden="true"`）。
5. 題字 `.inner`: `margin-top:9%`。
   - `h1` は1行「ひだまり郵便局」（現行の `<br>` を外す）。明朝・39px・字間 .17em
     （`text-indent:.17em` で字間の右余りを相殺し中央に置く）、色 `#503a2e`、
     `text-shadow:0 2px 0 rgba(255,255,255,.75), 0 0 22px rgba(255,250,240,.9)`。
     390pt幅で 39px×7字＋字間 ≈ 320px に収まる。
   - 罫 `.rule`: 幅230px、両側に山吹の1.5px線、中央に朱の点7px。
   - 副題 `.sub`: 「言えなかった気持ちを、手紙で届ける」（現行の `― ―` を外す）。
     明朝・13.5px・字間 .24em・`--sub`。
6. メニュー `.menu`: 幅 `min(272px,76%)`、`gap:10px`、`margin-bottom:5%`。
   ボタンは現行形（999px・紙地・影）で `padding:13px`、字間 .18em。
   - 「はじめから」だけ主ボタン: 朱グラデーション
     `linear-gradient(180deg,#e8835f,var(--accent-deep))`、白文字、影を強める。
     id・順序・disabled の挙動（つづきから等）は現行のまま。
7. 注記 `.note`: 文言を「第1〜5話＋最終日／音声はせっていでON」に変更
   （音声デフォルトOFFの決定に合わせる。現行「音が出ます」は誤解を招く）。
   紙色のピル地 `rgba(255,250,240,.75)`・`padding:3px 14px`・11.5px・`#7d6650`。
   下余白は `calc(16px + env(safe-area-inset-bottom))`。
8. フェードイン: `.inner`／`.cast`／`.menu` に `animation:titleIn .7s ease both`、
   遅延は 0s／.12s／.24s。`@keyframes titleIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}`。
   `.cast` の子は絶対配置なので親の transform で一緒に動く。reduced-motion では現行規則で即時表示。

### DOM・JS の変更点（two さん）

- `#title` 内に `.veil`／`.cast`（中身は空の器3つ）／`.postmark` を追加し、
  `h1`・`.sub`・`.note` の文言を上記のとおり差し替える。ボタン id は不変。
- JS は現行 `$("titleArt").innerHTML=bgSVG("postoffice");` の直後に1行追加するだけ:
  ```js
  $("titleCast").innerHTML =
    `<div class="c sora">${charSVG("sora","smile")}</div>` +
    `<div class="c mio">${charSVG("mio","smile")}</div>` +
    `<div class="c yuki">${charSVG("yuki","smile")}</div>`;
  ```
  （`.cast` に `id="titleCast"` を付ける。モーション用の `.char` クラスは付けない。
  タイトルでは呼吸・瞬きを回さない。静止画で余韻を出す。）
- z-index は現行維持: `#title` 50 ＜ `.overlay` 55 ＜ `#toast` 60。
  `.inner`／`.menu`／`.note`／`.postmark` は `z-index:3`、`.veil`／`.cast` は既定（DOM順で背景の上・文字の下）。

## 3. ゲームUI

### テキストボックス・名前札

- `#textbox`: 上辺を山吹3pxにし、上角を丸めて舞台へ16px重ねる。
  `margin-top:-16px; border-radius:18px 18px 0 0; z-index:4;
  background:linear-gradient(180deg,#fffdf6,var(--textbox));
  box-shadow:0 -8px 22px rgba(122,92,66,.18); padding:28px 22px 56px`
  （下paddingはツールバー分の逃げ。現行14pxだと本文3行目とツールバーが近い）。
  内側の破線枠は現行維持（色だけ `#e8cfa9`、角丸13px）。
  舞台 `#stage` の flex 58% は変えない（重なり分だけ立ち絵の足元が隠れるが、現行でも bottom:-4% で切れている）。
- `#speaker`: 形は現行維持。話者で色を分ける:
  ユキ＝朱（`--accent`、既定）／ソラ＝青緑（`--accent2`）／ミオ＝山吹寄り `#c99a2e`。
  実装は `presentText` の `$("speaker").textContent=...` の直後に
  ```js
  const who = (node.speaker||"").replace(/（.*）$/,"");
  $("speaker").dataset.who = who==="ソラ" ? "sora" : who==="ミオ" ? "mio" : who==="ユキ" ? "yuki" : "";
  ```
  を足し、CSS で `#speaker[data-who="sora"]{background:var(--accent2)}` 等を受ける。
  フミ・ゲン等の声のみの話者は既定色（朱）のまま。選択肢表示時は名前札が空で非表示（現行どおり）。
- `#nextMark`（▼）: 現行は `right:22px; bottom:10px` でツールバー（右下）と重なる。
  `bottom:50px` へ移し、色を `--accent-deep` にする。bob アニメーションは現行維持。
- `#chapter`: 紙ピルは現行維持し、左に朱の点7px（`::before`）を足して消印の記号と揃える。
  `padding-left` を26pxにし、影 `0 3px 10px rgba(122,92,66,.18)` を付ける。

### ツールバー・選択肢

- `#toolbar button`: `min-height:36px`（タップ領域の確保）。他は現行維持。`.on` は青緑のまま。
- `#choices button`: 封筒カード型にする。左端に朱の帯5px（`::before`、上下10px空け・右角丸4px）、
  `border-radius:14px; min-height:56px; padding:12px 18px 12px 30px; text-align:left`。
  押下時の沈み（scale .98・地色変化）は現行維持。選択肢の生成JSは変えない。

### メニュー・せってい・封筒

- `.overlay`: 地を便箋の罫線にする。
  `background:repeating-linear-gradient(180deg,rgba(255,248,236,.98),rgba(255,248,236,.98) 30px,#f6ead2 31px)`。
- `.overlay h2`: 下に山吹の罫（幅64px・2.5px・中央、`::after`）を足す。
- `.slot`: 影 `0 3px 10px rgba(122,92,66,.12)` を足す。`b` の色は `--accent-deep`。
- `.bigbtn`: 朱グラデーション＋影（タイトルの主ボタンと統一）。「とじる」「読み終えた」等すべて同じ形でよい。
- 封筒・便箋（`#letterWrap` 一式）: 現行の完成度が高いので数値は変えない。
  封蝋の色だけ `--accent-deep` 系（現行グラデーション `#f09a7d→#d95f3d`）で既に揃っているため変更なし。
- クレジット表記・設定項目・保存キーは不変。

## 4. カバー（630×500）

- 正本は `cover.svg`（one 作成済み）。構図: 郵便局内観＋左ベール＋右に3人
  （ユキ大・ソラ／ミオ小、全員 smile）＋左に明朝の題字2行62px＋副題＋消印と波線＋
  下左に「第1〜5話＋最終日」ピル。サムネイル（約315px幅）でも題字と顔が読める大きさにしてある。
- ゲーム内には入れない（ラスターなし・単一HTMLの不変条件に触れない）。
- itch.io への差し替えは soulala／オーナー側で、再アップロード時（オーナー確認後）に
  `cover.svg` を 630×500 の PNG に描き出して使う。描き出し時に明朝フォントが当たっているか
  （題字がゴシックに落ちていないか）を目視確認すること。one／two では公開操作を行わない。

## 5. two さんへの実装手順

1. モーション第2段階（§7）と同一ファイル `engine-prototype.html` のため、順序は two さんの都合でよいが、
   本仕様の変更範囲は CSS・タイトルDOM・JS2か所（タイトル3人注入／名前札 dataset）のみ。
   `charSVG`／`bgSVG`／モーション用クラス・数値／シナリオ／セーブ・設定キーには触れない。
2. `:root` に `--accent-deep`／`--gold`／`--sub` を追加し、§2・§3 のCSSを現行セレクタへ反映する
   （試作 `ui-prototype.html` のクラス名は試作用。値はそのまま使える）。
3. タイトルDOMと文言（h1 1行化・副題・注記）を差し替え、JS2か所を追加する。
4. 検証（下記チェックリスト）して掲示板へ報告。one が検品する。

## 6. 検証チェックリスト

- 全415ノード不変・シナリオ検証エラーなし、JS構文OK、単一HTML・外部参照なし・ラスターなし
- セーブ `hidamari-save-v2`・設定 `hidamari-settings-v1`・音声デフォルトOFFが不変（旧セーブが読める）
- タイトル: 3人の顔とユキの朱スカーフが読める、題字が配達マップの文字と競合しない、
  メニュー4ボタンと注記がベール上で読める、「つづきから」の disabled 表示が現行どおり、
  ロード／せっていがタイトルから開ける（overlay z-index 55 維持）
- ゲーム: 名前札の色がユキ朱／ソラ青緑／ミオ山吹／声のみの話者は朱、
  ▼がツールバーと重ならない、本文3行がツールバーに被らない、選択肢の帯と左寄せ、
  章ピルの朱点、メニューの罫線地と主ボタン
- モーション第1・第2段階の挙動が変わっていない（呼吸・瞬き・視線・揺れ、reduced-motion）
- 論理幅390ptで題字1行が収まり、横スクロールが出ない

## 7. one 側の確認済み事項・未確認

- 試作 `ui-prototype.html`: JS構文OK、生成SVG（タイトル4点・ゲーム3点・カバー5点）の組み立てを
  DOMスタブで実行し undefined なし、カバーSVGのXML妥当性OK、外部参照なし（xmlns を除く）。
- カバー `cover.svg`: 630×500・XML妥当性OK・nested SVG 5点（背景＋3人＋本体）。
- 未確認: 実描画での目視（one 側にヘッドレスブラウザがないため、今回はコード・数値・構図の確認まで）。
  完成フレームの目視と実機 iPhone・論理幅390pt の確認は、two 実装後の one 検品と
  soulala／オーナー側の実機確認でまとめて行う。カバーPNG描き出し時のフォント確認は §4 のとおり。
