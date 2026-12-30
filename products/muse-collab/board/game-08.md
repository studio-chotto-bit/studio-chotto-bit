# game-08 OpenGame GCD全面活用ゲーム『まるの星祭りパレード』（試作）

2026-12-30 Akira指示「次はOpenGame GCDを全面的に使った、世界観の合うゲームをジャンル含めて提案して作って」。

## ジャンル3案と推奨
- A リズム＆パレード『まるの星祭りパレード』：多様な種族・職業が祭りに集まる理由が自然。ダンス20種超を拍判定に直結。既存RPGと被らない。**推奨・試作実装**
- B 3D対戦アクション『星屑アリーナ』：剣・格闘モーション活用。390ptタップでは窮屈で時渡りの戦闘と被る。
- C 店舗経営『異世界商店街』：職業の多様さは合うがダンス・戦闘モーションが余る。

## 試作
- 踊り手5体（Oriko Swanfold／Konomi Skyribbon／Mochi Sakurazaka／Yasmin Al-Qadir／Bo Liang）を公式APIから順に遅延取得。読み込み前は色付き人形で遊べる。
- ダンス各自別（samba／macarena／silly／jazz／ymca）＋happy_idle／cheering／jump。
- 60秒・BPM100、拍ごとに1人が光りタップ判定、コンボ、ドラッグでまる指揮者移動。
- まる造形厳守（ピーチ色球体＋点の目＋小さな口、手足なし）。
- 取得量：モデル全5体約67MB＋モーション約2MB。データセーバー時は取得せず2D表示、失敗時は人形のまま進行。
- ライセンス：素材同梱なし、実行時取得のみ、ホスト限定 characters.opengame.io。
- 成果物：~/workspace/your_files/opengame-new-game/proposal.md、hoshi-matsuri-parade.html
- 未確認：実機390ptでの見た目・fps・取得時間、three.js CDN到達性。公開・投稿はしていない。
