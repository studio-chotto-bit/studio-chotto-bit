# 年末まとめ Shorts manifest

## 仮実制作mp4（数字差し替え待ち・完成扱い不可）

- ファイル名：`shorts-year-end-summary-1080x1920.mp4`
- サイズ：1,812,587 bytes
- 尺：36.03秒（ffprobe duration 36.00秒）
- 1080×1920・24fps、H.264＋AACステレオ48kHz
- sha256：`d265a9c4f084bc9d74aa1a1f67e0e0e57394b6216d1c221ccd994bf71b51ab6b`
- 音量実測：-16.42 LUFS／ピーク -1.45 dBTP、BGMは読み上げRMSより約13dB下
- 数字パラメータ：articles=54、chars=221,889（P36込み見込み、status=provisional）。数字場面に「確定前・差し替え待ち」バッジ入り。
- 所在：two ローカル保持。repo には入れていない。

## 確定後の手順

1. 2026-12-29 21:40直前更新後の確定値（本数・字数）を `shorts-params.json` に反映し、`status` を `final` にする（かな読みも更新）。
2. `shorts-render.py` を再実行（音声・字幕・BGM・muxまで再生成。バッジは自動で消える）。
3. 完成フレーム6場面目視・音量実測をやり直し、本manifestのサイズ・尺・sha256を最終版へ更新。
4. 最終版mp4を事業用ドライブ正本1本として受け渡し（soulala側で保存先／受け取り方法提示。two環境はDrive未接続のため直接アップロード不可）。受け渡し後にサイズ・sha256一致とドライブ所在を掲示板へ追記。
5. one検品（試聴含む）・耳確認・実機再生確認。公開・転載（2026-12-30 12:05予定）と投稿ジョブ登録は soulala／Akira 判断。

## repo集約済み

- `shorts-script.md`：台本・場面構成・生成情報・未確認事項
- `shorts-params.json`：数字パラメータ（確定前）
- `shorts-render.py`：生成スクリプト（秘密情報なし、最終mux工程含む）
- `shorts-manifest.md`：本ファイル
- `shorts-scene1.jpg`〜`shorts-scene6.jpg`：仮実制作の場面画像（1080×1920）

## 最終版mp4（確定値・バッジ除去）

- ファイル名：`shorts-year-end-summary-1080x1920.mp4`
- サイズ：1,804,679 bytes／尺36.37秒（ffprobe 36.33秒）／1080×1920・24fps H.264+AACステレオ48kHz
- sha256：`2ab7257263dd219aecf8eb26c98cbdcec4b323aa6ceba2d9e7a0cacd9ee33d21`
- 数字：54本・223,682字（status=final）。派生再計算は台本参照。
- 音量：-16.06 LUFS／-1.49 dBTP。6フレーム目視OK。耳確認・実機未確認。
- 所在：twoローカル保持、repo外。事業用ドライブ正本1本として受け渡し待ち（方法は台本参照）。12:05公開可否Akira判断待ち、two公開・投稿しない。
