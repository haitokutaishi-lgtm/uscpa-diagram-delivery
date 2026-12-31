<!-- 自動生成（ops/build_knowledge_index.py）。手で編集しない -->
# 引っかけ・誤答パターン索引（テーマ横断）

新しい図解を作るときに、似た論点の引っかけを探すために使う。

## accounting-changes-error（ASC 250-10）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| changed depreciation method | 見積りの変更。将来適用 | 過年度を遡及する |
| changed from FIFO to average | 遡及適用。期首残高を税引後で調整 | 当期の損益に累積の影響を入れる |
| changed to LIFO | 過去の影響が出せるか。出せなければ将来適用 | 必ず遡及する |
| from cash basis to accrual basis | GAAPでない方法からの変更は誤謬 | 原則の変更にする |
| revised estimated useful life | 現在の簿価を残りの年数で割る | 取得原価を新しい総年数で割る |
| total life / remaining life | 経過年数を引いて残りを出す | 総年数で割る |
| discovered after the books were closed | 損益ではなく期首の利益剰余金 | 当期の費用にする |
| net of tax | 税引後の金額を選ぶ | 税引前のまま調整する |

**こう間違える**

- 原則の変更は、表示する最初の年の期首から直す：Year 3の損益計算書に、累積の影響 45,000 を損失として載せます。
- 直すのは直接の影響だけ：間接の影響も含めて、過年度の利益を作り直します。
- 減価償却の方法の変更は、将来適用：取得日にさかのぼって新しい条件で計算し直し、差額を利益剰余金に入れます。
- 誤りは、期首の利益剰余金で直し、比較年度は作り直す：発見したYear 3の費用や、その他の収益・費用に入れます。
- 在庫の誤りは、翌年に自然に打ち消される：Year 2を締め切った後にも、10,000 の修正仕訳を入れます。

## allowance-aging-method（ASC 326-20）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| an aging of receivables indicated | 期末の引当金。調整前との差が費用 | そのまま費用にする |
| 2% of credit sales | そのまま費用 | 調整前の残高を引く |
| debit balance before adjustment | 必要額に足す | 必要額から引く |
| total sales, including cash sales | 現金売上を除く | 全体に率を掛ける |
| wrote off an account | 費用も純額も変わらない | 純額を減らす |
| recovered an account previously written off | 引当金を増やす | その日の収益にする |
| net realizable value of receivables | 売掛金 − 期末の引当金 | 売掛金 − 当期の費用 |
| allowance at the beginning of the year | 確定と回収を入れてから使う | 期首の残高のまま差を取る |

**こう間違える**

- 調整前の残高は、向きを見てから使う：借方か貸方かを読まずに引いて、24,000 − 3,000 ＝ 21,000 を費用にします。
- 貸倒れを確定させても、純額は変わらない：「回収できないと決まった日の損失だ」と考えて、17,000 を費用にします。前もって積んだ費用と二重になります。
- 貸倒れの後で回収すると、引当金が増える：Dr. Cash ／ Cr. Accounts receivable だけを入れます。すでに消した売掛金をもう一度減らすので、残高がずれます。
- 遅れていない売掛金にも、率を掛ける：個別に 7,000 を見積もった得意先を、50% の計算にも残します。同じ損失を2回数えることになります。
- 直接償却法は、原則として使えない：当期の貸倒れの確定額を、そのまま引当金を使う方法の費用として選びます。

## asset-group-relative-sales-value（ASC 360 / ASC 805-50）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| for a lump-sum price of | 時価の比率で按分する | 均等割り・残余で配る |
| appraised values were | 時価として比率に使う | 鑑定額をそのまま取得原価にする |
| seller's carrying amount | 比率には使わない（ダミーの数字） | 帳簿価額で比率を出す |
| legal fees / broker's commission | 全体にかかる費用 → 総額に入れて配る | 費用にする／1つの資産に全額入れる |
| cost to raze the old building | 土地に入れる（廃材収入は差し引く） | 新しい建物に入れる／費用にする |
| installation costs for the machinery | その資産に直接足す（按分しない） | 総額に入れて全体に配る |
| depreciation for the first year | 配った後の取得原価から計算 | 時価から計算する |
| acquired a business | 企業結合（のれんあり・取得関連費用は費用） | 資産の取得と同じ処理をする |

**こう間違える**

- 比率は「時価」で出す（売主の帳簿価額や均等割りではない）：問題文に一緒に書かれている売主の帳簿価額（seller's carrying amount）で比率を出してしまう／時価の分かる建物 $700,000 を先に引いて、残り $200,000 を土地にしてしまう。
- 全体にかかる費用と、1つの資産だけにかかる費用を分ける：据付費 $15,000 まで総額に入れて3つに配ってしまう。設備の取得原価が小さくなり、土地と建物が大きくなります。
- 古い建物の撤去費は土地に入れる：撤去費を新しい建物の取得原価に入れる／費用にしてしまう。廃材の売却収入を引き忘れる。
- 按分の結果が減価償却費を決める：建物の時価 $1,100,000 を40年で割って $27,500 にしてしまう。
- 資産の取得か、事業の取得か：資産の取得なのに、払った額が時価の合計を上回った分をのれんにしてしまう。

## aud-ar-confirmation（AU-C 330.20 / AU-C 505.07–.16 / PCAOB AS 2310.12–.28, Appendix C）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| respond whether or not the amount agrees | 積極確認。無回答なら未解決 | 無回答を一致とみなす |
| respond only if you disagree | 消極確認。単独使用できるかは基準を確認 | PCAOBでも4条件なら単独で十分とする |
| response sent to the client | PCAOBでは顧客に監査人宛ての直接再送を求める | 会社からの転送で確認を完了する |
| subsequent receipt | 期末後入金。振込人と対象請求書まで照合 | 入金日と金額だけを見る |
| confirmation exception | 回答差異。調べて誤りかを判定 | 即座に全額を虚偽表示と扱う |
| posted to a different customer | 入金の付け替えの兆候。送金者と顧客別元帳を照合 | 銀行入金合計と帳簿合計の一致で済ませる |

**こう間違える**

- 翌月の入金を、期末に残っていた請求書にひも付ける：同額の入金が見つかっただけで、顧客と請求書を照合せずに確認済みにする。
- 回答差異は、取引の時期や記録を調べる入口：差異をすべて虚偽表示にする。反対に、「時期のずれ」と言われただけで調査を終える。
- ラッピングは別顧客の入金で帳簿上の穴を埋める：入金合計だけを確認する。ラッピングと、銀行間振替の時間差を利用するカイティングを混同する。

## aud-assertions-direction（AU-C 315 / AU-C 500）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| select entries from the sales journal and examine shipping documents | 帳簿 → 証憑。実在性・発生 | 網羅性と答える |
| select shipping documents and trace to the sales journal | 証憑 → 帳簿。網羅性 | 発生と答える |
| trace test counts to the inventory listing | 現物 → リスト。網羅性 | 実在性と答える |
| examine cash disbursements after year-end | 未記録負債の検索。負債の網羅性 | 実在性と答える |
| confirm vendors with zero balances | 買掛金の網羅性 | 意味がないと考える |
| shipments made a few days before and after year-end | カットオフ | 発生だけと考える |
| positive confirmation of receivables | 実在性に強い、評価には弱い | 評価の証拠にする |
| account for the numerical sequence | 網羅性 | 正確性と答える |

**こう間違える**

- 過大計上は帳簿から、過小計上は証憑から：架空売上を探すのに、出荷記録から売上帳へたどる（出荷していない架空の売上は出荷記録に無いので見つからない）。
- 資産は過大、負債は過小のリスクが大きい：買掛金の確認先を、帳簿残高の大きい仕入先だけから選ぶ（記録漏れは帳簿残高が小さく見える）。
- カットオフは「期末日の前後」を両方見る：期末前の取引だけを調べて、期末後に計上された当期分（過小）を見落とす。
- 確認状は実在性には強いが、評価には弱い：確認状の回答があったので、貸倒引当金も十分だと判断する。

## aud-attestation-types（AT-C 105・205・206・210・215）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| reasonable assurance / opinion | 検証 | レビューを選ぶ |
| limited assurance / conclusion | レビュー | 合意手続を選ぶ |
| report findings only | 合意手続。保証なし | 限定的保証とする |
| nothing came to our attention | 合意手続では使えない | 結果が良ければ書ける |
| refuses to provide a written assertion | 会社の主張を調べる検証とレビューでは必要。合意手続は不要 | すべて辞退とする |
| practitioner measures the subject matter | 直接検証。文書での主張は不要 | 必ず主張を求める |
| compilation | 証明業務ではない（SSARS） | 保証なしの証明業務とする |
| general use | 合意手続でも発行できる | 必ず利用制限とする |

**こう間違える**

- 合意手続は、証明業務だが保証業務ではない：「保証がないので、独立性もいらない」と考えます。合意手続でも、原則として責任を負う当事者から独立している必要があります。
- 文書での主張（written assertion）が必要な業務：合意手続でも主張がなければ辞退する、と答えます。以前の基準の考え方が混ざっています。
- 合意手続：手続を決めるのは誰か：「報告書は必ず利用者を限定する」「読む人の全員が手続に責任を負う」と答えます。今の基準では、どちらも必要ありません。
- 問題が見つかったとき・調べられなかったとき：レビューで証拠を得られないときに、監査と同じように「差し控える」を選びます。
- レビューは、質問と分析だけで終わるとは限らない：「レビューでは書類の閲覧が禁止されている」と考えます。中心ではないだけで、必要なら行います。

## aud-attribute-sampling（AU-C 530 / PCAOB AS 2315.31–.43）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| tolerable rate of deviation | 計画上、受け入れられる逸脱率 | 標本で観察した率と読む |
| expected population deviation rate | 計画時の予想値 | 試査後の観察値と読む |
| sample deviation rate | 逸脱件数 ÷ サンプル数 | 母集団の件数で割る |
| upper deviation rate | サンプリングリスク込みの上限 | 観察値だけで判定する |
| risk of assessing control risk too low | 統制を過信し、実証手続が不足するリスク | 効率性の問題と読む |
| no appropriate alternative procedure | 選んだ項目を逸脱として扱う | サンプルから削除する |

**こう間違える**

- サンプルが少ないほど、観察結果から母集団を判断しにくい：2% ＜ 5%だけで依拠できると判断する。上限は許容値を超えています。
- 証跡が見つからない項目も判定に入れる：証跡がない1件を無条件で除外し、1 ÷ 99とする。
- 統制を過信した場合は、実証手続が不足し得る：逸脱は金額の虚偽表示と同じだと考え、その場で財務諸表の監査意見を決める。

## aud-cash-kiting（AU-C 330・AU-C 505（非公開会社の財務諸表監査））

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| kiting | 銀行間振替表を選ぶ | 残高確認だけを選ぶ |
| lapping | 売掛金の消し込みの話 | kitingと同じ手続にする |
| cutoff bank statement | 銀行から監査人へ直接届く | 会社経由で受け取る |
| outstanding checks | 翌期の明細で振出日と決済日を確認 | 会社の一覧の合計だけ確認 |
| deposits in transit | 翌期の早い日に入金されているか | 調整表に載っていれば足りる |
| receipt recorded Dec. 31, disbursement Jan. 2 | 現金が二重。過大表示 | 時間差なので適切 |
| agrees with the bank confirmation | 時間差の二重計上は残る | 現金は正しいと結論 |
| completeness of cash receipts | 送金通知書から帳簿へ | 帳簿から送金通知書へ |

**こう間違える**

- 出金と入金の「帳簿の日付」を先にそろえる：銀行の日付だけを見て、どれも時間差だから問題ないと判断します。
- 帳簿が合っていても、銀行の日付が早ければ疑う：帳簿の2つの日付がそろっているので、適切だと判断します。
- 翌期の明細は、調整表の項目を裏づける：会社が作った翌期の一覧や、後で会社が取り寄せた明細を見て済ませます。監査人に直接届くことが大切です。
- 残高確認だけでは kiting は見つからない：確認状が一致したので、現金の実在性は確かめられたと結論づけます。
- 期中の記録漏れは proof of cash で調べる：期末残高が合っていれば、期中の入出金も正しいと考えます。

## aud-control-deficiencies（AU-C 265.07–.16 / PCAOB AS 2201.62–.70、.78–.82、.90、Appendix A）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| reasonable possibility of a material misstatement | 重大な欠陥の判断基準 | 実際の誤りが必要と読む |
| important enough to merit attention by those charged with governance | 重大な欠陥より軽ければ重要な不備 | 経営者への口頭のみと読む |
| individually or in combination | 他の不備と合わせて判定 | 各不備を単独でしか見ない |
| remediated during the audit | AU-Cの書面伝達対象に含まれる | 修正済みなので省く |
| as of the assessment date | 統合監査の内部統制意見の基準日 | 報告書発行日に読み替える |
| report release date | AU-Cの伝達期限の起点 | 期末日から60日と読む |

**こう間違える**

- 判定に使うのは潜在的な誤りの可能性と大きさ：誤りがゼロ件なので、不備は常に軽いと考える。
- 同じ重大な欠陥でも、どの意見かで結論が変わる：内部統制の意見が不適正なので、財務諸表の意見も必ず不適正と考える。
- 監査中に改善されても、AU-Cの伝達対象に残る：口頭で説明したので書面は不要と考える。口頭で先に知らせても、書面伝達の要件は残ります。

## aud-engagement-acceptance（AU-C 210・510、PCAOB AS 1301・AS 2610）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| before accepting the engagement | 前任監査人への質問は必須 | 調書の閲覧を必須とする |
| initiate the communication | 新しい監査人から | 前任監査人から |
| client refuses permission | 理由を尋ね、影響を考える | 必ず断る |
| inquiries may be oral or written | どちらでもよい | 文書だけとする |
| expected to result in a disclaimer | 監査として引き受けない | 契約して差し控える |
| fee arrangements | 契約書に書くのは任意 | 必須の項目とする |
| refer to the predecessor’s work | 自分の意見の根拠にしない | 責任を分ける |
| recurring audit | 条件を見直し、改めて伝える | 必ず新しい契約書 |

**こう間違える**

- 連絡を始めるのは、新しい監査人：「前任監査人が、問題を新しい監査人に知らせる義務を負う」と考えます。前任監査人は、許可を得て、質問に答える側です。
- 会社が許可しないとき：許可がなければ必ず断る、と答えます。基準が求めているのは、理由を尋ねて検討することです。
- 範囲の制限で意見差控えが見込まれるなら、引き受けない：引き受けておいて、最後に意見差控えを出せばよい、と考えます。初めからわかっている制限なら、契約の時点で判断します。
- 調書を見せてもらっても、意見は自分で作る：「期首残高は前任監査人の意見に基づく」と報告書に書きます。責任を分けることはできません。
- 2年目からの契約書：公開会社の決まりを非公開会社にも当てはめ、「毎年必ず新しい契約書」と答えます。

## aud-fraud-risk（AU-C 240（非公開会社の財務諸表監査））

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| intentional | わざとなら不正 | 金額が小さいので誤謬とする |
| falsified records to conceal a theft | 目的は盗み。資産の横領 | 記録を変えたので不正な財務報告とする |
| controls are operating effectively | 経営者は統制を無視できる | 仕訳のテストを省く |
| bonus based on earnings | 動機・プレッシャー | 機会を選ぶ |
| lack of segregation of duties | 機会 | 姿勢・正当化を選ぶ |
| presumption … revenue recognition | 外すなら理由を文書に残す | 絶対に外せないと考える |
| inconsequential fraud by management | 金額に関係なくガバナンス責任者へ | 小さいので伝えない |

**こう間違える**

- 不正を防ぐ責任と、監査人の責任：後で不正が見つかっただけで、監査が基準に違反していたと判断します。
- 統制が有効でも、必ず行う3つの手続：「統制が有効だった」「リスク要因がなかった」を理由に、仕訳のテストを省きます。
- 収益認識は、不正リスクがあると推定する：「必ず不正リスクがある」と考え、理由を示して推定を外す選択肢を消してしまいます。
- 不正を誰に伝えるか：金額が小さいので、CFOの不正をCFOに伝えて終わりにします。外部への通報は、法令などで求められる場合に限られます。

## aud-icfr-integrated（PCAOB AS 2201）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| top-down approach | 財務諸表レベルのリスクから勘定・統制へ | 個々の取引の統制から順に全部テストする |
| relevant assertions | どの種類の誤りが起こり得るか | すべてのアサーションを同じ深さでテスト |
| inquiry alone | 運用の有効性には質問以外の証拠も必要 | 担当者の回答だけで有効と判断 |
| one or more material weaknesses | 範囲制約がなければICFRは否定的意見 | 限定付意見を選ぶ |
| misstatements were corrected | 財務諸表の訂正とICFRの評価は別 | 訂正により統制の欠陥も解消と判断 |
| unable to obtain sufficient evidence | 範囲制約。ICFRは意見不表明または辞退 | 証拠がないだけで否定的意見を表明 |

**こう間違える**

- 全社的な統制があるときも、誤りを捉える細かさを確認する：月次会議で売上を見ているという理由だけで、出荷日との照合をテスト対象から外します。
- 重大な欠陥が1つでもあれば、ICFRは否定的意見：誤りがすべて訂正されたので、統制も有効と判断します。
- 重大な範囲制約では、意見を表明できるかを判断する：必要な証拠を得られないことだけを理由に、統制が無効と断定します。
- 重要な不備は組み合わせも評価し、書面で伝える：単独で評価したときは軽いので、関連する不備をまとめて評価しません。

## aud-materiality（AU-C 320 / 450）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| taken as a whole | 財務諸表全体の重要性 | 手続実施上の重要性を選ぶ |
| reduce aggregation risk | 手続実施上の重要性を低めに設定 | 全体の重要性と同じ金額にする |
| accumulate identified misstatements | 明らかに僅少なものを除いて集計 | 全体の重要性未満をすべて除く |
| affects compliance with a debt covenant | 契約順守への影響も見る | 金額だけで判断する |
| actual results differ substantially from expectations | 重要性・手続への影響を見直す | 計画時の判断を維持する |
| particular classes of transactions, account balances, or disclosures | 必要に応じて個別の重要性を設定 | 全体の重要性を一律に当てはめる |

**こう間違える**

- 手続実施上の重要性は、手続の範囲を決める：見つけた $50,000 が $80,000 未満という理由で集計を外します。
- 明らかに僅少かは、誤りの性質や状況も見て決める：$5,000 未満の誤りをすべて機械的に除きます。
- 期末は、個別・合計を金額と性質の両方で評価する：$54,000 が $120,000 未満なので、契約に与える影響を検討しません。

## aud-opinion-types（AU-C 705 / AU-C 706 / AU-C 570）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| management refused to permit confirmation | 代替手続で証拠が得られたかを確認 | すぐに限定意見にする |
| unable to apply alternative procedures | 範囲の制限。次に広範かどうか | 不適正意見にする |
| material but not pervasive | 原因にかかわらず限定意見 | 金額が大きいので不適正意見にする |
| material and pervasive / GAAP departure | 不適正意見 | 意見差控えにする |
| material and pervasive / scope limitation | 意見差控え | 不適正意見にする |
| substantial doubt … adequately disclosed | 無修正意見＋継続企業の区分 | 限定意見にする |
| emphasize a matter | 強調事項。意見は無修正 | 修正付き意見だと考える |
| the auditor is not independent | 意見差控え（独立していない旨を記載） | 限定意見にする |

**こう間違える**

- 意見を分けるのは「金額の大きさ」ではなく「広範かどうか」：「金額が重要だから不適正意見」と判断してしまう。重要性は「修正するかどうか」、広範性は「どの修正意見か」を決めます。
- 経営者が手続を拒否しても、それだけでは限定意見にならない：「経営者が確認を拒否した＝範囲の制限＝限定意見」と短絡する。
- 意見を修正しないケース：継続企業・強調事項・その他の事項：「重要な疑義がある＝限定意見」と答える。疑義そのものは修正の理由になりません。
- 不適正意見・意見差控えのとき、部分的に「適正」と言わない：意見差控えにしたうえで、「ただし現金と売掛金は適正」と書き添えてよいと考える。

## aud-pps-sampling（AU-C 530 / AS 2315）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| sampling interval of $10,000 | 金額の間隔。項目の残高と比べる | 1万件ごとに選ぶ |
| book value exceeds the interval | 差額をそのまま使う | 割合 × 間隔で計算する |
| tainting percentage | 分母は、その項目の帳簿残高 | 監査で確かめた金額や間隔で割る |
| upper misstatement limit | 許容額と比べるのはこれ | 推定額だけで受け入れる |
| increase in tolerable misstatement | サンプル数は減る | サンプル数が増える |
| risk of incorrect acceptance | 誤った残高を受け入れるリスク。監査の有効性に関わる | 正しい残高を退けるリスクと混同する |
| zero or negative balances | 別に取り出して調べる | PPSで自動的に選ばれる |
| unrecorded payables | 期末後の支払いから選ぶ | 買掛金の帳簿から選ぶ |

**こう間違える**

- 間隔以上の項目は、広げない：顧客4にも割合を使い、1,500 ÷ 22,000 × 10,000 ＝ $682 とします。見つけた誤りより、推定額が小さくなってしまいます。
- 未計上の負債は、買掛金の帳簿から探せない：買掛金の帳簿残高を母集団にしてPPSを使い、completeness（網羅性）を確かめたと考えます。
- 上限が許容額を超えたら、次に何をするか：すぐに不適正意見にします。または、上限が許容額に収まったら、見つけた誤りを忘れてしまいます。収まった場合でも、見つけた誤りの修正を求め、不正の兆候がないかを考えます。

## aud-report-paragraphs（AU-C 570 / 701 / 705 / 706・PCAOB AS 3101 / AS 2415）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| appropriately disclosed; fundamental to understanding the financial statements | 強調事項の候補 | その他の事項と答える |
| relevant to understanding the auditor’s responsibilities | その他の事項の候補 | 注記への注意喚起と読む |
| substantial doubt remains; adequate disclosure | 継続企業の追加区分を検討 | 疑義だけで意見を修正する |
| material omission of a required disclosure | 意見への影響を評価 | 追加区分だけで済ませる |
| engaged to communicate key audit matters | 非発行体のKAMの手がかり | すべての非発行体で必須と読む |
| especially challenging, subjective, or complex auditor judgment | CAMの判定条件の一つ | この条件だけで決める |

**こう間違える**

- 注記の内容か、監査の事情か：必要な財務諸表注記が欠けているので、監査人が強調事項にその内容を書いて済ませる。重要な開示不足なら意見への影響を評価します。
- 継続企業の重大な疑義が残っても、注記が適切なら無修正意見になり得る：継続企業の疑義があるだけで限定意見にする。開示不足の場合は重要性と広範性を評価し、限定付適正意見または不適正意見を検討します。継続企業を前提とすること自体が不適切なら不適正意見です。
- KAMとCAMは、選ぶ条件が違う：重要な勘定なら必ずCAMとする。重要な勘定・開示との関連に加えて、監査判断の難しさなども確認します。KAM・CAMは当該事項に個別の意見を出す区分ではありません。

## aud-revenue-purchase-cycles（AU-C 315・AU-C 330（非公開会社の財務諸表監査））

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| shipped but not billed | 出荷書類から請求書へ | 請求書から出荷書類へ |
| billed but not shipped | 請求書から出荷書類へ | 出荷書類から請求書へ |
| recorded sales did not occur | 仕訳帳から書類へ戻る | 書類から仕訳帳へ進む |
| receives checks and posts to A/R | custody と記録の兼務。lapping | 合計が合うので問題なし |
| approves credit / sales department | 営業が与信も承認していないか | 売上が増えるので営業が承認 |
| blind copy of the purchase order | 数量を自分で数えさせる | 受領部門への情報を全部遮断する |
| duplicate payment | 支払者が書類に PAID の印 | 小切手の連番だけで防げる |
| inquiry only | 観察・閲覧・再実施を足す | 回答があれば有効と判断する |

**こう間違える**

- 漏れを探すときは、帳簿の外から始める：請求漏れを調べるのに請求書からサンプルを取ります。請求書がある取引しか選ばれないので、3件は出てきません。
- 入金を扱う人が記帳もすると、ラッピングが隠せる：売掛金の合計と総勘定元帳が合っているので問題ないと考えます。lappingは合計を合わせたまま、顧客ごとの消し込みをずらします。
- 分掌のテストは、書類だけでなく観察も使う：担当者に「分けています」と聞いて終わりにします。または、観察した日の様子だけで、1年中そうだったと結論づけます。
- 受領書の数量は、数えた人の数量でなければ意味がない：受領部門に注文書を渡さないことが統制だと考えます。何の納品かを確認できるように写しは渡し、数量だけを隠します。
- 支払う人が書類を消し込み、二重払いを防ぐ：署名済みの小切手を、買掛金の担当に返して郵送してもらいます。記録する人が資産を扱うことになります。

## aud-review-compilation（AR-C 70 / AR-C 80 / AR-C 90; SSARS No. 27）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| limited assurance | レビュー | 調製と混同 |
| inquiries and analytical procedures | レビューの中心手続 | 監査の詳細テストが必須と考える |
| not independent | レビュー不可・調製は開示 | すべての業務が不可 |
| no assurance on each page | 作成 | 監査意見の差控えと混同 |
| compilation report | 保証なしでも報告書あり | 作成と混同 |
| unable to obtain sufficient appropriate review evidence | レビューの辞退 | 意見差控え |
| substantially all disclosures omitted | CPAの専門的判断で誤解を招かないか＋省略表示 | 自動的に業務不可 |

**こう間違える**

- 独立性欠如の扱い：保証なしだから調製でも独立性の検討不要と答える。
- レビューは何でも質問・分析だけで終わらない：調製のように不自然な数値を放置する／監査の意見差控えをそのままレビューに適用。
- 開示を実質的にすべて省略した財務諸表：「経営者に悪意がない」と聞いただけで省略を許容する／注記を省略した場合は必ず辞退、と判断する。
- 作成業務の「報告書なし」には注意：報告書不要なので財務諸表に何も記載しなくてよいと判断する。
- 契約変更は理由が重要／CASの例外：財務諸表の作成を伴うサービスなら例外なく AR-C 70 が適用される、と決めつける。

## aud-risk-model（AU-C 200 / AU-C 315 / AU-C 330）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| acceptable level of detection risk decreases | 実証手続を厳しく（期末日・強い証拠・件数増） | 期中に移す・件数を減らす |
| assessed level of control risk increases | 発見リスクは下がる | 発見リスクも上がる |
| the auditor can control / reduce | 発見リスクだけ | 固有リスク・統制リスクを選ぶ |
| assess control risk below the maximum | 統制テストで運用状況を確かめる | 理解（ウォークスルー）だけで済ませる |
| omit substantive procedures | 重要な勘定では省略できない | RMM が低いので省略できる |
| confirmations as of an interim date | RMM が低いときの選択肢 | RMM が高いときに選ぶ |
| significant risk | 個別に対応した実証手続（詳細テストを含む） | 分析的手続だけで済ませる |

**こう間違える**

- RMM と発見リスクは逆の関係：「リスクが高いから発見リスクも高い」と同じ向きに動かしてしまう。
- RMM が低くても、重要な勘定の実証手続はゼロにできない：統制が有効なので、重要な売掛金について実証手続を省略して統制テストだけで済ませる。
- 統制リスクを下げるには統制テストが必要：内部統制を理解した（整備されていることを確かめた）だけで、統制リスクを低く評価する。
- 監査人は固有リスク・統制リスクを「下げられない」：「統制テストを増やせば統制リスクが下がる」と考える（テストは統制リスクを評価するためのもの）。

## aud-subsequent-events（AU-C 560 / ASC 855）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| conditions existed at year-end | 期末の金額を修正する | 注記だけで済ませる |
| bankruptcy after year-end | 倒産の原因が期末にあったか | 必ず修正する |
| date of the auditor's report | 後発事象の手続はこの日まで | 発行日まで調べ続ける |
| report release date | この日の前か後かで、とれる対応が変わる | 報告書の日付と混同する |
| except as to Note X | 追加の責任は注記Xだけ | 全体の手続を延長したと考える |
| subsequently discovered facts | まず経営者と協議する | すぐに意見を撤回する |
| written representations | 必要だが、他の手続の代わりにならない | これだけで証拠は十分とする |

**こう間違える**

- 倒産でも、修正しないことがある：「倒産＝修正」と覚えていて、原因となった災害の日付を読み飛ばします。
- 日付の後は、調べる義務はないが、無視もできない：「調べる義務がない」を「何もしなくてよい」と読み替えます。
- 二重日付と、新しい日付：手続を延長していないのに、報告書全体を新しい日付にします。
- 経営者が直さないとき：発行後なのに、発行済みの報告書の意見を差し替えるだけで終わりにします。

## bond-effective-interest（ASC 835-30 / ASC 470-50）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| stated rate / coupon rate | 現金で払う利息だけに使う | 利息費用の計算に使う |
| market rate / effective rate / yield | 発行価格の割引と利息費用に使う | 支払利息の計算に使う |
| carrying amount at the beginning of the year | 毎年の簿価で費用を出す | 発行価格を毎年使う |
| interest payable semiannually | 利率は半分、回数は2倍 | 年率・年数の係数をそのまま使う |
| plus accrued interest | 経過利息は本体価格とは別 | プレミアムとして処理する |
| bond issue costs | 簿価から控除し、利息費用として配分 | 資産として計上する |
| retired at 102 / reacquired | 払った額と償還時の簿価を比べる | 額面と比べる |
| gain or loss on extinguishment | 通常の損益 | 特別損益にする |

**こう間違える**

- 利息費用に使うのは「期首の簿価」と「市場利率」：Year 2 も発行価格 462,092 に10%を掛けて 46,209 にする／額面 × 10% ＝ 50,000 にする。
- 利払日の間に発行したら、経過利息を上乗せで受け取る：受け取った現金 304,500 を社債の発行価格として、プレミアム 4,500 を計上する。
- 発行費は資産にせず、社債の簿価から引く：発行費を繰延資産（deferred charge）として計上し、社債の簿価を 980,000 にする（以前の処理）。
- 早期償還の損益は「払った額 − 償還時の簿価」：額面と比べて損失 10,000 にする（未償却の割引額 17,356 を落とす）／特別損益として表示する。

## business-combination-acquisition（ASC 805-10／805-20／805-30、ASC 810）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| obtained control | いつ初めて支配を得たか | 契約を署名した日で自動判定 |
| carrying amount of net assets | 帳簿価額と取得日測定額の区別 | 帳簿上の純資産760を引く |
| acquisition-date fair value of the NCI | 与えられたNCIの公正価値 | 親会社が払った単価をそのまま当てはめる |
| acquisition-related legal fees | 弁護士報酬を対価から分ける | のれんに含める |
| previously held equity interest | 支配を得た日の公正価値 | 簿価で足す |
| after reassessing the measurements | 差が負なら再点検後に割安購入益 | 負ののれんを計上 |

**こう間違える**

- 80%取得でも、連結で取り込む資産・負債は100%：純資産を900 × 80% = 720とする。対価820から単純に逆算してNCIを205とする。
- 弁護士報酬と、旧株主に渡す対価を分ける：取得対価を832と置いて、のれんを112にする。
- 段階取得では、先に保有していた持分も取得日で測る：今回支払った金額だけでのれんを計算する。既保有持分の取得時原価をそのまま使う。
- 差がマイナスなら、まず測定を再点検する：割安購入益をマイナスののれんとして資産の部に残す。
- 取得日が後から分かった事実の基準点になる：取得後に新たに起きた損傷まで、取得日から存在したものとしてのれんに付け替える。

## cash-flow-indirect（ASC 230）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| gain on sale of equipment | 営業CFから引き、代金全額を投資CFへ | 売却益を足す／投資CFに売却益だけを入れる |
| increase in accounts receivable | 引く | 資産が増えたので足す |
| decrease in accrued liabilities | 引く | 足す |
| amortization of bond premium | 引く | 割引と同じく足す |
| equity in earnings of investee | 引く（受け取った配当は足す） | 足す |
| dividends payable increased | 営業の調整には入れない（財務） | 負債の増加として足す |
| dividends received / interest paid | 営業 | 投資・財務にする |
| acquired a building by issuing a note | 現金が動かないので注記で開示 | 投資の支出と財務の収入にする |

**こう間違える**

- 売却益は引き、売却代金は全額を投資CFへ：売却益 8,000 を足してしまう／投資CF に簿価 22,000 や売却益 8,000 だけを入れる。
- 運転資本の調整は「営業の」資産・負債だけ：未払配当金の増加を「負債の増加」として営業CFに足す。
- 社債の割引・プレミアムと持分法の向き：プレミアムの償却を割引と同じく足してしまう／受け取った配当を投資CFに入れる。
- 引当金・評価損・繰延税金も「現金が動かない」グループ：DTA の増加を「資産が増えた」ではなく費用の戻しと考えて足してしまう。

## consolidation-intercompany（ASC 810-10-45）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| resold 70% to outsiders | 利益を消すのは残りの30% | 70%分を消す |
| markup on cost | 率 ÷（1＋率）で売価の率に直す | 原価の率を在庫の売価に掛ける |
| gross profit on sales | 在庫金額にそのまま掛ける | 1＋率で割ってから掛ける |
| remaining useful life | 超過した償却費を戻す | 売却益を消すだけで終える |
| sold land to subsidiary | 外部に売るまで利益を消し続ける | 年数で償却して実現させる |
| subsidiary sold to parent | 全額消去し、非支配持分への配分を確認 | 親の持分%分だけ消す |
| purchased from an outside investor | 帳簿価額との差を当期の損益にする | 差額を繰り延べる |
| subsidiary declared dividends of $10,000 | 親の受取 8,000 を消し、非支配分 2,000 は非支配持分の減少 | 10,000 全額を親の収益にする |

**こう間違える**

- 商品：売上は全額、利益は残った分だけ：利益の全額 30,000 を消すか、売れた70%分の 21,000 を消してしまいます。原価に対する率をそのまま掛けると 12,000 になります。
- 設備：利益は、毎年の減価償却で少しずつ実現する：売却益 30,000 だけを消して、償却費の 6,000 を戻し忘れます。簿価が 42,000 になり、正しい 48,000 と合いません。
- 2年目は、前の年の利益を利益剰余金で直す：2年目にも Gain on sale を消そうとします。売却益は1年目の損益なので、2年目の帳簿にはありません。
- 子会社が親会社に売るとき（upstream）は、非支配持分にも影響する：upstreamで消去額そのものを 9,000 × 80% ＝ 7,200 にしてしまいます。在庫と利益から消すのは 9,000 の全額です。
- 社債：帳簿にない損益が、連結にだけ現れる：差額を社債の満期まで償却するか、額面と取得価格だけを比べます。比べる相手は帳簿価額（割引・プレミアムを反映した金額）です。

## debt-securities-classification（ASC 320 / ASC 326-20 / ASC 326-30）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| positive intent and ability to hold to maturity | 意思と能力の両方を確かめる | 満期日が書かれているだけで HTM にする |
| purchased principally for sale in the near term | トレーディングの公正価値変動は損益 | 未売却なので OCI にする |
| unrealized holding loss on an available-for-sale debt security | 信用要因とそれ以外を分ける | 値下がりを全額 OCI にする |
| fair value is below amortized cost | AFS の信用損失引当金の上限を出す | 回収不足の見積額を上限なしで計上する |
| more likely than not required to sell before recovery | 償却原価を公正価値まで直接切り下げる | 信用損失以外を OCI に残す |
| sold the available-for-sale debt security | 対応する AOCI を取り崩す | 売却後も AOCI に残す |
| effective interest rate / stated interest rate | 利息収益には実効利率、現金利息には表面利率 | 受取現金をそのまま利息収益にする |

**こう間違える**

- AFS の信用損失には上限がある：$3,200 を丸ごと OCI に入れて、信用損失費用 $1,200 を落とす。
- AFS を売ると決めたら、値下がり全体を損益へ：売却を決めた後も $2,000 を OCI に残す。
- AFS を売却したら、過去の評価差額を残さない：売却代金 $93,600 と表示額 $93,600 が等しいため、売却期の損益も $0 とする。
- 保有目的の変更で過去の損益は戻さない：$3,200 の評価損を損益から取り消して、全額を OCI に移す。

## deferred-taxes-temporary-differences（ASC 740）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| interest on municipal bonds | 永久差異。DTA・DTL は作らない | 一時差異として DTL を作る |
| deductible when paid / when incurred for tax | 会計が先に費用 → DTA | DTL と取り違える |
| taxable when received | 前受収益 → DTA | DTL にする |
| enacted tax rates for future years | 解消年度の成立済み税率で測る | 当期の税率を全体に掛ける |
| balance at the beginning of the year | 繰延税金費用は残高の差 | 期末残高をそのまま費用にする |
| more likely than not that some portion will not be realized | 評価性引当金で DTA を減らす | DTL を計上する |
| classified balance sheet | 繰延税金はすべて非流動 | 解消時期で流動に分ける |
| total income tax expense | 当期税金 ＋ 繰延税金費用 | 当期の未払法人税だけを答える |

**こう間違える**

- 繰延税金費用は「残高の差」で出す：期首残高を無視して、期末の DTL 15,000 をそのまま繰延税金費用にしてしまう。
- 税率は「解消する年度の成立済み税率」：当期の税率25%を全体に掛けて 15,000 にする。
- DTA は回収できる分だけ。評価性引当金：評価性引当金を DTL として計上する／実現しない分を DTA から直接消して引当金を使わない。
- 表示は非流動で、同じ納税単位・税務管轄ごとに相殺：製品保証の DTA は翌年に解消するからと、流動資産に表示する。

## discontinued-operations（ASC 205-20 / ASC 360-10）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| strategic shift with a major effect | 主要な事業や地域からの撤退か | 売却目的保有なら必ず非継続事業 |
| from January 1 to September 30 | 決める前の損益も入れる | 決めた日より後だけ集める |
| fair value less costs to sell | 売却費用を引いてから帳簿価額と比べる | 公正価値とだけ比べる |
| expected operating losses next year | 起きた年に計上する | 今年の評価損に足す |
| net of tax | 税率を掛け、利益なら税額、損失なら軽減額を引く | 税引前の金額を答える |
| general corporate overhead | 継続事業に残す | 売却する事業に配分する |
| to be abandoned | 閉鎖が終わるまで使用中の資産 | 決めた日から償却を止める |
| comparative income statement | 過年度も組み替える。純利益は同じ | 当期だけ分ける |

**こう間違える**

- 売却を決めた日ではなく、期首から分ける：10/1 より後の損失だけを集め、（40,000 ＋ 70,000）× 75% ＝ $82,500 とします。
- 来年の赤字は、先に計上しない：見込みの損失を足し、（230,000 ＋ 30,000）× 75% ＝ $195,000 とします。
- 本社の共通費は、継続事業に残す：社内の部門別の損益をそのまま使い、配分された共通費まで非継続事業に入れます。
- 売らずに閉鎖する事業は、閉鎖が終わってから：閉鎖を決めた日に、売却のときと同じように非継続事業へ移します。

## eps-diluted（ASC 260-10-45 / ASC 260-10-50）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| weighted-average common shares outstanding | 基本EPSの分母は期間加重平均 | 期末普通株式数で割る |
| average market price / year-end market price | 自己株式法では期間の平均株価を使う | 期末株価で買い戻す |
| proceeds from assumed exercise | 仮定受取額を買戻し株数へ変換 | 行使株数を全て分母に足す |
| convertible preferred stock | 基本EPSで控除した配当を戻す | 配当を税引後に直す |
| interest expense on convertible bonds | 利息を税引後で戻す | 税引前の利息をそのまま足す |
| issued on July 1 | 発行日からの期間を反映する | 期首からあったものとして扱う |
| income from continuing operations | 非継続事業がある場合の希薄化の判定基準 | 純利益で希薄化を判定する |

**こう間違える**

- オプションは発行株数から買戻し株数を引く：買戻しを忘れて30,000株すべてを足し、オプション反映後を $560,000 ÷ 230,000株 ＝ 約 $2.43 とする。
- 比較する相手は直前のEPS：すべてを基本EPS $2.80 とだけ比較して転換社債を加える。例では $627,000 ÷ 242,000株 ≈ $2.5909 となり、組み込む前の約 $2.5862 より高くなります。
- 社債の利息は税引後、優先配当はそのまま：社債の $36,000 を全額戻す、または優先配当 $40,000 を税引後の $30,000 にしてしまう。
- 期中に発行した証券は発行日から数える：期中発行なのに、年間の分母に12,000株をそのまま加える。

## equity-method-basic（ASC 323）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| cash dividends received | 投資勘定を減らす。P/L には入れない | 配当を収益に足す |
| fair value of … exceeded its carrying amount | どの資産か確認して償却する（土地なら償却しない） | 差額全体を償却する／償却を忘れる |
| remaining in … ending inventory | 内部利益の持分%分を引く | 全額を消去する／消去を忘れる |
| acquired on July 1 | 利益も償却も月割りにする | 年間の利益をまるごと取り込む |
| guaranteed the obligations | ゼロを超えて損失を計上する | 投資勘定ゼロで止めてしまう |
| purchased an additional …% | 持分法への切替。過去はさかのぼらない | 過去の年度を遡及修正する |
| cumulative preferred stock | 優先配当を引いてから持分%を掛ける | 純利益にそのまま%を掛ける |
| 19% / 25% だけが書かれている | 役員派遣・反対などの事実がないか本文を確認する | 比率だけで方法を決める |

**こう間違える**

- 取得原価と簿価の差額（basis difference）：差額 $100,000 全体を10年で割って $10,000 を毎年引いてしまう。のれん相当分まで償却すると持分法投資利益が $4,000 小さくなります。
- 内部利益の消去（intra-entity profit）：連結の感覚で $20,000 を全額消去してしまう。持分法で消すのは持分%分（$6,000）だけです。
- 期中に取得したとき：年間の純利益に30%を掛けて $120,000 を取り込む。取得前の利益は取得原価に含まれているので、取り込むと二重になります。
- 投資先が大きな損失を出したとき：翌年の $40,000 をそのまま全額取り込む。未計上の損失 $30,000 を先に埋めるのを忘れています。
- 持株比率が変わったとき：15%保有から25%に買い増した問題で、過去の年度も持分法だったことにして修正する。2016年の基準改正（ASU 2016-07）以降はさかのぼりません。古い問題集の解説には「遡及修正する」と書かれていることがあるので注意してください。

## government-funds-basis（GASB Statement No. 34（政府全体・ファンド財務諸表）、No. 54（政府系ファンド）、No. 84（受託活動））

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| general fund | 政府系ファンドの報告か | 発生主義で長期保有資産を計上します。 |
| available | 当期負債に充てられる回収時期か | 収益を期末までの現金受領額に限ります。 |
| capital outlay | 政府系ファンドでは支出か | 政府系ファンドで減価償却します。 |
| fees charged to external customers | 外部への有料事業か | 料金を一般財源の税収として扱います。 |
| services to other departments at cost | 庁内向けの原価回収か | 外部向けの enterprise fund にします。 |
| held in trust for pension beneficiaries | 市の活動に使える資源か | 市全体の財務諸表に受託ファンドを足します。 |

**こう間違える**

- 消防車を買うと、General Fund と市全体で処理が違う：購入額 $240,000 を General Fund の固定資産にします。
- 修正発生主義の収益は、測定可能で利用可能かを見る：現金を受け取った $65,000 だけを認識します。
- 料金を払う相手は市民か、庁内の部門か：料金を取っていることだけを見て、庁内整備も enterprise fund と判定します。

## inventory-lcnrv（ASC 330-10-35）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| first-in, first-out / weighted-average | 原価とNRVを比較 | 再調達原価を使う |
| last-in, first-out / retail inventory method | 上限・下限つきの市場価額を先に計算 | 原価とNRVだけを比べる |
| estimated costs of completion, disposal, and transportation | 見込売価から差し引く | 見込売価をそのままNRVにする |
| normal profit margin | LCMの下限を求めるときに使う | FIFOでも利益幅を引く |
| current replacement cost | LCMで上限・下限との位置関係を確認 | 原価と直接比較 |
| recovered in the following year | 前期末の切り下げで原価が更新されたか | 元の原価に戻す |

**こう間違える**

- NRVで引くのは、完成・販売処分・輸送にかかる費用：$90 から利益幅 $12 まで引き、FIFOでも $78 にする。
- LCMは、市場価額を決めてから原価と比べる：再調達原価 $65 をそのまま採用して、評価損を $35 にする。
- 年末に切り下げた額が翌期の原価になる：翌年に $10 の戻入を計上して、原価を $100 に戻す。

## lease-lessee-classification（ASC 842-20）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| reasonably certain to exercise the renewal option | 延長期間もリース期間に入れる | 解約できない期間だけで判定する |
| implicit rate is readily determinable | 貸手の計算利子率で割り引く | 借手の追加借入利子率を使う |
| payments due at the beginning of each year | 1回目は割り引かない（期首払いの係数） | 期末払いの係数を使う |
| lease incentive received from the lessor | 使用権資産から引く | 使用権資産に足す |
| based on a percentage of sales | 変動支払。負債に入れない | 見込み額を負債に入れる |
| title transfers at the end of the lease term | 耐用年数で償却 | リース期間で償却 |
| single lease cost / straight-line basis | オペレーティング。使用権資産は差額で減らす | 償却と利息を2本立てで計上する |
| term of 12 months or less | 短期リースの簡便法を選べる | 必ず負債を計上する |

**こう間違える**

- 負債の残高は同じ。違うのは費用と使用権資産の残高：オペレーティングでも使用権資産を 102,000 ÷ 5 ＝ 20,400 減らしてしまう／オペレーティングの費用を支払額 26,380 と答える（初期直接コストの配分 400 を忘れる）。
- リース期間は「合理的に確実な延長」まで含める：解約できない3年だけで 3 ÷ 6 ＝ 50% と計算し、オペレーティングにしてしまう。
- 使用権資産の調整は「＋前払・＋初期直接コスト・−インセンティブ」：インセンティブを足してしまう（67,500）／弁護士への相談料まで初期直接コストに入れる。
- ファイナンスの償却期間：所有権が移転するのにリース期間4年で割って 20,000 にする。

## loss-contingency-accrual（ASC 450-20）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| probable | 金額も見積もれるか | これだけで計上する |
| no amount is a better estimate | 下限を計上する | 真ん中を計上する |
| best estimate within the range | その金額を計上する | 下限を計上する |
| reasonably possible | 注記だけ | 計上する |
| settled after year-end, before issuance | 原因が期末前なら、和解額を計上する | 期末の見積額のままにする |
| occurred after year-end | 計上しない。重要なら注記 | 期末の負債にする |
| counterclaim / expected recovery | 負債と相殺しない | 差額だけを計上する |
| guarantee of another's debt | ごく低い可能性でも注記 | 何もしない |

**こう間違える**

- 範囲で見積もるときは、まず「最も適切な金額」を探す：訴訟1で、真ん中の $275,000 や上限の $350,000 を計上します。
- 期末後にわかったことは、原因の日付で分ける：訴えられた日や和解した日で判断します。見るのは、事故など原因が起きた日です。
- 偶発利得は、実現するまで計上しない：損失と同じように、可能性が高いからと利得を計上します。損失の負債と相殺するのも誤りです。
- まだ訴えられていない損失、漠然とした備え：請求がないので何もしない、または、慎重にするために一般的な備えを負債にします。

## nfp-contributions-net-assets（ASC 958-605-25、958-605-45、958-205-45）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| right of return | 実質的なハードルもあるか | 『返金』の一語だけで判定します。 |
| restricted to the purchase of materials | 単なる使途指定か | 使う日まで収益を繰り延べます。 |
| board-designated | 指定したのは理事会か寄付者か | すべて制限ありにします。 |
| restriction was satisfied | 認識済み収益の区分が動くか | 同じ寄付を再び収益に足します。 |
| pledge subject to matching funds | 必要額を集めなければ支払義務がなくなるか | 達成前に無条件の未収寄付金として計上します。 |
| maintain the principal in perpetuity | 寄付者による元本維持の指定か | 期間の指定がないから制限なしにします。 |

**こう間違える**

- 条件達成前に受け取った寄付は前受金：現金を受け取った時点で $12,000 を制限ありの寄付収益にします。
- 使途の指定だけなら、使う前から寄付収益：翌期に $2,000 をもう一度寄付収益に足します。
- 使途を決めたのが誰かを確認する：内部で用途が決まった時点で、寄付者の制限ありへ振り替えます。

## ppe-impairment-held-for-use（ASC 360-10）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| undiscounted future net cash flows | 使用目的の回収可能性 | 直接測定に使う |
| carrying amount is recoverable | 使用目的の損失ゼロ | 公正価値低下だけで認識 |
| fair value | 使用目的の測定 | 割引前CFを引く |
| costs to sell | 売却目的の公正価値から控除 | 控除しない |
| classified as held for sale | 償却停止 | 翌年も償却 |
| previously recognized impairment loss | 使用目的は戻し入れ禁止 | 回復時に利益認識 |
| strategic shift with a major effect | 非継続事業の判定 | 売却目的だけで決める |

**こう間違える**

- 使用目的：CFは判定、公正価値は測定：120,000 − 100,000 ＝ 20,000 を減損額にしてしまう。
- 売却目的：売却費用まで引く：売却費用5,000を無視し、40,000を答える。
- 回復は売却目的のみ、上限あり：75,000→130,000の55,000全額を利益にする。
- 売却予定＝非継続事業ではない：売却目的に分類したというだけで損失を税引後の非継続事業区分へ移す。

## refinancing-current-liabilities（ASC 470-10）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| intends to refinance | 意思だけでは足りない。能力を示す出来事が発行日までにあるか | 意思があるだけで固定負債にする |
| up to 80% of the value of the collateral | 上限 ＝ 担保価値 × %。短期債務の額と小さい方 | 融資枠の額や債務の全額で固定負債にする |
| paid … with cash on hand, then issued bonds | 流動資産で先に返済 → 流動負債のまま | 後の長期借入を見て固定負債にする |
| issued common stock … used the proceeds | 調達額まで流動負債から外す（資本には入れない） | 負債を消す／資本に足す |
| financial statements were issued on … | 判断はこの日まで。日付を時系列に並べる | 発行日より後の出来事を使う |
| cancelable at the lender's discretion | 能力が示されたことにならない → 流動負債 | 契約があるだけで固定負債にする |
| agreement expires within one year | 1年以内に切れる契約は能力の根拠にならない | 契約があるだけで固定負債にする |
| violated a debt covenant | 返済を求められるなら流動負債。免除（waiver）を確認 | 満期だけで固定負債にする |

**こう間違える**

- 固定負債にできる金額には上限がある：契約の融資枠（例えば「$800,000 まで」）だけを見て、担保の75%制限を見落とし $800,000 全額を固定負債にしてしまう。
- 「先に現金で返して、後から借りた」は借換えではない：発行日までに長期の資金調達をしているので固定負債にしてしまう。順番（返済が先か、調達が先か）を必ず確認してください。
- 株式の発行でも借換えになる：「株式で調達したなら資本に入る」と考えて、B/S日の負債から $250,000 を消してしまう。B/S日時点では負債は残っており、分類が変わるだけです。
- 判断に使えるのは発行日までの出来事だけ：問題文の日付を並べずに読み、発行日（例：3月20日）より後の4月1日の借換契約を根拠に固定負債にしてしまう。日付は必ず時系列に並べ直してください。
- 契約違反で返済を求められる長期債務（関連論点）：「満期が5年後だから固定負債」と満期だけで判断する。返済を求められる状態（callable）かどうかを先に確認してください。

## revenue-five-step（ASC 606）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| standalone selling prices | 比率で配る。定価をそのまま収益にしない | 独立販売価格の額をそのまま収益にする |
| could be performed by other entities / sold separately | 別個の履行義務として分ける | 機械とまとめて1つにする |
| regularly sells B and C together at a discount | 値引きをその組み合わせだけに配る | 全部の履行義務に比率で配る |
| highly variable / not yet established | 残余アプローチを使える | 分かっている価格があるのに残余アプローチを使う |
| payment is due only after both items are delivered | 1つ目を納めた時は契約資産 | 売掛金を計上する |
| received in advance / prior to transfer | 契約負債。提供した分だけ収益へ | 入金額を全額収益にする |
| over the two-year service period | 期間で按分（月割り） | 引渡し時に全額を収益にする |
| sales taxes collected on behalf of | 取引価格から除く | 税込みの額を収益にする |

**こう間違える**

- 値引きは、原則としてすべての履行義務に比率で負担させる：定価どおり機械 $100,000・据付 $10,000 を収益にして、残りの $10,000 を保守に回す（保守だけが値引きを全部負担した形になる）。
- 値引きが特定の組み合わせのものと分かるときは、そこだけに配る：3つ全部に比率で配って A ＝ 95,000 × 60/110 ＝ $51,818 にしてしまう。
- 独立販売価格が分からないときの見積り方：独立販売価格が分かっているのに、手軽な残余アプローチで計算してしまう。
- 契約資産・債権・契約負債の使い分け：X を納めた時点で売掛金 $18,000 を計上する（まだ請求できないので債権ではない）。

## revenue-over-time-poc（ASC 606 / ASC 605-35）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| estimated costs to complete | 累計の原価を足して、総原価にする | そのまま分母に使う |
| costs incurred during Year 2 | 前年までの原価を足して、累計にする | 当期の原価だけで進捗度を出す |
| costs incurred to date | もう累計なので、足さない | 前年の原価をもう一度足す |
| revised its estimate | 最新の見積りで累計を計算し直す | 前年の収益を修正する |
| billings / collections | 契約資産・契約負債と売掛金だけに使う | 請求額や回収額を収益にする |
| expected loss on the contract | 損失の全額と、前年の利益の取り消し | 進捗度を掛けた分だけ計上する |
| no alternative use | 支払いを請求できる権利もあるか | これだけで一定期間と決める |

**こう間違える**

- 見積りが変わっても、前年は直さない：見積総原価を古い $960,000 のまま使うと、進捗度が62.5%になり、Year 2 の収益が $450,000 になります。Year 2 の原価 $360,000 だけで進捗度を出すと、$432,000 になります。
- 進捗を表さない原価は、進捗度から外す：475 ÷ 1,000 ＝ 47.5% として、収益を $570,000 にします。届いただけの設備を、工事の進みに数えています。

## treasury-stock-par-value（ASC 505-30）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| cost method | 再発行は買った値段と比べる | 額面や発行価格と比べる |
| par value method | 買い戻した日に APIC を消す | 買った値段を全額入れる |
| reissued above cost | APIC を増やす | gain を net income に入れる |
| reissued below cost | APIC の残高を先に使う | 全額を loss にする |
| retired the shares | 株数の分の額面とAPICを消す | APIC の残高を全部消す |
| shares issued / outstanding | 買い戻しで減るのは outstanding | issued も減らす |
| dividends declared per share | 自己株式を除いた株数 | 発行済の株数を使う |
| total stockholders’ equity | 動いた現金の分だけ増減 | 方法で合計が変わるとする |

**こう間違える**

- 原価法の不足は、先に APIC、次に Retained earnings：不足の 2,500 を全部 retained earnings から引くか、損失として net income に入れます。
- 額面法では、買い戻した日に差額を処理する：払った現金 26,000 から額面 5,000 を引いた 21,000 を、全部 APIC から引きます。消せるのは、発行時の 15,000 です。
- 消却では、その株数の分だけ発行時の記録を消す：APIC の残高 150,000 を全部消します。消すのは 100株 × 15 ＝ 1,500 だけです。
- 配当とEPSは、流通している株数で計算する：発行済の 10,000株で計算して、20,000 とします。
- 最後に残る違いは、APIC と Retained earnings の内訳：方法を変えると資本の合計も変わる、と考えます。払った現金と受け取った現金は、どちらの方法でも同じです。

## warranty-liability（ASC 460 / ASC 606）

| 問題文の言葉 | 確認すること | よくある誤答 |
|---|---|---|
| actual warranty costs incurred | 支出額は負債を減らすだけ。費用は売上 × 率 | 支出額を費用にする |
| estimated at 2% in the year of sale and 3% in the following year | 販売した年に合計5%を費用にする | 翌年分を翌年の費用にする |
| warranty liability at December 31 | 期首 ＋ 費用 − 支出、または見積総額 − 支出累計 | 当期の費用額をそのまま答える |
| sold separately / separately priced | サービス型。前受にして期間で収益 | 販売時に費用と負債を見積もる |
| extended warranty for three years | 受け取った額 ÷ 年数を毎年の収益に | 全額をその年の収益にする |
| revised its estimate | 見積りの変更。当期以降で調整 | 過去の年度を修正する |
| deductible when paid（税務） | 負債残高が将来減算一時差異 → DTA | DTL と取り違える |

**こう間違える**

- 費用は「売上 × 率」、支出額ではない：「実際にかかった費用」と読んで $25,000 を費用にしてしまう。これは見積りができないときの方法で、GAAP の原則ではありません。
- 保証期間が複数年で、率が年ごとに分かれているとき：販売年の2%だけを費用にして、翌年の3%を翌年の費用にしてしまう。翌年分も販売した年に見積もって計上します。
- サービス型は前受で受けて、期間で収益にする：アシュアランス型と同じように、販売時に費用と負債を見積もってしまう／受け取った $90,000 を全額その年の収益にしてしまう。
- 見積りを変えたときは過去を直さない：前年度の費用が少なすぎたとして、前期の数字を修正（遡及修正）してしまう。
