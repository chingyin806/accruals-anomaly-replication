# Week 2 Notes (2026-12-13)

## Work Completed

- Downloaded the Fama-French momentum factor (monthly, 1927-01 to 2026-10, 1,198 months) from the French Data Library; source, date and SHA-256 recorded in `data/SOURCES.md`; `src/download_data.py` extended reproducibly.
- Added `src/analysis_week2.py`: rolling 60-month FF3 alpha, four-factor (FF3 + Momentum) alphas, subperiod decile monotonicity (Spearman), equal- vs value-weighted comparison, and an illustrative break-even transaction-cost calculation.
- Data verification: accrual portfolios 1963-07 to 2026-10 (760 months), no missing cells in value- or equal-weighted deciles, no missing momentum values in the accrual sample, no missing-code contamination. Week 1 script re-run end-to-end; Week 1 numbers unchanged.

## Rolling 5-Year FF3 Alpha (VW decile long-short)

701 overlapping 60-month windows, ending 1968-06 to 2026-10 (`results/rolling_ff3_alpha_60m.csv/.png`).

- Alpha was positive in 78.9% of windows, but statistically significant (Newey-West t > 1.96) in only 8.6%.
- Peak alpha: 1.223%/month for the window ending 2003-07 (t = 2.86). The last window with t > 1.96 ended in 2004-02.
- Trough alpha: -0.921%/month for the window ending 2024-04 (t = -2.16).
- Latest window (2021-11 to 2026-10): alpha 0.026%/month, t = 0.05 — indistinguishable from zero.
- 60% of windows ending in 2016 or later have alpha at or below zero.
- Caveat: overlapping windows are not independent observations; the chart shows the timing of decay, not 701 separate tests.

## Four-Factor Alpha (FF3 + Momentum) vs FF3

VW decile long-short, alpha %/month (Newey-West t):

| Period | FF3 alpha | FF3 t | FF3+Mom alpha | FF3+Mom t | Mom loading |
|---|---:|---:|---:|---:|---:|
| Full 1963–2026 | 0.304 | 2.83 | 0.232 | 2.19 | 0.088 |
| 1963–1996 | 0.368 | 3.32 | 0.178 | 1.73 | 0.195 |
| 1997–2010 | 0.300 | 1.20 | 0.299 | 1.24 | 0.002 |
| 2011–2026 | 0.002 | 0.01 | -0.058 | -0.22 | 0.151 |

- In the original era, adding momentum roughly halves the alpha (0.368% to 0.178%/month) and it loses conventional significance; the long-short portfolio had a significant positive momentum loading (0.195, t = 4.19). Part of what looked like an accrual effect in that era overlaps with momentum.
- Since 2011 the four-factor alpha is slightly negative (-0.058%/month, t = -0.22): no residual anomaly in value-weighted portfolios under either model.
- EW long-short four-factor alpha remains positive in every subperiod (full 0.305%, t = 3.93; 2011–2026: 0.191%, t = 1.00), but is not significant since 2011.

## Decile Monotonicity (Spearman: decile rank vs mean return)

| Weighting | Full | 1963–1996 | 1997–2010 | 2011–2026 |
|---|---:|---:|---:|---:|
| VW rho (p) | -0.794 (0.006) | -0.855 (0.002) | -0.261 (0.467) | -0.382 (0.276) |
| EW rho (p) | -0.552 (0.098) | -0.903 (<0.001) | -0.624 (0.054) | -0.067 (0.855) |

- The return gradient across deciles was strongly monotonic in the original era and is no longer statistically distinguishable from flat in recent decades under either weighting.
- Notable nuance: since 2011 the EW long-short mean (0.283%/month) is driven by the highest-accrual decile's poor performance (0.325%/month) rather than a smooth gradient — the lowest-accrual decile itself averaged only 0.608%/month, below several middle deciles. This weakens a clean "small-cap anomaly persists" reading.

## Equal- vs Value-Weighted and Illustrative Costs

EW long-short mean monthly return / Sharpe: full 0.358% / 0.65; 1963–1996 0.411% / 0.91; 1997–2010 0.315% / 0.56; 2011–2026 0.283% / 0.40 (t = 1.59). VW equivalents: 0.273% / 0.32; 0.413% / 0.55; 0.224% / 0.23; 0.019% / 0.02.

Illustrative break-even cost (assumes portfolios reform each June; each leg replaces a fraction T of holdings once a year; traded notional = 4T × capital; gross of securities-lending fees):

- EW since 2011: break-even cost ≈ 85 bps per trade at T = 100% (170 bps at T = 50%, 57 bps at T = 150%).
- VW since 2011: ≈ 6 bps per trade at T = 100% — any realistic cost eliminates it.
- This is an arithmetic illustration, not a tradability claim: actual turnover is unknown from portfolio-level data, small-cap spreads and market impact can exceed these levels, shorting high-accrual small caps may be expensive or impossible, and the gross mean itself is not statistically significant since 2011.

## Next Steps (Week 3)

1. Open Source Asset Pricing Accruals signal: download, compare definition and long-short performance (definition triangulation).
2. Reconcile why EW persistence lacks monotonicity: examine extreme-decile composition effects.
3. Continue Part A into full report structure.

---

# 第 2 週筆記（2026-12-13）

## 已完成工作

- 由 French Data Library 下載 Fama-French 動量因子（月度，1927-01 至 2026-10，共 1,198 個月）；來源、日期與 SHA-256 已記錄於 `data/SOURCES.md`；`src/download_data.py` 已可重現地擴充。
- 新增 `src/analysis_week2.py`：滾動 60 個月 FF3 alpha、四因子（FF3 + 動量）alpha、分時期十分位單調性（Spearman）、等權與市值加權對照，以及示範性交易成本損益平衡測算。
- 數據核實：應計組合涵蓋 1963-07 至 2026-10（760 個月），市值加權與等權十分位均無缺失格，應計樣本內動量因子無缺失值，亦無缺失碼污染。第 1 週程式已端到端重跑，數字不變。

## 滾動 5 年 FF3 Alpha（市值加權十分位長短組合）

共 701 個重疊的 60 個月窗口，窗口結束日期由 1968-06 至 2026-10（`results/rolling_ff3_alpha_60m.csv/.png`）。

- Alpha 在 78.9% 的窗口為正，但達到統計顯著（Newey-West t > 1.96）的僅佔 8.6%。
- Alpha 峰值為每月 1.223%（窗口結束於 2003-07，t = 2.86）；最後一個 t > 1.96 的窗口結束於 2004-02。
- Alpha 谷值為每月 -0.921%（窗口結束於 2024-04，t = -2.16）。
- 最新窗口（2021-11 至 2026-10）alpha 為每月 0.026%，t = 0.05，與零無異。
- 2016 年或以後結束的窗口中，60% 的 alpha 為零或負值。
- 注意：重疊窗口並非獨立觀察；圖表顯示衰減的時間軌跡，而非 701 次獨立檢驗。

## 四因子 Alpha（FF3 + 動量）與 FF3 對照

市值加權十分位長短組合，alpha 為每月百分比（Newey-West t 值）：

| 時期 | FF3 alpha | FF3 t 值 | FF3+動量 alpha | FF3+動量 t 值 | 動量載荷 |
|---|---:|---:|---:|---:|---:|
| 全樣本 1963–2026 | 0.304 | 2.83 | 0.232 | 2.19 | 0.088 |
| 1963–1996 | 0.368 | 3.32 | 0.178 | 1.73 | 0.195 |
| 1997–2010 | 0.300 | 1.20 | 0.299 | 1.24 | 0.002 |
| 2011–2026 | 0.002 | 0.01 | -0.058 | -0.22 | 0.151 |

- 在原始時期，加入動量因子後 alpha 約減半（每月 0.368% 降至 0.178%），並失去慣常顯著性；長短組合當時對動量有顯著正載荷（0.195，t = 4.19）。該時期看似應計效應的部分，與動量有所重疊。
- 2011 年以來四因子 alpha 略為負值（每月 -0.058%，t = -0.22）：在兩個模型下，市值加權組合均無殘餘異象。
- 等權長短組合的四因子 alpha 在每個分時期仍為正（全樣本 0.305%，t = 3.93；2011–2026 年 0.191%，t = 1.00），但 2011 年以來並不顯著。

## 十分位單調性（Spearman：十分位排名與平均回報）

| 加權方式 | 全樣本 | 1963–1996 | 1997–2010 | 2011–2026 |
|---|---:|---:|---:|---:|
| 市值加權 rho（p 值） | -0.794（0.006） | -0.855（0.002） | -0.261（0.467） | -0.382（0.276） |
| 等權 rho（p 值） | -0.552（0.098） | -0.903（<0.001） | -0.624（0.054） | -0.067（0.855） |

- 各十分位之間的回報梯度在原始時期呈強烈單調性；近數十年在兩種加權方式下，均已無法與平坦梯度作統計區分。
- 值得注意：2011 年以來等權長短組合的平均回報（每月 0.283%）主要源於最高應計十分位表現欠佳（每月 0.325%），而非平滑的梯度——最低應計十分位本身平均僅為每月 0.608%，低於多個中間十分位。這削弱了「小型股異象仍然存在」的簡潔解讀。

## 等權與市值加權對照及示範性成本測算

等權長短組合月均回報／Sharpe 比率：全樣本 0.358%／0.65；1963–1996 年 0.411%／0.91；1997–2010 年 0.315%／0.56；2011–2026 年 0.283%／0.40（t = 1.59）。市值加權對應數字：0.273%／0.32；0.413%／0.55；0.224%／0.23；0.019%／0.02。

示範性損益平衡成本（假設組合每年 6 月重組；每邊每年更換比例 T 的持倉；交易名義金額 = 4T × 資金；未計借貨費用）：

- 等權組合 2011 年以來：T = 100% 時損益平衡成本約為每宗交易 85 個基點（T = 50% 時 170 個基點，T = 150% 時 57 個基點）。
- 市值加權組合 2011 年以來：T = 100% 時約為每宗交易 6 個基點——任何現實成本均足以將其消除。
- 此為算術示範，並非可交易性的主張：組合層面數據無法得知實際換手率，小型股買賣差價與市場衝擊可能超過上述水平，沽空高應計小型股可能昂貴甚至不可行，而毛平均回報本身自 2011 年以來亦不具統計顯著性。

## 第 3 週下一步

1. Open Source Asset Pricing Accruals 信號：下載並比較其定義與長短組合表現（定義三角驗證）。
2. 解釋等權效應缺乏單調性的原因：檢視極端十分位的組成效應。
3. 將 Part A 擴展為完整報告結構。
