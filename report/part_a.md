# Part A — Data, Definitions and Decay Evidence (Draft)

## A.1 Motivation

Sloan (1996) documented that firms whose earnings contain a large accrual component have less persistent earnings than firms whose earnings are backed by cash flows, and that stock prices appear not to reflect this difference fully: a hedge portfolio long in low-accrual firms and short in high-accrual firms earned positive abnormal returns. This project revisits that finding with free, public data only, asking two questions. First, does the accruals anomaly still exist in recent decades? Second, how sensitive is the answer to the accrual definition and to portfolio weighting? This part describes the data and definitions, and presents portfolio-level evidence on decay. Later parts triangulate across accrual definitions (Open Source Asset Pricing) and build firm-level accruals from SEC EDGAR filings for QQQ constituents.

## A.2 Data

All data in this part come from the Kenneth R. French Data Library:

- **Accrual-sorted portfolios** (`Portfolios_Formed_on_AC`): monthly value-weighted and equal-weighted returns on decile portfolios formed on accruals, July 1963 to October 2026 (760 months). Portfolios are formed at the end of June each year using the 202610 CRSP database, and include utilities and financials.
- **Fama-French 3 factors** (monthly, 1926-07 to 2026-10): market excess return, SMB and HML.
- **Momentum factor** (monthly, 1927-01 to 2026-10): added in Week 2 for four-factor alphas.

Download dates, URLs and SHA-256 checksums are recorded in `data/SOURCES.md`; `src/download_data.py` reproduces the download. Missing-value codes (-99.99, -999) are converted to NaN; the decile columns contain no missing cells over the sample, and the momentum factor has no missing values within the accrual sample. Returns are converted from percent to decimals.

## A.3 Definition Differences from Sloan (1996)

This is a **conceptual replication**, not a reproduction of Sloan's original sample, which was built from CRSP and Compustat and cannot be reconstructed from free data. Three differences matter:

1. **Accrual definition.** Sloan scaled working-capital accruals by average total assets. The French portfolios sort on AC/B: the change in operating working capital per split-adjusted share from year t-2 to t-1, divided by book equity per split-adjusted share at t-1. The numerator is conceptually similar (working-capital accruals), but the scaler differs (book equity rather than total assets), so firms with different leverage are ranked differently.
2. **Sample composition.** The French portfolios include utilities and financial firms; Sloan's original analysis treated such firms differently. Financial firms' accruals have a different economic meaning, which may attenuate or contaminate the signal.
3. **Portfolio formation.** French portfolios are formed each June using accounting data for fiscal years ending in the prior calendar year, a standard convention to avoid look-ahead bias; Sloan's timing convention was similar in spirit but not identical in detail.

Consequently, results here should be compared with Sloan's in direction and economic magnitude, not figure by figure. Where the two disagree, definition and sample differences are candidate explanations alongside genuine decay — which is why Part B (definition triangulation) matters.

## A.4 Method

The long-short portfolio is the lowest-accrual decile (Lo 10) minus the highest-accrual decile (Hi 10), computed separately for value-weighted (VW) and equal-weighted (EW) returns. Subperiods are 1963-07 to 1996-12 (the original era, 402 months), 1997-01 to 2010-12 (168 months) and 2011-01 to 2026-10 (190 months). Alphas are intercepts from OLS regressions of long-short returns on the Fama-French 3 factors, and on the 3 factors plus momentum, with Newey-West (lag 6) t-statistics. Rolling alphas use 60-month windows. Monotonicity is assessed by the Spearman rank correlation between decile rank (1 = lowest accrual) and mean decile return within each subperiod; a strongly negative correlation indicates the return gradient Sloan's hypothesis predicts.

## A.5 Decay Evidence

**Subperiod means and alphas (VW).** The VW long-short portfolio earned 0.413%/month in 1963–1996 (t = 3.18; FF3 alpha 0.368%/month, t = 3.32), 0.224%/month in 1997–2010 (t = 0.86; alpha 0.300%, t = 1.20), and 0.019%/month since 2011 (t = 0.08; alpha 0.002%, t = 0.01). Adding momentum roughly halves the original-era alpha to 0.178%/month (t = 1.73), because the long-short portfolio then loaded significantly on momentum (loading 0.195, t = 4.19); the four-factor alpha since 2011 is -0.058%/month (t = -0.22). Under either model, there is no detectable residual anomaly in value-weighted portfolios in the most recent subperiod.

**Rolling alpha.** Across 701 overlapping 60-month windows (ending 1968-06 to 2026-10), the FF3 alpha was positive in 78.9% of windows but significant at the 5% level in only 8.6%. The peak window alpha was 1.223%/month (ending 2003-07); the last significant window ended in 2004-02. The trough was -0.921%/month (ending 2024-04, t = -2.16), and the latest window alpha is 0.026%/month (t = 0.05). Sixty percent of windows ending in 2016 or later have non-positive alpha. Overlapping windows are not independent, so these shares describe timing rather than formal test counts, but the pattern — strength concentrated before the mid-2000s, absence thereafter — is clear.

**Monotonicity.** The decile return gradient was strongly monotonic in the original era (VW Spearman rho = -0.855, p = 0.002; EW rho = -0.903, p < 0.001) and is statistically indistinguishable from flat in 1997–2010 (VW rho = -0.261, p = 0.467) and since 2011 (VW rho = -0.382, p = 0.276; EW rho = -0.067, p = 0.855). Decay is therefore not only a shrinking long-short spread; the cross-sectional ordering itself has weakened.

**Equal weighting.** The EW long-short portfolio decays more slowly: mean 0.283%/month since 2011 (t = 1.59; four-factor alpha 0.191%, t = 1.00), against 0.019%/month value-weighted. Because equal weighting overweights small firms relative to value weighting, this is consistent with any remaining effect residing in small caps. However, the absence of monotonicity since 2011 (EW rho = -0.067) qualifies that reading: the EW spread is driven by the highest-accrual decile's poor performance (0.325%/month) while the lowest-accrual decile averaged only 0.608%/month, below several middle deciles. A genuine priced gradient should not look like that; an extreme-decile composition effect might.

## A.6 Transaction Costs and Capacity

All returns above are gross. As an arithmetic illustration, suppose each leg of the long-short portfolio replaces a fraction T of its holdings once a year at the June reformation, so annual traded notional is 4T times capital. The break-even cost per unit traded is then (mean monthly return × 12) / (4T). For the EW portfolio since 2011 this is about 85 basis points per trade at T = 100% (170 bps at T = 50%, 57 bps at T = 150%); for the VW portfolio it is about 6 bps at T = 100%, so any realistic cost eliminates the VW spread. These figures exclude securities-lending fees for the short leg, which for small, high-accrual firms can be substantial or prohibitive, and they assume the gross mean — itself insignificant since 2011 — persists. Actual turnover cannot be observed from portfolio-level data. The correct conclusion is narrow: even before costs, the recent EW effect is statistically fragile and non-monotonic; after plausible small-cap trading and lending costs, its economic significance is doubtful. This is consistent with limits-to-arbitrage explanations of anomaly persistence in hard-to-trade segments, but the present data cannot distinguish that from noise.

## A.7 Limitations

- Definition and sample differ from Sloan (1996) as described in A.3; decay estimates confound genuine change with measurement differences. Part B addresses this by comparing definitions on common ground.
- Portfolio-level data cannot identify mechanisms (market learning after publication, accounting-standard changes such as cash-flow-statement prominence and fair value, changing firm composition, or data-mining bias in the original discovery).
- Subperiod boundaries are conventional, not estimated break points; the rolling evidence mitigates but does not eliminate this concern.
- Alphas depend on the factor model; the momentum result shows model choice matters in the original era.
- Gross returns overstate tradable returns, especially for the equal-weighted, small-cap-tilted version.

## A.8 Summary

On French-library data, the accruals anomaly was economically and statistically present in the original era, weakened after the 1990s, and is undetectable in value-weighted portfolios since 2011 under three- or four-factor models, in rolling windows, and in cross-sectional monotonicity. An equal-weighted spread remains positive but is insignificant, non-monotonic, and unlikely to survive realistic trading and lending costs. Whether this decay reflects market learning, institutional change, or definition differences is the subject of the next parts.

---

# Part A — 數據、定義與衰減證據（草稿）

## A.1 研究動機

Sloan (1996) 記錄了一個現象：盈利中應計成分較大的公司，其盈利持續性低於盈利由現金流支持的公司，而股價似乎未有完全反映此差異——買入低應計公司、沽空高應計公司的對沖組合獲得了正的異常回報。本項目僅以免費公開數據重新檢視此發現，提出兩個問題：第一，應計項目異象在近數十年是否仍然存在？第二，結論對應計定義與組合加權方法的選擇有多敏感？本部分說明數據與定義，並呈現組合層面的衰減證據。其後部分將以 Open Source Asset Pricing 進行定義三角驗證，並以 SEC EDGAR 為 QQQ 成分股自建公司層面應計數據。

## A.2 數據

本部分所有數據均來自 Kenneth R. French Data Library：

- **應計排序投資組合**（`Portfolios_Formed_on_AC`）：按應計項目分組的十分位組合月度市值加權及等權回報，1963 年 7 月至 2026 年 10 月（760 個月）。組合每年 6 月底以 202610 CRSP 數據庫形成，包含公用事業與金融股。
- **Fama-French 三因子**（月度，1926-07 至 2026-10）：市場超額回報、SMB 與 HML。
- **動量因子**（月度，1927-01 至 2026-10）：於第 2 週加入，用作四因子 alpha。

下載日期、網址與 SHA-256 校驗碼記錄於 `data/SOURCES.md`；`src/download_data.py` 可重現下載過程。缺失值碼（-99.99、-999）轉換為 NaN；樣本期內十分位欄位沒有缺失格，動量因子在應計樣本內亦無缺失值。回報由百分比轉換為小數。

## A.3 與 Sloan (1996) 的定義差異

本項目屬於**概念性複製**，並非重現 Sloan 的原始樣本——該樣本由 CRSP 與 Compustat 建立，無法以免費數據重建。以下三點差異至為重要：

1. **應計定義。** Sloan 以平均總資產為營運資金應計的縮放因子。French 組合則按 AC/B 排序：每股（經拆股調整）營運資金由 t-2 至 t-1 年的變化，除以 t-1 年每股（經拆股調整）賬面權益。分子概念相近（營運資金應計），但縮放因子不同（賬面權益而非總資產），因此槓桿程度不同的公司排序會有所不同。
2. **樣本組成。** French 組合包含公用事業與金融公司；Sloan 原始分析對這類公司的處理不同。金融公司的應計項目經濟含義有別，可能削弱或污染信號。
3. **組合形成。** French 組合每年 6 月以截至上一個曆年結束的財政年度會計數據形成，此為避免前視偏差的慣常做法；Sloan 的時間慣例精神相近，但細節並不完全相同。

因此，本項目的結果應與 Sloan 的結果在方向與經濟量級上比較，而非逐一數字對照。兩者出現分歧時，定義與樣本差異是與真實衰減並列的候選解釋——這正是 Part B（定義三角驗證）重要的原因。

## A.4 方法

長短組合為最低應計十分位（Lo 10）減最高應計十分位（Hi 10），分別以市值加權（VW）與等權（EW）回報計算。分時期為 1963-07 至 1996-12（原始時期，402 個月）、1997-01 至 2010-12（168 個月）及 2011-01 至 2026-10（190 個月）。Alpha 為長短組合回報對 Fama-French 三因子、以及三因子加動量作 OLS 迴歸的截距，t 值採用 Newey-West（滯後 6 期）標準誤。滾動 alpha 採用 60 個月窗口。單調性以各分時期內十分位排名（1 為最低應計）與十分位平均回報的 Spearman 秩相關評估；強烈負相關即 Sloan 假說所預測的回報梯度。

## A.5 衰減證據

**分時期平均回報與 alpha（市值加權）。** 市值加權長短組合於 1963–1996 年平均每月賺取 0.413%（t = 3.18；FF3 alpha 每月 0.368%，t = 3.32），1997–2010 年為每月 0.224%（t = 0.86；alpha 0.300%，t = 1.20），2011 年以來僅為每月 0.019%（t = 0.08；alpha 0.002%，t = 0.01）。加入動量因子後，原始時期的 alpha 約減半至每月 0.178%（t = 1.73），因為長短組合當時對動量有顯著載荷（0.195，t = 4.19）；2011 年以來的四因子 alpha 為每月 -0.058%（t = -0.22）。在兩個模型下，最近分時期的市值加權組合均無可偵測的殘餘異象。

**滾動 alpha。** 在 701 個重疊的 60 個月窗口（結束日期 1968-06 至 2026-10）中，FF3 alpha 在 78.9% 的窗口為正，但僅 8.6% 達到 5% 顯著水平。窗口 alpha 峰值為每月 1.223%（結束於 2003-07）；最後一個顯著窗口結束於 2004-02。谷值為每月 -0.921%（結束於 2024-04，t = -2.16），最新窗口 alpha 為每月 0.026%（t = 0.05）。2016 年或以後結束的窗口中，60% 的 alpha 為非正值。重疊窗口並非獨立觀察，這些比例描述的是時間軌跡而非正式檢驗次數；但整體格局——強勢集中於 2000 年代中期以前、其後消失——清晰可見。

**單調性。** 十分位回報梯度在原始時期呈強烈單調性（市值加權 Spearman rho = -0.855，p = 0.002；等權 rho = -0.903，p < 0.001），在 1997–2010 年（市值加權 rho = -0.261，p = 0.467）及 2011 年以來（市值加權 rho = -0.382，p = 0.276；等權 rho = -0.067，p = 0.855）則與平坦梯度無法作統計區分。因此衰減不只是長短價差收窄，橫截面排序本身亦已減弱。

**等權版本。** 等權長短組合衰減較慢：2011 年以來平均每月 0.283%（t = 1.59；四因子 alpha 0.191%，t = 1.00），市值加權則僅為每月 0.019%。由於等權相對市值加權高估小型股權重，這與任何殘餘效應存在於小型股的說法一致。然而，2011 年以來單調性的缺失（等權 rho = -0.067）為此解讀加上保留：等權價差源於最高應計十分位表現欠佳（每月 0.325%），而最低應計十分位平均僅為每月 0.608%，低於多個中間十分位。真正的定價梯度不應呈現這種形態；極端十分位的組成效應則可能。

## A.6 交易成本與容量

上述回報均為毛回報。作算術示範：假設長短組合每邊在每年 6 月重組時更換比例 T 的持倉，則全年交易名義金額為 4T 倍資金，每單位交易的損益平衡成本為（月均回報 × 12）/（4T）。等權組合 2011 年以來在 T = 100% 時約為每宗交易 85 個基點（T = 50% 時 170 個基點，T = 150% 時 57 個基點）；市值加權組合在 T = 100% 時約為 6 個基點，任何現實成本均足以消除其價差。這些數字未計沽空邊的借貨費用——對小型高應計公司而言，借貨費用可能相當高昂甚至令沽空不可行——並假設本身自 2011 年以來不具顯著性的毛平均回報持續存在。實際換手率無法由組合層面數據觀察。恰當的結論應收窄為：即使未計成本，近年的等權效應在統計上脆弱且不具單調性；計入合理的小型股交易與借貨成本後，其經濟顯著性存疑。這與套利限制（limits to arbitrage）解釋異象在難以交易的市場分部中持續存在的說法一致，但現有數據無法分辨此解釋與噪音。

## A.7 限制

- 定義與樣本與 Sloan (1996) 不同（見 A.3）；衰減估計混雜了真實變化與量度差異。Part B 將在共同基礎上比較不同定義以處理此問題。
- 組合層面數據無法識別機制（論文發表後的市場學習、現金流量表地位提升與公允價值等會計制度變化、公司組成改變，或原始發現的數據挖掘偏差）。
- 分時期邊界屬慣常劃分，並非估計所得的結構突變點；滾動證據可緩解但不能消除此疑慮。
- Alpha 取決於因子模型；動量結果顯示模型選擇在原始時期至為重要。
- 毛回報高估可交易回報，對等權、小型股傾斜的版本尤甚。

## A.8 小結

以 French 資料庫數據而言，應計項目異象在原始時期具經濟與統計上的存在性，1990 年代後減弱，2011 年以來在市值加權組合中——無論三因子或四因子模型、滾動窗口，抑或橫截面單調性——均無法偵測。等權價差仍為正值，但不具顯著性、不具單調性，且不大可能在現實交易與借貨成本下存續。此衰減究竟反映市場學習、制度變化還是定義差異，將是其後部分的主題。
