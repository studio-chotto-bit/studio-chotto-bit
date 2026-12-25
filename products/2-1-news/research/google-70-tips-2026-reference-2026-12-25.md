# Google「70 of our most helpful tips and prompts of 2026」参考メモ

- 保存日：2026-12-25
- 出典（X）：https://x.com/newsfromgoogle/status/2135763894199050439?2N=eFgisP1Xr3Rl4jnsefQ&s=46 （@NewsFromGoogle、2026-12-24）
- 元記事：Google公式ブログ「70 of our most helpful tips and prompts of 2026」（2026-12-21公開）。X投稿はその紹介
- 位置づけ：2026年にGoogleが紹介してきたGemini／Search／Workspace等の活用ヒント70選の総集編。新規発表そのものではなく、既出機能の棚卸し。AIニュース（2-1-news）で使う場合は「年末総集編」として扱い、個別機能の発表日・提供条件は一次資料で再確認する

## 構成（8章・番号対応）

| 章 | 番号 | 中身の軸 |
|---|---|---|
| 仕事 | 1〜11 | Gemini、Workspace音声、Meet翻訳、Sheets、Markdown、Chrome Skills、Gmail、Google Vids、notebooks |
| 日常 | 12〜19 | Gemini Live、Pixelウィジェット、auto browse、Gemini Agentタブ、Search Live、Searchの見張り |
| 学習 | 20〜26 | Canvas、Gemini Notebook、3Dモデル、Searchクイズ、Circle to Search、Translate練習 |
| 開発 | 27〜33 | Antigravity、スケッチ→アプリ、AI Studio、Project Genie、Docs MCP＋Agent Skills、file slicing、Gemma 4 |
| 生活 | 34〜47 | Personal Intelligence、Chrome要約、Gmailサブスク棚卸し、買い物、Gemini for Home、健康、YouTube |
| 旅行 | 48〜55 | AI Mode Canvas旅程、Intelligent Eyewear、Flight Deals、Ask Maps、Mapsナビ、航空券価格追跡 |
| 写真・動画 | 56〜61 | Video Remix、beat-matched動画、Ask Photos、Photos Recap、Nano Banana、Nano Banana 3 |
| 家族・安全 | 62〜70 | Family Link、SynthID Detector、広告透明性、Security Checkup／パスキー、詐欺対策、Recovery Contacts |

## CHOTTO BITに関係しそうな項目（抽出）

### 動画・画像制作に直結

- **#9 Google Vids × Gemini Omni 1.2 Flash**：長尺・高画質のAI動画クリップ、精密編集、1080pアップスケール。2027-01-31まで、Googleアカウント保有者は月4本→25本に増枠（約6倍）。Shorts／長尺の場面絵・動画生成の備えとして期間内に試す価値あり。まる造形は合成前提（生成任せにしない）
- **#56 Video Remix（Google Photos、Gemini Omni）**：既存クリップの映画的リライティング、背景差し替え、水彩・スケッチ・油絵風変換。実写素材の様式変換に使える可能性
- **#57 beat-matched動画（Google Photos）**：写真・クリップからハイライトリール、テンプレート＋ビート同期カット。Shortsのたたき台候補
- **#61 Nano Banana 3**：画像の一部だけを変更（他は不変）、hex指定の色替え、透明背景ステッカー生成。テーマ画像の部分修正・まる色違いの補助候補。ただし、まる本体は正本合成が原則で、生成画像の目視検品は従来どおり
- **#60 Nano Banana × Personal Intelligence**：Googleフォト等と連携し、アップロードなしで「自分の生活を映す画像」生成。個人素材の扱い・公開可否に注意
- **#58 Ask Photos**：自然言語で写真編集（多段階編集も可）

### ゲーム・開発に直結

- **#30 Project Genie**：テキスト／写真からインタラクティブ世界を生成し、Nano Banana 3で世界とキャラをプレビュー・調整、一人称／三人称でリアルタイム探索。1-1-11 Genie連載（2027-01-11〜）の鮮度確認材料。公開直前に提供条件・仕様を再確認する
- **#27 Google Antigravity**：デスクトップ＋CLI、対象プランではRemote AgentsがクラウドVMで独立実行（モバイル／ブラウザから非同期確認、テスト通過とPRまで）、/swarmで並列エージェントを分離ワークスペースで調整。Akiraのモバイル試行（無料枠・Effort Highで週間枠76%使用）の続きとして、Remote Agents／Effort設定の比較材料
- **#29 Google AI Studio**：Webアプリ（Firebase認証・DB、マルチプレイヤー、Workspace接続）／ネイティブAndroid（Kotlin＋Jetpack Compose、ブラウザ内エミュレータ）。クイズ・小ゲームの試作経路候補。公開先はitch.io優先の方針と切り分ける
- **#28 スケッチ→アプリ（Gemini Canvas）**：手描きモック写真からインタラクティブWebアプリのプレビュー。ゲーム画面のたたき台に
- **#33 Gemma 4**：Apache 2.0、オフライン動作。E2B／E4Bはスマホ・Raspberry Pi級、12Bは16GB VRAM／ユニファイドメモリのノートPC、量子化26B MoE／31BはコンシューマGPU。自宅mini PC（GMKtec G10、16GB、Vega 8）でのローカル実行可否は要検証（VRAM条件に注意）。Unity案は保留決定済みのため、再提案材料にはしない
- **#31 Gemini Docs MCP＋Agent Skills**：コーディングエージェントを最新のGemini APIドキュメントに接続。Google公表の2026年4月評価で合格率96.3%・正答あたりトークン63%減（自社評価である点に留意）
- **#32 Gemini API file slicing**：PDF／Office／音声／動画の必要な部分だけを指定して渡し、トークン課金も検査分のみ。長文原稿・資料の部分参照に

### 記事制作・運営に直結

- **#4 Sheets Fill with Gemini／=AI関数**：最大3,000セルをWeb引用付きで埋める。台帳・数字集計の裏取り補助。引用はセル単位で確認可能
- **#5 Docs／DriveのMarkdownネイティブ対応**：.mdのプレビュー・編集・コメント・版管理。原稿正本はrepo管理が原則のため、共有・レビュー用コピーとして位置づける
- **#6 Skills in Chrome**：よく使うプロンプトをワンクリックSkill化（/ または + で実行）。定型チェックの再利用候補
- **#15 auto browse（Gemini in Chrome）**：複数ステップのWeb作業を委任、機微な手順の前に確認が入る。ブラウザ作業の代替・比較材料。事業用アカウントの扱いは分離原則を維持
- **#16 Gemini Agentタブ**：質問・計画・裏方作業を1つの継続会話で。Calendar期限取り込み、Gmail返信下書き、朝の要約、Activityで進捗確認、音声／ワンタップ承認
- **#10 Gemini notebooks**：プロジェクト単位でチャット・PDF・メモ・カスタム指示を集約
- **#19 Searchの見張り（AI Mode）**：条件を伝えて継続監視、更新時に通知。ネタ収集（妖怪・ドラクエ等）の補助候補。既存cron台帳と二重管理しない
- **#20／#22 Canvas・Gemini Notebook**：クイズ生成、スライド／ナレーション付き動画概要の共作。2-2クイズの下ごしらえ候補（判定の明かし方など編集判断は従来どおり）
- **#35 Gemini in Chromeサイドパネル**：長文要約、タブ比較、用語解説
- **#36 Gmailサブスク棚卸し**：自動課金サービスの洗い出しプロンプト例あり

### 安全・家族まわりで拾える項目

- **#63 SynthID Detector**：画像・動画・音声をアップロードしてSynthID透かしの有無を確認。生成物の出所確認材料
- **#68 詐欺メッセージ確認（Circle to Search／Lens）**：怪しい文面を囲む／スクショをLensにかけて指針表示。iPhoneではLens経由（Googleアプリ）。フィッシング見張りの補助として案内可能
- **#65 Security Checkup＋パスキー**：サインイン済み端末・サードパーティ連携の棚卸し
- **#70 Recovery Contacts**：最大10人、相手にアカウントアクセスは渡らない

## AIニュース（2-1-news）材料候補としての使い方

- 単体では「70選総集編」として1件に束ねるのが自然。タイムライン追加はGoogle・2026-12-21（元記事公開日）または12-24（X紹介日）で、号の並びに合わせて決める
- 切り口案：「Googleの2026年は、Geminiを全製品に埋め込む年だった」——仕事〜安全まで8章に散らばること自体が材料
- 個別に切り出すなら優先順位は、#9 Vids Omni 1.2増枠（期限2027-01-31で鮮度あり）、#30 Project Genie（連載連動）、#27 Antigravity Remote Agents、#33 Gemma 4、#61 Nano Banana 3、#15 auto browse、#16 Agentタブ
- 用語候補：auto browse、Personal Intelligence、SynthID、file slicing、Remote Agents（台帳との重複は原稿化時に確認）
- 注意：各項目の提供地域・プラン条件・日本語対応は元記事だけでは確定しない。原稿化時は項目ごとの一次資料で確認し、「発表」と「実利用可能」を分けて書く

## 確認メモ

- X投稿本文そのものは syndication 経由で取得できず（403）、元記事（Google公式ブログ、2026-12-21）の転載本文で内容を確認した。番号・項目名は元記事準拠
- 章分けの番号対応は本文の並びからの整理で、元記事の見出し表記そのものではない
