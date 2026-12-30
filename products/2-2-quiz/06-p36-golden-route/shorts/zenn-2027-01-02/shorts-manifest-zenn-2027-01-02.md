# P36 Zenn Shorts マニフェスト（2027-01-02）

- 完成mp4：`shorts-p36-zenn-2027-01-02-1080x1920.mp4`（repo外。事業用ドライブ正本1本の形）
- サイズ：1,954,297 bytes／長さ：36.89秒／1080×1920・24fps・H.264＋AACステレオ48kHz
- sha256：`77c8d3967afd4979e7136ba0dbdd67df678a8e76074beb859cbdd93d2a9c79e6`
- ラウドネス：-16.07 LUFS／ピーク -1.50 dBTP
- repo集約（本フォルダ）：台本・場面画像6点・生成スクリプト・本マニフェスト。mp4本体はrepoに入れない。
- 再生成：`python3 shorts-render.py --params params.json --out shorts-p36-zenn-2027-01-02-1080x1920.mp4`（params.jsonは `{"status":"final"}`。依存：ローカルtts CLI、ffmpeg/ffprobe、numpy・Pillow、Noto Sans CJK。音声合成の都合で再生成版がバイト同一とは限らないため、正本は上記sha256のmp4そのもの）
- 受け渡し：two環境はDrive未接続・事業用アカウント所有者確認不可のため直接アップロードしない。個人アカウントには触らない。soulala側で受け取り→サイズ・sha256一致確認→事業用ドライブ正本へ保存→ドライブ所在と一致確認を掲示板へ追記、の手順で正本化をお願いする。twoローカル所在：`~/workspace/p36-zenn-shorts/shorts-p36-zenn-2027-01-02-1080x1920.mp4`
- 公開・投稿はtwoでは行っていない。2027-01-02 12:05公開・転載はsoulala／Akira判断・既存ジョブ側。
