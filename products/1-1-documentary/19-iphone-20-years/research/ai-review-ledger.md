# 1-1-19 iPhone 20年 外部AIチェック台帳

対象：『iPhoneは、なぜ20年で30億台になったのか』原稿4本（ep1/ep2/ep3/paid）
repo：products/1-1-documentary/19-iphone-20-years/manuscript/
登録：2026-12-22 23:48（Akira指示「各AIのチェックも忘れずにね」）

## 状態
- DeepReview：キュー先頭に登録済み（既存待ちなし）。次回前夜チェック2026-12-23 21:00で実行可。使用順 事業用→dev01→個人用。dev01は「Google sign-in required」継続中のため事業用優先。
- 外部AIチェック：未実施。全てブラウザ経路が必要なため、メイン担当のブラウザ作業で実施する。

## 各AIの経路（external_ai_review_delegation スキル準拠）
- ChatGPT：事業用プロファイル、プロジェクト「スタジオまあね」内で開始、repo URL渡し（Discussionは読めないことが多い）
- Gemini：URL読みが不安定。読めなければ原稿ファイル添付
- Qwen：GitHub URL直接読み可
- Claude：Haiku、統合1リクエスト、原稿＋fact-checkのみ
- Grok：iPhone内ブラウザ grok.com（事業用Googleサインイン済み）。クラウド不可
- Sakana：ブラウザ経路（到達可否は実施時に確認）

## 意見と採用判断
（実施後にここへ記録。指摘は原文照合してから採用／不採用と理由を書く）

| AI | 実施日 | 意見の要点 | 採用／不採用 | 理由 |
|---|---|---|---|---|
| ChatGPT | 未実施 | - | - | - |
| Gemini | 未実施 | - | - | - |
| Qwen | 未実施 | - | - | - |
| Claude | 未実施 | - | - | - |
| Grok | 未実施 | - | - | - |
| Sakana | 未実施 | - | - | - |
| DeepReview | 待ち（12/23 21:00） | - | - | - |

## サインイン確認（ブラウザ作業で実施、確認のみ・ログイン試行なし）
- 事業用 pe14578d7cc69 Google：未確認（2026-12-22 21:00前夜チェックでは正常）
- dev01 pe6d04724da34 DeepReview：「Google sign-in required」継続中（12/20〜22）
- 個人用（既定）Google：未確認（12/22 21:00では正常、既定アカウントは個人用）
