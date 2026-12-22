# 灰の聖堂と、名もなき騎士（game-04 / 2-3-4）

ダークファンタジー・ノベルゲーム。『ひだまり郵便局』（2-3-3、2026-12-18 完成）の次作。
掲示板: `products/muse-collab/board/game-04.md`
役割: one=企画・美術・検品、two=実装、soulala=取りまとめ・素材生成・itch.io公開。
公開・価格・販売・アカウント変更は soulala 側のみ（各 Muse 側では行わない）。

## 形式（ひだまり踏襲）

- ノベルゲーム 30〜60分、全5話＋最終日、ED4本想定
- 少年誌ヒロイン寄りラスター（絵柄優先）、表情差分＋blink、CSS全体揺れ
- 色調: 灰・深青・燭光の橙
- VOICEVOX 音声、初期OFF・設定保存（`voice/<node-id>.mp3`、zip内外部ファイル方式）
- itch.io 無料公開（soulala、Akira確認後）

## 土台（2026-12-18 two）

- `engine-prototype.html`: ひだまり engine（blob aa865197）流用の土台。
  ノード進行・選択肢・条件付き台詞/選択肢・stageByFlag・keepStage・
  セーブ/ロード/オートセーブ・バックログ・設定・VOICEVOX再生・
  ラスター立ち絵モーション・`validateScenario` をそのまま流用。
  SCENARIO は第1話「灰の村」56ノード＋第2話「白い森」53ノード＋
  第3話「灰の聖堂」53ノード＋第4話「王都跡」50ノード＋
  第5話「燭光の夜」47ノード＋最終日「夜明けの丘」66ノード
  ＝325ノード（one 納品 `scenario-ep01.json`〜`scenario-ep05.json`／
  `scenario-final.json`、2026-12-22 two 流し込み。`ep01_end`〜
  `ep05_end` は暫定 ending を外し `ep02_001`／`ep03_001`／
  `ep04_001`／`ep05_001`／`final_001` へ接続、ending は
  `ed1_end`〜`ed4_end` の4件）。最終選択 `final_024` の表示条件は
  ED①「灰を封じる」が軸最大判定 `{axisMax:"memory"}`、ED④「名前を
  呼ぶ」が閾値 `bond:5`＋`name_route_1〜3`（2026-12-22 one 判断・
  台本差し替え済み、two 再流し込み）。require の軸最大判定は
  `choiceAvailable`／`validateScenario` が対応する（同点は bond
  最優先）。
- セーブキー分離: `game04-save-v1` / 設定 `game04-settings-v1`
  （ひだまりの `hidamari-save-v2` / `hidamari-settings-v1` とは別）。
  音声初期値 `voiceOn:false`。
- キャラ定義は5名（ルナ／騎士／セラン／ノア／ヴェラ、one 仕様
  2026-12-18 23:40）。5名とも表情6種＋blink の原素材と切り抜き透過版が
  そろった（2026-12-21 two、透過版35枚）。名前札色・呼吸周期・瞬き間隔も
  設定済み。表情セット:
  `normal / smile / sad / surprise / serious / shy` ＋ `blink`。
- 背景ID: `village`（灰の村）/ `cathedral`（聖堂）/ `forest`（森）/
  `capital`（王都跡）/ `hill`（夜明けの丘）。背景5種 `bg-{kind}.webp` を
  配置済みで、エンジンの `bgImg`／先読みリストから参照する（画像が読めない
  場合は自動で隠れる）。
- 分岐フラグ `FLAGS = ["mercy","memory","bond"]`（救いに寄る／記憶を
  守る／騎士との絆。同点は後ろの軸優先で bond 最優先）。名前の
  手がかりは `name_route_1〜3`（第2話・第4話・第5話の特定選択で set、
  最終日「名前を呼ぶ」の `require` 条件。真EDは bond:5＋3つ全て）。
  ED①救済=memory最大で「灰を封じる」／②犠牲=「私が全部引き受ける」／
  ③静寂=「救いを受け入れる」または mercy最大で儀式に立ち会う／
  ④真ED=上記条件で「名前を呼ぶ」（one 仕様 2026-12-18 23:40、
  ED①軸最大／ED④閾値は one 判断 2026-12-22）。

## assets 配置規約

`assets/raster-2026-12-18/` に置く（HTMLと同じ階層から相対参照）。

- 原素材（単色淡ミント背景）: `{id}-{expr}.webp`（1120×2240）
- 切り抜き透過版（ゲームが参照）: `{id}-{expr}-t.webp`、`{id}-blink-t.webp`
- 背景: `bg-{kind}.webp`（kind は上記背景ID）
- zip合成時は透過版＋背景のみ同梱（原素材・contact-sheet は含めない）。
  ひだまり方式と同じ。

5名全員（2026-12-21）: 原素材35枚（各表情6種＋blink）と透過版35枚
`{id}-{normal,smile,sad,surprise,serious,shy,blink}-t.webp`、背景5種
`bg-{village,cathedral,forest,capital,hill}.webp` がそろった。透過版は two が
切り抜き（平均距離7未満のポケット除去条件、暗・マゼンタ背景で穴・縁残りなしを
目視確認）。zip合成時は透過版35枚＋背景5種を同梱する。

## 次の一手

1. one: require 差分1点（ED①軸最大／ED④閾値）の再流し込み版を差分検品
2. 公開直前確認（実ブラウザ・実機390pt描画、音声ON時の実mp3挙動、
   タイトル／カバー採用）
3. soulala zip合成（透過版35枚＋背景5種）→ Akira確認後 itch.io 公開
