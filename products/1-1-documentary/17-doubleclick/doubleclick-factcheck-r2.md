# 裏取りR2：Google DoubleClick 買収とアドテク判決（1-1-17）

- 実施：2026-12-06（統合役 Muse）
- 前提：R1（`doubleclick-factcheck-r1.md`）で確定済みの事実は再検証していない。本書は R1 末尾「原稿化の前に追加で当たるべき資料リスト」のうち、指定された8項目について一次資料に当たった結果。
- 方針：一次資料（裁判所文書・公式発表・規制当局文書）を優先し、ページ本文・原文を開いて確認したものだけを「確定」とする。引用は英語原文のまま抜き、ページ番号は各文書の印刷ページ番号による。
- 訂正事項：R1 では共同最終判決案を「Dkt. 1860/1861」としたが、正確には **Dkt. 1860 は開封命令（2026-09-16）**、**Dkt. 1861 が共同通知（2026-10-02）で、最終判決案の本文はその添付（Dkt. 1861-1、全41ページ）** である。

---

## 1. 是正意見書の原文（Dkt. 1858、2026-09-02、全106ページ）

### 確定した事実
- 意見書の結論部（p.105）：
  > "For the reasons explained in this Memorandum Opinion, the Court rejects Plaintiffs' proposals for structural remedies in the form of the divestiture of AdX, the open-sourcing of DFP's final auction logic, and the contingent divestiture of DFP Remainder. Most of the parties' proposed behavioral remedies, as modified by this Court, have been accepted."
- 冒頭の総括（p.3）：裁判所は構造的救済を「現実的でも必要でもない」とし、双方の重なり合う行動的救済（裁判所の修正付き）で十分だとした。
  > "the Court finds that structural remedies are neither realistic nor needed and that the parties' substantially overlapping behavioral remedies as modified in this Memorandum Opinion will be sufficient to "effectively pry open to competition" the ad tech markets that were injured by Google's unlawful conduct"
- 行動的救済で足りる根拠として、責任審理の証拠（他のパブリッシャー広告サーバーから AdX のリアルタイム入札にアクセスできれば競争が回復する）を示し、原告は「売却がなければ行動的救済が無効になる」ことを立証していないとした（p.37）。
  > "Plaintiffs have not shown that behavioral remedies will be ineffective without the requested divestitures."
  > "this Court, much like the Google Search court, finds Plaintiffs' divestiture proposal "a poor fit for this case," and declines to impose Plaintiffs' request for structural remedies."

### 売却を退けた理由づけ（判事の言葉）
1. **原告の動機は「不信」と「確実性への欲求」に帰着する**（pp.40-41）：
   > "the essence of Plaintiffs' rationale for seeking divestiture boils down to a lack of trust that Google will comply with an Order from this Court and an unrealistic desire for certainty."
   > "Lack of trust alone or desire for "guaranteed certainty" cannot justify divestiture."
   > "This Court is unaware of any court ever having required a remedy in an antitrust case to provide "guaranteed certainty.""
   - 原告側の「モグラ叩き（never-ending game of Whac-A-Mole）」という主張も引用されたうえで退けられている。
2. **AdX 売却は「理論上は単純で優雅」に見えて、実際は「信じられないほど煩雑で危険」**（p.45）：
   > "Although an AdX divestiture—in theory—seems like a "simple and elegant antitrust remed[y]," the evidence in the remedies phase shows that it would—in reality—be "incredibly messy and highly risky""
   - AdX はオープンウェブ・ディスプレイ以外の形式（アプリ、ネイティブ、インストリーム動画等）も取引し、AdX 顧客の一部はオープンウェブ・ディスプレイに使っていないため、売却は違反行為の範囲を超えて波及し、「不正に適合した（tailored）」救済にならない。
3. **買主が特定できなかった**（p.46）：
   > "Tellingly, during the course of the remedies trial, Plaintiffs failed to identify a viable AdX acquirer."
   - 関心を示した3社（Index Exchange、PubMatic、Kevel）はいずれも購入を確約せず、原告側の投資銀行専門家（Crisci）の意見も「初期の買主関心（initial buyer interest）」の有無にとどまり、売却が成功するかどうかには及ばなかった。Google 検索事件で原告が「多くの有力な買主」を掲げたのと対照的だと指摘。
4. **技術的実現可能性への疑問**（pp.47-48）：
   > "For over 17 years, AdX and DFP have been tightly knitted to Google's core infrastructure, which involves over 100 million lines of code."
   - 過去の移行実績として、**DoubleClick を Google のインフラへ移行するのに7年**かかったこと、一つの依存関係の置換に5年（エンジニア40人）、Gmail の依存関係移行に8年かかったことが証拠として挙げられた。原告側の「18か月で移行可能」という主張は退けられた。
5. **オープンソース化（Open-Source Auction）の却下**（p.52）：責任判決で DFP の最終オークション・ロジック自体は反競争的と認定されておらず、原告も責任審理でその主張をしなかった。違反認定と結びつかない救済は認められない。
   > "Plaintiffs never argued that DFP's black box" final auction logic contributed to Google's unlawful ad tech monopolies, and in its liability opinion, the Court did not find that DFP's final auction logic was anticompetitive."
   > "For this reason alone, the Open-Source Auction will be rejected."
6. **期間・効力・範囲**：
   - 監視期間は原告の求めた15年ではなく **6年**。構造的救済を退けたことが、15年の判決期間を不要にした理由の一つ（"Court's rejection of such remedies mitigates the need for the Final Judgment lasting 15 years."）。行動的救済のみなら最終判決は **15か月以内に実装**されるべきだとした。
   - 効力は Google 検索事件と同様、**発効（entry）から60日後**。ただしモニター任命と技術委員会の組成に着手する義務は即時発効（p.103）。
   - 地理的範囲は **世界的（worldwide）**。Google の国際的礼譲（international comity）に基づく米国限定の主張を退けた（pp.104-105）。

### 出典
- 是正意見書（Memorandum Opinion、Dkt. 1858、2026-09-02、CourtListener 収録の裁判所文書） https://storage.courtlistener.com/recap/gov.uscourts.vaed.533508/gov.uscourts.vaed.533508.1858.0.pdf
- 開封命令（Dkt. 1860、2026-09-16。意見書が封印解除された根拠） https://storage.courtlistener.com/recap/gov.uscourts.vaed.533508/gov.uscourts.vaed.533508.1860.0.pdf
- 是正命令（Dkt. 1857、2026-09-02） https://storage.courtlistener.com/recap/gov.uscourts.vaed.533508/gov.uscourts.vaed.533508.1857.0.pdf

### 未確認・要追加調査
- 意見書のうち反報復（anti-retaliation）条項やエスクロー（純収益50%供託）の却下理由の詳細は本ラウンドでは要点のみ確認。原稿で個別条項に触れる場合は該当節（Section IV）を直接引くこと。

---

## 2. 責任判決文（Doc. 1410、2025-04-17）の Google 社内文書・社内発言の引用

判決文が証拠（PTX＝原告側証拠）として引用した社内文書・社内発言を、判決文のページ番号とともに抽出する。いずれも判決文本文での引用であり、原稿で使う場合はこの形（判決文経由の引用）が正確。

### 確定した引用
1. **「NYSE を所有するようなもの」**（p.94、PTX367 at -464）。Google の上級マネージャーが、プラットフォーム（DFP）と取引所（AdX）と巨大な需要ネットワークを同時に所有することを、金融に例えた発言：
   > "owning the platform, the exchange, and a huge network" of advertising demand, which a senior Google manager analogized to "Goldman or Citibank own[ing] the NYSE [i.e., the New York Stock Exchange]."
2. **AdX は DFP へ引き込む道具**（pp.93-94、PTX114 at -049）。Google の販売側マネージャーが上層部に伝えた認識：
   > "AdX can serve as a tool to pull publishers onto [D]FP."
   > Google "instead worked to "'lock in' impressions by offering [D]FP to publishers with full AdX dynamic allocation" (i.e., real-time bidding)
3. **「最小限の労力」で維持できたのに、DFP の差別化要素を守るために止めた**（pp.32, 94、PTX113 at -804）。Admeld 由来の「AdX が非 DFP サーバーへリアルタイム入札する機能」について：
   > maintaining this functionality would have required "[m]inimal effort," because allowing AdX to submit real-time bids to publishers using non-Google ad servers would have "[t]ake[n] away a key differentiator for DFP."
4. **Admeld は「切り離し」の脅威だった**（pp.31-32、PTX56 at -783、PTX88 at -597）。買収前の Google は Admeld を、広告主とパブリッシャーの関係に対する自社の支配を脅かす直接の競合と見ていた：
   > Google viewed it as a direct competitor that could "disintermediat[e]" Google's control over advertiser-publisher relationships, that risked "break[ing]" Google's ability to enforce policies such as First Look
5. **ヘッダー入札は「存亡の脅威」**（p.36、PTX433 at -601）：
   > "the existential threat posed by Header Bidding"（Google の従業員の一部がそう見ていた、と判決文は記す）
6. **Project Poirot の目的**（p.37、PTX734 at -596）。DV360 の入札を競合取引所で値引き（shading）した施策について、社内文書は：
   > Project Poirot "generate[d] margins by shifting inventory to AdX"
   - 結果として DV360 広告主の AdX 支出は平均9%増、競合取引所は平均15%減収、OpenX は DV360 由来の売上が40%減り、スタッフの45%のレイオフの一因になった（判決文の認定、pp.36-37）。
7. **手数料20%は下げなくても顧客が残ると分かっていた**（p.78、PTX188）。2014年の Google 社内調査：
   > "in 2014, an internal Google study projected that a 25% decrease in AdX's take rate would have limited impact on its customer retention."
   - 競合（Index Exchange、Magnite、Xandr）が10%前後だったのに対し、AdX は10年以上20%を維持し、ほぼ交渉に応じなかった（値引きを受けたのは最大のパブリッシャー顧客3,815社中6社のみ、p.77）。
8. **First Look は「不公平な優位」**（p.31、PTX1710 at -497、PTX308 at -243）：
   > "The "unfair advantage" that First Look offered Google was built into the software that controlled the auction logic within DFP, and publishers could not toggle it off."
9. **2019年には社内でも規制リスクを自覚していた**（p.37、PTX816 at -161）。Last Look 撤廃と統一価格ルール（UPR）導入の背景：
   > "an increasing belief within Google that its size in the ad tech space and the policies it had implemented to benefit its products across the ad tech stack posed regulatory and "competition concerns.""
10. 参考（競合他社の証言で、社内文書ではない）：Last Look について PubMatic の Goel は、封印オークションの中で AdX が「封筒を開ける（open the envelope）」ことができ、「1セントだけ高く入札すればよい（just bid 1 cent more）」状態だったと証言した（p.35前後）。

### 出典
- 責任判決文（Memorandum Opinion、Doc. 1410、2025-04-17、CourtListener 収録） https://storage.courtlistener.com/recap/gov.uscourts.vaed.533508/gov.uscourts.vaed.533508.1410.0.pdf
- 同（Justia 掲載版、R1 で使用） https://cases.justia.com/federal/district-courts/virginia/vaedce/1%3A2023cv00108/533508/1410/0.pdf?ts=1744991522

### 未確認・要追加調査
- 各 PTX 証拠そのもの（社内文書の原文 PDF）は未開封。引用はすべて判決文が引用した範囲に限られる。原稿で発言の前後文脈まで書く場合は、証拠文書の公開範囲を確認すること。
- 「Goldman or Citibank」発言の発言者名は判決文では特定されていない（"a senior Google manager"）。原稿でも名指ししないこと。

---

## 3. 共同最終判決案（2026-10-02、Dkt. 1861 および添付 1861-1）で争点として残った箇所

### 確定した事実
- 2026-10-02、双方は共同通知（Dkt. 1861）とともに最終判決案を1本提出した。合意できなかった箇所は、[Plaintiffs: …] [Google: …] の形で双方案が併記・下線表示されている（共同通知の説明： "For provisions where the parties have been unable to agree, the parties have labeled and underlined their respective proposals."）。
- 主な争点：
  1. **実装期限（Prebid 連携）**：AdX–Prebid 連携（§V(A)）と AdX–競合パブリッシャー広告サーバー連携（§V(B)）、パブリッシャーによる入札経路の選択コントロール（§V(I)）の期限が、**原告側6か月 vs Google 側12か月**。一方、DFP–Prebid 連携は12か月で合意済み。
  2. **無差別取引所（Non-Discriminatory Ad Exchange）の期限**：**原告側12か月 vs Google 側18か月**。
  3. **モニターの選任方法**（§VII(A)(1)）：3人の候補者リストを「どちらが提示し、どちらが選ぶか」が逆転して争われている。原告案は「原告が候補を提示し Google が選ぶ」、Google 案は「Google が候補を提示し原告が選ぶ」。候補の資格要件、異議申立ての扱い、モニターの権限の表現（"compel" か "require" か等）も未合意。
  4. **判決の期間とモニター**：Google は「モニター関連条項を含む判決全体が発効6周年で失効する」と明記する案、原告はその限定を入れない案。
  5. **発効と執行停止**：Google は発効日について「執行停止申立て（motion to stay）の帰趨を条件とする」文言を追加する案を提示。
  6. **コンプライアンス体制**：コンプライアンス・オフィサーの任命期限が **原告30日 vs Google 60日**、地位も「役員・取締役・幹部（officer, director, or executive）」か「従業員（employee）」かで対立。定期報告も、原告案は「CFO と法務責任者が署名する宣誓書（affidavit）を30日ごと」、Google 案は「コンプライアンス・オフィサーによる状況報告（status report）」。
  7. **定義・総則の文言**： "AdX" "Google" の定義範囲、"Malfeasance"（不正行為）の定義条項（Google は削除を主張）、執行条項（Enforcement）と権利留保条項（Reservation of Rights）（Google は「不要」として削除を主張）など。
  8. データ・ポータビリティの対象範囲（「利用を検討・評価している」パブリッシャーまで含めるか、「利用を選んだ」パブリッシャーに限るか）など、細部の適用範囲も複数箇所で未合意。

### 出典
- 共同通知（Dkt. 1861、2026-10-02） https://storage.courtlistener.com/recap/gov.uscourts.vaed.533508/gov.uscourts.vaed.533508.1861.0.pdf
- 最終判決案本文（Dkt. 1861-1、全41ページ） https://storage.courtlistener.com/recap/gov.uscourts.vaed.533508/gov.uscourts.vaed.533508.1861.1.pdf

### 未確認・要追加調査
- 争点の最終的な帰趨は、裁判所が署名する最終判決そのものでしか確定しない（項目8参照）。

---

## 4. FTC の2007年承認：多数派声明の全文と Leibowitz 委員の同意意見（FTC File No. 071-0170）

### 確定した事実
- 多数派声明（Statement of the Federal Trade Commission Concerning Google/DoubleClick、2007-12-20）は全11ページ。調査の規模は「100件を超えるインタビュー、両当事者が提出した200万ページ超の文書」の審査で、オーストラリア、カナダ、EU の競争当局と緊密に連携したと記されている。
- **見えていたもの**：FTC は抱き合わせ・バンドルによる排除、データ集積による市場支配力、ネットワーク効果による市場の「ティッピング（一点集中）」という、後に訴訟で問題になった論点をすべて検討していた。
- **見えていなかった／証拠なしとしたもの**：
  - データ集積：「Google が追加的にアクセスできるデータが市場支配力を与える可能性が高いとは、証拠は示さなかった」。DoubleClick の持つ価格データはごく一部で不完全、と判断した。
    > "the evidence failed to show that the accessibility to Google of any additional data would likely enable it to exercise market power."
  - ティッピング：広告仲介市場は断片的で、パブリッシャーも広告主も複数の事業者を併用するとして否定した。
    > "we have concluded that the ad intermediation market is not likely to "tip" to a single ad intermediation provider."
  - 操作の検出可能性：パブリッシャーは洗練されており、DoubleClick 製品の操作は「意味のある効果を持つ前に検出できる可能性が高い」とした。
  - プライバシー：反トラストの範囲外として線引きした。
    > "We have concluded that the evidence does not support a conclusion that it would do so. We have therefore concluded that privacy considerations, as such, do not provide a basis to challenge this transaction."
    > "Not only does the Commission lack legal authority to require conditions to this merger that do not relate to antitrust, regulating the privacy requirements of just one company could itself pose a serious detriment to competition in this vast and rapidly evolving industry."
- **締めくくりは警告だった**（声明の最終段落）：
  > "The markets within the online advertising space continue to quickly evolve, and predicting their future course is not a simple task. Accounting for the dynamic nature of an industry requires solid grounding in facts and the careful application of tested antitrust analysis. Because the evidence did not support the theories of potential competitive harm, there was no basis on which to seek to impose conditions on this merger. We want to be clear, however, that we will closely watch these markets and, should Google engage in unlawful tying or other anticompetitive conduct, the Commission intends to act quickly."
  - なお「違法な抱き合わせ（unlawful tying）」は、2025年の責任判決で実際に認定された違反類型である。

### Leibowitz 委員の同意意見（Concurring Statement、2007-12-20）
- 多数派に加わりつつ、垂直的競争の問題とプライバシーの両方に懸念を示した：
  > "I join the Commission statement but write separately to note both the serious vertical competition issues raised by Google's proposed acquisition of DoubleClick as well as the substantial privacy issues that, though in part brought to light by the deal, clearly transcend it."
- 競合他社が当時すでに、DART（DoubleClick のパブリッシャー側ツール）を Google が使って競争を「仕組む（rig）」可能性を訴えていたことを記録している：
  > "Some have complained that Google might use its ownership of DART to "rig" the competition between ad intermediation firms by secretly ensuring that its own AdSense ads are placed more often than they should be, or to tie its products in an anticompetitive manner. Each of these strategies, given Google's existing market power, presents serious competitive concerns."
- パブリッシャー側が懸念を示さなかった理由について、多数派より慎重な読みを残した：
  > "This could be because publishers don't yet fully understand the still nascent Internet advertising market."
- 監視の継続を明言した：
  > "If it appears that a combined Google/DoubleClick abuses its position to dominate the market for ad intermediation, we certainly would have the authority – and, indeed, the obligation – to investigate and prohibit that conduct."
- プライバシーについては、クッキーのオプトアウト既定をオプトインへ変える案にまで踏み込んだ：
  > "Perhaps the best solution for consumers is a change in the widespread opt-out default for ad-serving cookies and other tracking mechanisms to an opt-in default to allow consumers affirmatively to consent"
  > "We just need to ensure that consumer privacy isn't trampled in the race to mine data."

### 参考：Harbour 委員の反対声明（R1 で確認済み）
> "I dissent because I make alternate predictions about where this market is heading, and the transformative role the combined Google/DoubleClick will play if the proposed acquisition is consummated."

### 出典
- 多数派声明 全文（FTC 公式 PDF、File No. 071-0170、2007-12-20） https://www.ftc.gov/system/files/documents/public_statements/418081/071220googledc-commstmt.pdf
- Leibowitz 同意意見 全文（FTC 公式 PDF、2007-12-20） https://www.ftc.gov/sites/default/files/documents/public_statements/concurring-statement-commissioner-jon-leibowitz-google/doubleclick-matter/071220leib_0.pdf
- FTC プレスリリース（2007-12-20、R1 と同一） https://www.ftc.gov/news-events/news/press-releases/2007/12/federal-trade-commission-closes-googledoubleclick-investigation

### 未確認・要追加調査
- なし（両文書とも全文を開いて確認済み）。

---

## 5. Google の買収完了発表の原文（2008-03-11）

### 確定した事実
- Google は2008年3月11日付プレスリリース「Google Closes Acquisition of DoubleClick」（Business Wire 配信、SEC Form 8-K の Exhibit 99.1 として提出）で買収完了を発表した。EU の無条件承認と同日の発表である。
- Schmidt（会長兼 CEO）の言葉（原文どおり）：
  > "We are thrilled that our acquisition of DoubleClick has closed. With DoubleClick, Google now has the leading display ad platform, which will enable us to rapidly bring to market advances in technology and infrastructure that will dramatically improve the effectiveness, measurability and performance of digital media for publishers, advertisers and agencies, while improving the relevance of advertising for users."
  - 日本語要旨：「買収が完了してうれしい。DoubleClick を得て、Google はいまや最先端のディスプレイ広告プラットフォームを持った」。
- プレスリリース自体には人員削減への言及はない。人員削減の可能性（"As with most mergers, there may be reductions in headcount..."）は、同日の Schmidt による公式ブログ側の発信で述べられたものとして当時の報道（Search Engine Land 等）が伝えている。原稿で引く場合は発表媒体を区別すること。

### 出典
- Google プレスリリース（2008-03-11、SEC 提出版 Exhibit 99.1） https://www.sec.gov/Archives/edgar/data/1288776/000119312508057423/dex991.htm

### 未確認・要追加調査
- 公式ブログ（Official Google Blog）の当該投稿の原文は本ラウンドでは未開封。人員削減のくだりを原稿で使う場合はブログ原文に当たること。

---

## 6. 2007年当時の反対側の一次資料

### Microsoft の反対表明（2007年4月）
- 買収発表（4月13日）の翌日、Microsoft の法務責任者 Brad Smith（Senior Vice President and General Counsel）が声明を出し、規制当局の精査を求めた。声明の核（当時の Reuters 経由の報道各紙が同一文面で引用）：
  > "This proposed acquisition raises serious competition and privacy concerns in that it gives the Google DoubleClick combination unprecedented control in the delivery of online advertising, and access to a huge amount of consumer information by tracking what customers do online. We think this merger deserves close scrutiny from regulatory authorities to ensure a competitive online advertising market."
  - 日本語要旨：「この買収は、Google＋DoubleClick にオンライン広告の配信に対する前例のない支配と、消費者のオンライン行動を追跡して得られる膨大な情報へのアクセスを与える。競争とプライバシーの両面で深刻な懸念があり、規制当局の綿密な精査が必要だ」。
- AT&T の Jim Cicconi（対外・立法担当上級副社長）も同調し、「Google がウェブ広告の支配的な仲介者になることは市場支配力の証拠になる」という趣旨を Reuters に述べた（報道で確認）。
- 2007年9月27日には、Smith が米上院司法委員会の反トラスト小委員会で証言し、「Google が DoubleClick と合併すれば、あらゆる形態のオンライン広告に対する圧倒的に支配的なパイプラインになる（Google will become the overwhelmingly dominant pipeline for all forms of online advertising）」と述べ、検索広告の約70%、バナー広告の約80%を支配すると主張した（公聴会の報道で確認）。Schmidt は4月17日の Web 2.0 Expo 基調講演で「Microsoft？ AT&T？ 何年だと思っているんだ。彼らは間違っている（They are wrong. Give me a break）」と反論した（eWeek の報道）。

### プライバシー団体の FTC への申立て（EPIC 等、2007年4月20日）
- EPIC（Electronic Privacy Information Center）、CDD（Center for Digital Democracy）、U.S. PIRG の3団体が2007年4月20日、FTC に申立て（Complaint and Request for Injunction, Request for Investigation and for Other Relief）を提出し、調査と買収の差止めを求めた。申立ての結論部：
  > "Google's proposed acquisition of DoubleClick will give one company access to more information about the Internet activities of consumers than any other company in the world."
  - 日本語要旨：「この買収により、1社が世界のどの企業よりも多くの消費者のインターネット活動情報にアクセスできるようになる」。
- 申立ては、Google と DoubleClick の行為が FTC 法第5条の不公正・欺瞞的行為に当たると主張し、OECD プライバシーガイドライン等の既存基準への適合計画の公表を Google に求めること、解決まで買収を止めることを求めた。2007年6月6日に補充申立て、同年9月17日に第2次補充申立て（Google が検索履歴とサイト訪問記録を結合する計画への反論を含む）が追加された。EPIC は2007年9月27日の上院公聴会でも Marc Rotenberg 会長が証言し、「実質的なプライバシー保護が同意判決で確立されない限り買収は阻止されるべきだ」と述べた。
- FTC の多数派声明は、この申立ての求めた「プライバシーを理由とする条件付け」を、法的権限がないとして退けた（項目4参照）。EPIC は承認後、「FTC には行動する理由も権限もあったのに、行使しなかった（had reason to act and authority to act, and failed to do so）」と批判した（EPIC の公式ページで確認）。

### 出典
- EPIC の申立て特集ページ（申立て・補充申立ての経緯と本文へのリンク、EPIC 公式） https://epic.org/documents/privacy-proposed-google-doubleclick-merger/
- EPIC 等の第2次補充申立て（FTC 提出文書、EPIC 公式 PDF） https://www2.epic.org/privacy/ftc/google/supp2_091707.pdf
- Rotenberg の上院証言（2007-09-27、EPIC 公式 PDF） http://archive.epic.org/privacy/ftc/google/epic_test_092707.pdf
- Microsoft の Smith 声明（2007-04-16 付報道、Reuters 経由の引用） https://www.theregister.com/on-prem/2007/04/16/microsoft-unhappy-with-google-doubleclick-marriage/991082
- Schmidt の反論（eWeek、2007-04-17） https://www.eweek.com/networking/schmidt-scoffs-at-antitrust-concerns-about-doubleclick-deal/

### 未確認・要追加調査
- Microsoft の声明は、当時の報道各紙が同一文面で引用していることで内容を確認した。Microsoft 公式サイト上の声明原文ページ自体は本ラウンドでは開いていない（原稿で厳密に「声明によると」と書く場合は原文ページの確認が望ましい）。
- 上院公聴会の速記録そのものは未開封。Smith の「70%／80%」発言は公聴会報道で確認した範囲。

---

## 7. 欧州委員会の2025年9月決定（Google アドテク自己優遇、制裁金29.5億ユーロ）

### 確定した事実
- 欧州委員会は **2025年9月5日**、Google が EU 競争法（TFEU 第102条）に違反してアドテクで支配的地位を濫用したとして、**29.5億ユーロ**の制裁金を科す決定を採択した（事件番号 AT.40670）。
- 認定された支配市場：(1) パブリッシャー広告サーバー市場（DFP）、(2) オープンウェブ向けプログラマティック広告買い付けツール市場（Google Ads、DV360）。米国の事件と異なり、買い側ツールも支配市場に含まれている。
- 濫用行為（少なくとも2014年から現在まで）：
  1. DFP の広告選択プロセスで自社の取引所 AdX を優遇した。例として、競合の最良入札の値を事前に AdX へ知らせ、それを上回れば落札できるようにした（米国の Last Look と同型の行為）。
  2. 買い付けツール Google Ads と DV360 の入札行動で AdX を優遇した。例として、Google Ads が競合取引所を避けて主に AdX に入札し、AdX を最も魅力的な取引所にした。
- 命令：自己優遇の終了と、アドテク供給網に内在する利益相反を解消する措置の実施。Google は **60日以内**に意図する措置を委員会へ通知する。委員会は予備的見解として、利益相反の解消には **Google のサービスの一部の売却（構造的措置）しか有効でない** との立場を示した（米国で退けられた構造的救済を、EU 側はなお有力と見ている対比になる）。
- 制裁金の算定では、過去の違反歴（再犯）が考慮され、金額が **60%増額** された。Google は控訴する方針を表明した。
- Ribera 上級副委員長の声明：
  > "Google abused its dominant position in adtech, harming publishers, advertisers, and consumers. This behaviour is illegal under EU antitrust rules."
- 手続経過：2021年6月に正式手続開始、2023年6月に異議告知書（Statement of Objections）送付。委員会はプレスリリースで、米国の是正審理（2025年9月22日開始）との関連にも触れている。

### 出典
- 欧州委員会 プレスリリース「Commission fines Google €2.95 billion over abusive practices in online advertising technology」（IP/25/1992、2025-09-05） https://ec.europa.eu/commission/presscorner/detail/en/ip_25_1992
- Ribera 上級副委員長 声明（STATEMENT/25/2034、2025-09-05） https://ec.europa.eu/commission/presscorner/api/files/document/print/da/statement_25_2034/STATEMENT_25_2034_EN.pdf

### 未確認・要追加調査
- 決定書の全文（非秘密版）は未公開（秘密情報の処理後に公開予定）。Google が60日以内に提示した措置の内容と、委員会の評価は本ラウンドでは未確認。原稿の公開時点（2027年4月）では措置の帰趨が動いている可能性が高く、直前確認が必要。

---

## 8. 現在時点（2026-12-06）の状況確認

### Google アドテク事件（1:23-cv-00108）の最終判決
- **最終判決（Final Judgment）は、2026-12-06時点でまだ発出されていない**。
  - 根拠：ダケットを直接確認した記事（2026-12-03 再確認）が「署名済みの最終判決は見つからなかった。確認できた最新のダケット記載は2026-12-01付」と明記している。訴訟追跡サイトも2026-11-28時点で「最終判決の発出は未確認、控訴の報道もない」としている。
  - Alphabet は2026-10-29提出の Form 10-Q で、最終判決が下されれば控訴する方針を明記済み（R1 で確認）。DOJ 側も控訴は最終判決の発出が前提になるため、現時点では双方とも「判決待ち」の状態。
- **公開直前の再確認が必須**：2027年4月の公開直前（2027年3月末〜4月）に、PACER／CourtListener のダケット（1:23-cv-00108）で (1) 最終判決の発出の有無と日付、(2) 争点条項の帰趨（項目3）、(3) 執行停止申立てと控訴の開始、を確認すること。本ラウンドでは CourtListener の API が認証を要求し、ダケットそのものの一次確認はできていない（上記はダケット確認を明示した二次情報による）。この点は未確認事項として残す。

### FTC v. Meta 控訴審（D.C. Cir. No. 26-5028）
- 経過はダケット文書で確認できた：
  - 2026-01-20：FTC が控訴通知を提出（地裁の Meta 勝訴判決、2025-11-18、に対する控訴）。
  - 2026-02-25：双方が共同で書面日程の申立てを提出（裁判所文書、Doc. #2161043）。日程は、FTC の控訴人書面 2026-05-22、アミクス（控訴人側）05-29、Meta の被控訴人書面 08-20、アミクス（被控訴人側）08-27、FTC の答弁書面 09-29、最終書面 10-20。
  - 2026-05-29：テキサス州ほか多数の州が FTC を支持するアミクス書面を提出（書面自体を確認）。経済学者グループのアミクス（破棄を求める）も同時期に提出された。
  - 2026-10-20：最終書面の提出で **書面手続は完了**（FTC の最終書面は10-19、Meta の最終書面は10-20）。
  - 2026-11-23：D.C. 巡回区控訴裁判所が **口頭弁論を2027年1月に設定** した（ダケット追跡情報による）。
- 争点の核：独占力の立証時点。FTC は「提訴時点（2020年）で判断すべきで、TikTok の後発の成長は無関係」と主張し、地裁（Boasberg 判事）が審理時点の市場（TikTok・YouTube を含む）で独占力を否定した判断を争っている。判決は口頭弁論後、2027年内の見込みだが時期は未定。
- DoubleClick 本編との関係：Meta を対比で触れる場合の正確な現状は「地裁で政府敗訴→控訴審で書面完了・口頭弁論待ち」。R1 の整理どおり。

### 出典
- 最終判決の未発出（2026-12-03 のダケット再確認を明記した記事） https://ecorpit.com/google-ad-tech-remedies-prebid-adx-2027/
- 訴訟追跡（2026-11-28 時点の状況） https://thelawsuitwatch.org/class-action/google-adtech-antitrust-lawsuit
- FTC v. Meta 書面日程の共同申立て（D.C. Cir. Doc. #2161043、2026-02-25、裁判所文書） https://archive.org/download/gov.uscourts.cadc.42822/gov.uscourts.cadc.42822.01208825505.0.pdf
- 州アミクス書面（2026-05-29、裁判所文書） https://ag.louisiana.gov/Files/Amicus/2026%20Amicus/Federal%20Trade%20Commission%20v.%20META%20Platforms,%20Inc.pdf
- FTC v. Meta の経過整理（口頭弁論の設定を含む） https://topdisputes.com/disputes/ftc-v-meta

### 未確認・要追加調査
- Google 事件のダケット一次確認（PACER）は本ラウンドでは未実施。最終判決の発出は日々変わりうるため、**公開直前の再確認を必須**とする（上記）。
- Meta 控訴審の口頭弁論の正確な期日（2027年1月の何日か）は未確認。判決時期の見通しは推測の域を出ない。

---

## R2 総括

- 一次資料で確定できたもの：是正意見書の却下理由（項目1）、責任判決文の社内文書引用10件（項目2）、共同最終判決案の争点一覧（項目3）、FTC 多数派声明と Leibowitz 同意意見の全文（項目4）、買収完了発表の Schmidt 発言（項目5）、EPIC 等の申立て（項目6）、EU の2025年9月決定の要点（項目7）。
- 報道経由で確認したもの：Microsoft の Smith 声明（項目6、報道各紙の同一引用による）、Meta 控訴審の口頭弁論設定（項目8、ダケット追跡情報による）。
- 未確認で残ったもの：Google 公式ブログの完了発表原文（項目5）、Microsoft 声明の公式原文ページ（項目6）、EU 決定への Google の措置提示の帰趨（項目7）、Google 事件ダケットの一次確認（項目8、公開直前に必須）。
- R1 からの訂正：共同最終判決案のダケット番号は 1860/1861 ではなく、共同通知 Dkt. 1861＋添付 1861-1（Dkt. 1860 は開封命令）。
