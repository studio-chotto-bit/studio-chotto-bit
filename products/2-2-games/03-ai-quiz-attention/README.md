# CHOTTO BITのAIクイズ Attention編

- 分類：2-2（ゲーム）第03弾
- 題材：連載『必要なのは、Attentionだけだった』（P30）
- 公開：itch.io に **Draft で登録済み**（2026-12-05、公開は未実施）
  - ページ：https://chotto-bit.itch.io/chotto-bitai-attention
  - 編集：https://itch.io/game/edit/5522890
- 形式：ブラウザゲーム（HTML、埋め込み 390×650、Mobile friendly 有効）

## ファイル

- `index.html`：ゲーム本体（正本は itch.io へアップロードした zip と同一内容）
- `assets/`：静止画3点＋モーション12点（第1弾と共通素材）
- `questions.md`：問題文（全5問・選択肢・正解・解説・元記事リンク・称号）

## 仕様

- 全5問・3択、選択肢は表示時にシャッフル
- 出題者：結（Q1・Q2）／るい（Q3・Q4）／創（Q5）
- 各問に正解発表・短い解説・元記事リンク
- 結果画面に正解数に応じた称号、Xシェアボタン、「もう一度遊ぶ」
- デザイン：生成りの余白＋モチーフのみのミニマル様式、スマホ幅390pt基準

## 更新手順

1. ローカルの正本（`index.html`／`assets/`）を編集する
2. zip化して itch.io の編集ページから差し替える（差し替え後は「This file will be played in the browser」の再チェックが必要）
3. このフォルダにも同じ内容を保存し直す
