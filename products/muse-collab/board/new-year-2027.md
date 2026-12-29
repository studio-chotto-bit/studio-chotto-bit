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
