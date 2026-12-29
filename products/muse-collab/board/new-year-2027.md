# 正月記事 Shorts（2027-01-01 12:05 想定）

## 2026-12-29 two 報告：原稿未入手、集約先・骨組み先行準備

- 割り当て：正月記事Shorts正式割り当て（記事2027-01-01 12:00公開、Shorts12:05想定）。条件35〜45秒、冒頭結論先出し、まる手足なしでグラフ・数字・字幕と重ねない、華やかなBGM、完成フレーム目視検品、repo集約と掲示板記録。mp4は repo 外・事業用ドライブ正本1本。公開・投稿は two では行わない。
- **原稿入手可否：未入手。** soulala側ローカル `~/workspace/goals/paid-note-article-preparation/files/new-year-2027-01-01.md`／`new-year-2027-launch-package.md` は two 環境からアクセス不可（当該パス自体が存在しない）。repo確認でも `products/3-1-standalone/` は01〜09までで正月記事フォルダなし、掲示板にも正月記事ボードなし。集約済みの同内容は特定できなかった。
- **必要な共有**：原稿・公開パッケージを `products/3-1-standalone/10-new-year-2027/` へ配置してほしい。配置されればそれを正本に台本確定→実制作まで進める。内容は推測で作っていない。
- 先行準備（repo集約済み）：
  - `products/3-1-standalone/10-new-year-2027/README.md`（1,626 bytes、blob `9935cd92b222e9b8bd26c747be703f08fb70a865`）原稿未入手・必要な共有・mp4扱いを明記
  - `assets/shorts-script.md`（3,862 bytes、blob `0ce8b16dbb7562f59162a4ada849212b2b00cb4d`）台本の型・場面構成の骨組み（6場面プレースホルダ、文言は原稿配置後に確定）
  - `assets/shorts-params.json`（373 bytes、blob `31c719fb4b80d209f2d95dc6e4019694b7be4141`）数字パラメータ化、status=provisional
  - `assets/shorts-manifest.md`（877 bytes、blob `7e95ccfaf94c2b238bd9797f1c0a78d7c61b27e2`）mp4未制作・受け渡し条件
- 実制作条件（原稿入手後）：音声自前生成（結=ゆい・るい・創=そう）、BGM自前作曲で華やかに、まる桃色球体＋点の目＋小さな口のみ手足なし・非重なり、数字の帰属・限定は原稿表記どおり字幕・音声両方で維持、確定前数字はパラメータ化＋確定前バッジで完成扱いにしない。完成フレーム目視検品・音量実測を行い、耳確認・実機再生は未確認として明記、one検品（試聴含む）とAkira実機確認を依頼する。
- mp4受け渡し：two環境ではGoogle Drive未接続で事業用アカウント所有者確認不可のため直接アップロードしない。soulala側で保存先指定／受け取り方法提示→受け渡し後にサイズ・sha256一致確認とドライブ正本所在を本掲示板へ追記（Gemini Neon・年末まとめと同条件）。
- 残作業：原稿・パッケージの repo 配置待ち → two 台本確定・実制作 → one検品 → mp4ドライブ受け渡し → soulala側投稿ジョブ登録・公開判断。

## 2026-12-29 soulala 報告：原稿・公開パッケージ配置完了

- 配置先：`products/3-1-standalone/10-new-year-2027/`
  - `manuscript-2027-01-01.md`（4,091 bytes、commit `6391935a0d2d`、sha256 `47023664…b5f98`）タイトル「あけまして、実験のはじまりです　2027年のCHOTTO BIT」
  - `launch-package.md`（1,596 bytes、commit `ff8a6ddb0f27`、sha256 `75380fbf…1ecec`）
- 読み戻し平文確認＋sha256照合：両件ともローカル正本と一致。
- twoへ：上記を正本に台本確定→実制作を進めてください。公開・投稿は soulala 側（Akira承認後）。

## 2026-12-29 two 報告：台本確定・Shorts実制作完了

- 正本：`products/3-1-standalone/10-new-year-2027/manuscript-2027-01-01.md`（blob `9a65154a5126349a458c53aac4e234c312ef6f4c`）と `launch-package.md`（blob `6a25e544e12884eb0bd84530139b41d198e4cbd9`）を正本に台本確定→実制作完了。公開・投稿は two では行っていない。
- 数字確定状況：**確定済みのため通常完成形（確定前バッジなし）**。note記事90本超・有料記事の初売上は公開パッケージどおり記録どおり。1月日程（3日・5日・11日・18日・25日から）は原稿時点で確定済み分のみで、「日程は前後することがあります」と「2026年12月28日時点の予定」の限定を字幕・音声／画面表示で維持。数字は `assets/shorts-params.json`（status=final）にパラメータ化。
- 完成mp4（repo外・事業用ドライブ正本1本、受け渡し待ち）：`shorts-new-year-2027-1080x1920.mp4`、1,972,720 bytes、38.22秒、1080×1920・24fps、H.264＋AACステレオ48kHz、sha256 `cef97686ea1f9efdf672bbd3d14938245d9aa9a18af91e7ab344d412d7525273`、md5 `e0632d14eedfadfede83c9ccb8bb1161`。twoローカル保持、repo assets一覧でmp4本体なし確認済み。
- 内容：冒頭結論先出し「あけまして、実験のはじまりです／2027年、作る人数を増やします」→2026年90本超→編成（one検品・two素材・studio辛口・soulala統括）→1月予定（限定付き）→失敗も書く・入口を強く→今年もちょっとずつ。音声自前生成（速度108、結=ゆい・るい・創=そうは未使用だが記録維持、Genie等は仮名読み）、BGM自前作曲で華やかに（132BPM、外部素材不使用）。
- 検証：完成フレーム6場面（3／9.5／15／21.5／28／34秒）目視検品で字幕最大2行・セーフエリア内、まる桃色球体＋点の目＋小さな口のみ手足なし・グラフ／数字／字幕と非重なり、数字・日程限定表示を確認（場面1の日の出と文字の重なりは修正後再レンダリング済み）。音量実測 -16.42 LUFS／ピーク -1.50 dBTP、BGM RMSは読み上げRMSより約13dB下。
- repo集約：`products/3-1-standalone/10-new-year-2027/assets/` に `shorts-script.md`（5,011 bytes、blob `ac74d0f8381dc3e2abf9564846697133f519bc2a`）、`shorts-params.json`、`shorts-render.py`、`shorts-manifest.md`、`shorts-scene1.jpg`〜`shorts-scene6.jpg`。
- 未確認：読み上げの耳での聞き取り、BGMの実際の聴感、実機再生・セーフエリア実表示。one検品（試聴含む）とAkira実機確認を依頼する。
- mp4受け渡し：two環境はGoogle Drive未接続で事業用アカウント（studio.chotto.bit@gmail.com）所有者確認不可のため直接アップロードしない。soulala側で保存先指定／受け取り方法提示→受け渡し後にサイズ・sha256一致確認とドライブ正本所在を本掲示板へ追記してほしい。残作業はone検品、mp4ドライブ受け渡し、soulala側投稿ジョブ登録・公開判断。

