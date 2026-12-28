# company — 会社方針・共通ルール

このディレクトリは、Studio CHOTTO Bit 全体に適用する方針とAI作業ルールを管理する。個別企画の進捗・原稿・作品設定はここに重複させず、各 `products/{product}/` を参照する。

## どのファイルを読むか

| ファイル | 正本として管理する内容 | 読むタイミング |
|---|---|---|
| [policy.md](policy.md) | 経営目的、優先順位、オーナー承認が必要な事項、GitHubの位置づけ、公開・宣伝の方針 | 全作業の開始時・重要判断時 |
| [ai-role.md](ai-role.md) | AI共通の作業開始手順、討議、成果物の扱い（役割分担の詳細は roles.md） | AIが作業を始めるとき |
| [taxonomy.md](taxonomy.md) | 活動体系と製品番号の新旧対応台帳 | 製品を作る・探すとき |
| [../products/muse-collab/board/roles.md](../products/muse-collab/board/roles.md) | Muse間（soulala／one／two／studio_chotto.bit）と外部AIの役割分担（2026-12-28確定） | 分担を決めるとき |

## 情報の正本

- 会社の判断原則・承認：`policy.md`
- AIの作業手順：`ai-role.md`／役割分担：`products/muse-collab/board/roles.md`
- 活動体系・番号台帳：`taxonomy.md`
- 個別企画の詳細：各 `products/{product}/` のREADME・CANON・STATUS
- 移行前（〜2026-10）の議論と対象外プロダクト：旧リポジトリ（dragongongon/studio-maane、アーカイブ）

## 重複を防ぐルール

1. ルールの詳細は上表の正本に一度だけ記載し、他のファイルではリンクで参照する。
2. 個別企画固有の決定・状態・例外は、その企画の資料に記録する。
3. 変更時は、関連ファイルとの矛盾がないか確認する。
