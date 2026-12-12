# Week 1 Notes (2026-12-12)

## Work Completed

- Downloaded accrual-sorted portfolios and FF3 factors from the French Data Library, recording sources, dates and SHA-256 checksums (`data/SOURCES.md`).
- Built `src/download_data.py` (reproducible download) and `src/analysis.py` (parsing the French format, handling -99.99/-999 missing-value codes, long-short statistics, subperiod analysis, FF3 alpha with Newey-West t-statistics, cumulative growth chart).
- Data verification: monthly portfolios from 1963-07 to 2026-10, 760 months in total; no missing values in the value-weighted decile columns and no missing-code contamination.

## Preliminary Findings (value-weighted decile long-short: low accrual minus high accrual)

| Period | Mean monthly return | Annualised return | t-stat | Sharpe | FF3 alpha / month | Alpha t (NW) |
|---|---:|---:|---:|---:|---:|---:|
| Full sample 1963–2026 | 0.273% | 2.78% | 2.53 | 0.32 | 0.304% | 2.83 |
| 1963–1996 (original era) | 0.413% | 4.65% | 3.18 | 0.55 | 0.368% | 3.32 |
| 1997–2010 | 0.224% | 2.03% | 0.86 | 0.23 | 0.300% | 1.20 |
| 2011–2026 | 0.019% | -0.42% | 0.08 | 0.02 | 0.002% | 0.01 |

- The anomaly was strongest in the original era and has decayed markedly since; the value-weighted version has essentially disappeared since 2011 (alpha approximately zero).
- The equal-weighted version decays much more slowly: mean monthly return of 0.283% since 2011 (t = 1.59) and a full-sample Sharpe ratio of 0.65. This difference suggests the effect now resides mainly in small-cap stocks, making transaction costs and capacity key discussion points.
- The quintile value-weighted version averaged 0.135% per month since 2011 (t = 0.78), better than the decile version, indicating that the most extreme high-accrual decile has performed less poorly in recent years.
- Mean monthly returns by decile decline broadly from 1.104% for low accrual to 0.831% for high accrual, but the pattern is not fully monotonic in between (Decile 2 is highest at 1.144%; Decile 7 is 1.083%).
- The long-short portfolio loads negatively on SMB (full sample -0.133, t = -2.76), i.e. the low-accrual portfolio tilts relatively large-cap; the HML loading was positive in the original era (0.220, t = 3.65) and turned negative afterwards, which merits follow-up in Week 2.

## Open Questions

- Is the decay due to market learning (arbitrage after publication), changes in accounting institutions (wider use of cash-flow statements, fair value), or definition issues? The Week 3 OSAP comparison can help distinguish these.
- How much of the equal-weighted effect survives transaction costs?
- Is the recent improvement of the high-accrual decile related to the working-capital structure of technology firms?

## Next Steps (Week 2)

1. Rolling 5-year alpha chart and subperiod decile monotonicity tests.
2. Add the momentum factor for a four-factor alpha.
3. Draft Part A: data, definition differences, decay evidence, cost discussion.
4. Prepare the Week 3 OSAP Accruals signal download.

---

# 第 1 週筆記（2026-12-12）

## 已完成工作

- 由 French Data Library 下載應計排序投資組合及 FF3 因子，並記錄來源、日期與 SHA-256 校驗碼（`data/SOURCES.md`）。
- 完成 `src/download_data.py`（可重現下載）及 `src/analysis.py`（解析 French 數據格式、處理 -99.99/-999 缺失碼、長短組合統計、分時期分析、附 Newey-West t 值的 FF3 alpha、累計增長圖）。
- 數據核實：月度投資組合涵蓋 1963-07 至 2026-10，共 760 個月；市值加權十分位欄位沒有缺失值，亦沒有缺失碼污染。

## 初步發現（市值加權十分位長短組合：低應計減高應計）

| 時期 | 月均回報 | 年化回報 | t 值 | Sharpe 比率 | FF3 alpha／月 | alpha t 值 (NW) |
|---|---:|---:|---:|---:|---:|---:|
| 全樣本 1963–2026 | 0.273% | 2.78% | 2.53 | 0.32 | 0.304% | 2.83 |
| 1963–1996（原始時期） | 0.413% | 4.65% | 3.18 | 0.55 | 0.368% | 3.32 |
| 1997–2010 | 0.224% | 2.03% | 0.86 | 0.23 | 0.300% | 1.20 |
| 2011–2026 | 0.019% | -0.42% | 0.08 | 0.02 | 0.002% | 0.01 |

- 此異象在原始時期最強，其後明顯衰減；市值加權版本自 2011 年以來基本消失（alpha 約為零）。
- 等權版本衰減緩慢得多：2011 年後月均回報仍有 0.283%（t = 1.59），全樣本 Sharpe 比率為 0.65。此差異顯示效應現主要存在於小型股，交易成本與容量將是關鍵討論議題。
- 五分位市值加權版本自 2011 年以來月均回報為 0.135%（t = 0.78），優於十分位版本，顯示最極端的高應計十分位近年表現已不若以往遜色。
- 各十分位月均回報大致由低應計的 1.104% 降至高應計的 0.831%，但中間並非完全單調（第 2 十分位最高，為 1.144%；第 7 十分位為 1.083%）。
- 長短組合對 SMB 的載荷為負（全樣本 -0.133，t = -2.76），即低應計組合相對偏向大型股；HML 載荷在原始時期為正（0.220，t = 3.65），其後轉為負，值得在第 2 週跟進。

## 未解問題

- 衰減源於市場學習（論文發表後的套利行為）、會計制度變化（現金流量表普及、公允價值），還是定義問題？第 3 週的 OSAP 對照有助分辨。
- 等權效應在扣除交易成本後還剩多少？
- 高應計十分位近年表現改善，是否與科技公司的營運資金結構有關？

## 第 2 週下一步

1. 滾動 5 年 alpha 圖及分時期十分位單調性檢驗。
2. 加入 momentum 因子，計算四因子 alpha。
3. 撰寫 Part A 草稿：數據、定義差異、衰減證據、成本討論。
4. 準備第 3 週 OSAP Accruals 信號下載。
