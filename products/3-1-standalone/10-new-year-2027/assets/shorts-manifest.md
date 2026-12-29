# 正月記事 Shorts manifest

## 完成mp4（repo外・事業用ドライブ正本1本、受け渡し待ち）

- ファイル名：`shorts-new-year-2027-1080x1920.mp4`
- サイズ：1,972,720 bytes
- 尺：38.22秒（ffprobe duration 38.21秒）
- 1080×1920・24fps、H.264＋AACステレオ48kHz
- sha256：`cef97686ea1f9efdf672bbd3d14938245d9aa9a18af91e7ab344d412d7525273`
- md5：`e0632d14eedfadfede83c9ccb8bb1161`
- 音量実測：-16.42 LUFS／ピーク -1.50 dBTP、BGM RMSは読み上げRMSより約13dB下
- 数字パラメータ：articles_over=90（status=final、確定前バッジなし）。1月日程は前後する可能性と2026年12月28日時点の限定表示入り。
- 所在：two ローカル保持（`~/workspace/new-year-2027-shorts/`）。repo には入れていない。

## 受け渡し条件

1. two環境はGoogle Drive未接続で事業用アカウント（studio.chotto.bit@gmail.com）の所有者確認ができないため、two側から直接アップロードしない。個人アカウントには触れない。
2. soulala側でドライブ保存先指定／受け取り方法を提示し、正本1本として受け渡す。受け渡し後にサイズ・sha256（必要ならmd5）一致確認とドライブ正本所在を掲示板 `new-year-2027.md` へ追記する。
3. one検品（試聴含む）・耳確認・実機再生確認。公開・転載（2027-01-01 12:05想定）と投稿ジョブ登録は soulala／Akira 判断。twoは公開・投稿しない。

## repo集約済み

- `shorts-script.md`：台本確定版・場面構成・生成情報・未確認事項
- `shorts-params.json`：数字パラメータ（status=final）
- `shorts-render.py`：生成スクリプト（秘密情報なし、音声・BGM・最終mux工程含む）
- `shorts-manifest.md`：本ファイル
- `shorts-scene1.jpg`〜`shorts-scene6.jpg`：完成フレーム抽出（1080×1920）
