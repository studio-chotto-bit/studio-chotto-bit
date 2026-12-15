# 『ひだまり郵便局』音声クレジット・実装引き継ぎ（2026-12-16確定）

## クレジット表記（ゲーム内＋itch.io説明文の両方に必須）
音声：VOICEVOX:雨晴はう / VOICEVOX:白上虎太郎 / VOICEVOX:ずんだもん / VOICEVOX:冥鳴ひまり / VOICEVOX:四国めたん / VOICEVOX:九州そら / VOICEVOX:ちび式じい

## 確定キャスト（オーナー👍承認 2026-12-16）
- ユキ＝雨晴はう style10 speed0.97 pitch+0.03 intonation1.15（独白 speed0.92 intonation0.9 音量0.85）
- ソラ＝白上虎太郎 style12 speed0.98 pitch-0.04 intonation1.1
- ミオ＝ずんだもん style3 speed1.04 pitch+0.02 intonation1.3
- ナレーション＝冥鳴ひまり style14 speed0.94 intonation0.95
- フミ＝四国めたん style2 speed0.88 pitch-0.12 intonation1.0（電話は帯域制限300-3400Hz加工済み）
- ユリ＝九州そら style16 speed0.95 pitch-0.02 intonation1.05（電話同上）
- ゲン＝ちび式じい style42 speed0.95 intonation1.05

## ファイル方式
- zip内 `voice/<node-id>.mp3`（48kbps mono 24kHz、loudnorm -16LUFS、電話のみ帯域制限）
- `voice/manifest.json` に node-id→speaker/bytes
- 生成スクリプト `generate_voice.py`（話者+本文ハッシュキャッシュ、再開可能）
- 表示テキスト・415ノード・セーブ hidamari-save-v2 不変。章タイトル行は再生対象外（ファイルは生成済みでも鳴らさない）

## two実装要件
遅延読み込み＋次ノード先読み／設定「音声 ON/OFF・音量」／タップ送りで打ち切り／オートは音声終了+0.4秒／最初のタップ以降に再生／クレジット表示（タイトル下部 or せってい）
