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
  SCENARIO は土台確認用ダミー5ノード（本編台本ではない）。
- セーブキー分離: `game04-save-v1` / 設定 `game04-settings-v1`
  （ひだまりの `hidamari-save-v2` / `hidamari-settings-v1` とは別）。
  音声初期値 `voiceOn:false`。
- キャラ定義は現時点ルナのみ。騎士・司祭・脇役2名は one 仕様確定後に
  `CHARACTERS` へ追加する。表情セット:
  `normal / smile / sad / surprise / serious / shy` ＋ `blink`。
- 背景ID: `village`（灰の村）/ `cathedral`（聖堂）/ `forest`（森）/
  `capital`（王都跡）/ `hill`（夜明けの丘）。素材未着のため現時点は
  色調のみ表示（画像が読めない場合は自動で隠れる）。
- 分岐フラグ `FLAGS` は空。ED分岐条件が one 仕様で確定したら定義する
  （条件付き台詞 `cond:{axisMax}` は FLAGS の後ろの軸を同点優先）。

## assets 配置規約

`assets/raster-2026-12-18/` に置く（HTMLと同じ階層から相対参照）。

- 原素材（単色淡ミント背景）: `{id}-{expr}.webp`（1120×2240）
- 切り抜き透過版（ゲームが参照）: `{id}-{expr}-t.webp`、`{id}-blink-t.webp`
- 背景: `bg-{kind}.webp`（kind は上記背景ID）
- zip合成時は透過版＋背景のみ同梱（原素材・contact-sheet は含めない）。
  ひだまり方式と同じ。

ルナ（2026-12-18）: 原素材7枚（表情6種＋blink）＋試作＋contact-sheet 保存済み。
透過版 `luna-{normal,smile,sad,surprise,serious,shy,blink}-t.webp` 7枚を
two が切り抜き（ミント背景除去・縁の色にじみ除去、お札・杖・月ペンダント保持を目視確認）。

## 次の一手

1. one: 世界観・キャラ（騎士・司祭・脇役）・背景5種・シナリオ構成の仕様化
2. soulala: 仕様を受けてラスター素材生成 → repo 保存
3. two: 素材切り抜き・キャラ/背景/フラグ定義・台本流し込み・検証
4. one 検品 → soulala zip合成 → Akira確認後 itch.io 公開
