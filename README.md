# Sloan (1996) Accruals Anomaly — Conceptual Replication

> **Language note:** This repository is presented in English and Traditional Chinese （繁體中文）.
> **語言說明：** 本儲存庫以英文及繁體中文撰寫。

## Summary

This project revisits the accruals anomaly documented by Sloan (1996) using only free, public data. Sloan showed that firms whose earnings contain a high accrual component have less persistent earnings, and that the market appears to overprice such earnings, so low-accrual stocks subsequently outperform high-accrual stocks. Using accrual-sorted portfolios from the Kenneth French Data Library (monthly, July 1963 to October 2026), this project asks whether the anomaly still exists today, and how the choice of accrual definition and portfolio weighting affects the conclusion. Preliminary results suggest the value-weighted long-short return was strongest in the original sample era and has essentially disappeared since 2011, while an equal-weighted version persists, pointing to a small-cap concentration.

## Positioning

This is a **conceptual replication + definition triangulation + modern extension**. It is **not** a reproduction of Sloan's original CRSP/Compustat sample, which cannot be reconstructed from free data. Stating the differences in definition and sample honestly is itself part of the research judgement this project aims to demonstrate.

## Research Question

Does the accruals anomaly still exist today? How do definition choices and weighting schemes affect the conclusion?

## Data Sources

- Kenneth French Data Library: accrual-sorted portfolios (monthly, 1963-07 to 2026-10), Fama-French 3 factors and the momentum factor. See `data/SOURCES.md` for URLs, download dates and checksums.
- Later weeks will add the Open Source Asset Pricing Accruals signal and firm-level accruals built from SEC EDGAR.

Note: the French AC/B definition (change in operating working capital per share divided by book equity per share) differs from Sloan's original definition (working capital accruals scaled by average total assets).

## How to Run

```bash
pip install -r requirements.txt
python3 src/download_data.py   # re-download raw data (optional; data/ already included)
python3 src/analysis.py        # Week 1 tables and figures in results/
python3 src/analysis_week2.py  # Week 2: rolling alpha, four-factor, monotonicity, costs
```

## Preliminary Findings

Value-weighted decile long-short portfolio (low accrual minus high accrual):

| Period | Mean monthly return | Annualised return | t-stat | Sharpe | FF3 alpha / month | Alpha t (NW) |
|---|---:|---:|---:|---:|---:|---:|
| Full sample 1963–2026 | 0.273% | 2.78% | 2.53 | 0.32 | 0.304% | 2.83 |
| 1963–1996 (original era) | 0.413% | 4.65% | 3.18 | 0.55 | 0.368% | 3.32 |
| 1997–2010 | 0.224% | 2.03% | 0.86 | 0.23 | 0.300% | 1.20 |
| 2011–2026 | 0.019% | -0.42% | 0.08 | 0.02 | 0.002% | 0.01 |

The anomaly was strongest in the original era and has decayed markedly; the value-weighted version has essentially disappeared since 2011 (alpha approximately zero). The equal-weighted version decays much more slowly (mean monthly return of 0.283% since 2011, t = 1.59; full-sample Sharpe 0.65), suggesting the effect now resides mainly in small-cap stocks, where transaction costs and capacity are central concerns. See `notes/week1.md` for details.

Week 2 additions: the rolling 60-month FF3 alpha was last statistically significant in a window ending 2004-02 and is 0.026%/month (t = 0.05) in the latest window; adding momentum roughly halves the original-era alpha (0.368% to 0.178%/month) and leaves a slightly negative four-factor alpha since 2011 (-0.058%/month); decile monotonicity, strong in the original era (Spearman rho = -0.855), is indistinguishable from flat since 2011 under either weighting, and the surviving equal-weighted spread is driven by the highest-accrual decile rather than a smooth gradient. See `notes/week2.md` and the draft `report/part_a.md`.

## Limitations

- This is not Sloan's original sample; the French portfolios include utilities and financials, which Sloan's original sample treated differently.
- The accrual definition differs (see above), so results cannot be compared figure-by-figure with the original paper.
- Long-short returns are gross of transaction costs, securities-lending costs and market impact; the small-cap effect may not be tradable in practice.
- Past performance does not guarantee future returns; the decay of the anomaly may reflect market learning, data-mining bias, or institutional change.

## Roadmap

- Week 1 (complete): data download, code scaffold, first portfolio-level results (long-short, subperiods, FF3 alpha).
- Week 2 (complete): decile monotonicity, rolling alpha, four-factor alpha, transaction-cost and capacity discussion, draft Part A.
- Week 3: Open Source Asset Pricing Accruals signal comparison (definition triangulation).
- Weeks 4–5: firm-level accruals for QQQ constituents built from SEC EDGAR (balance-sheet and cash-flow versions), with survivorship bias stated explicitly.
- Week 6: 8–12 page report and repository tidy-up; Weeks 7–8 as buffer.

## Output Files

- `results/long_short_summary.csv`: long-short statistics by subperiod
- `results/decile_summary_full.csv`: full-sample statistics by decile
- `results/ff3_alpha_long_short.csv`: FF3 alpha (Newey-West t-statistics)
- `results/cumulative_long_short.png`: cumulative growth and rolling 5-year mean
- `results/rolling_ff3_alpha_60m.csv/.png`: rolling 60-month FF3 alpha
- `results/ff4_alpha_long_short.csv`: FF3 vs FF3+Momentum alphas (VW and EW)
- `results/decile_monotonicity_by_period.csv`, `results/decile_means_by_period.csv/.png`: subperiod monotonicity
- `results/ew_vs_vw_long_short_by_period.csv`, `results/breakeven_cost_illustrative.csv`: weighting comparison and illustrative costs
- `notes/week1.md`, `notes/week2.md`: weekly notes
- `report/part_a.md`: draft Part A (data, definitions, decay evidence)

---

# Sloan (1996) 應計項目異象 — 概念性複製研究

## 摘要

本項目僅使用免費公開數據，重新檢視 Sloan (1996) 所記錄的應計項目異象（accruals anomaly）。Sloan 發現，盈利中應計成分較高的公司，其盈利持續性較低，而市場似乎高估了這類盈利，因此低應計股票其後的回報高於高應計股票。本項目使用 Kenneth French Data Library 的應計排序投資組合（月度數據，1963 年 7 月至 2026 年 10 月），探討此異象在今天是否仍然存在，以及應計定義與組合加權方法的選擇如何影響結論。初步結果顯示，市值加權的長短組合回報在原始樣本時期最強，自 2011 年以來基本消失；而等權版本則仍然存在，顯示效應主要集中於小型股。

## 項目定位

本項目屬於**概念性複製（conceptual replication）+ 定義三角驗證（definition triangulation）+ 現代延伸（modern extension）**，**並非**重現 Sloan 原始的 CRSP/Compustat 樣本——該樣本無法以免費數據重建。誠實交代定義與樣本的差異，本身正是本項目希望展現的研究判斷力的一部分。

## 研究問題

應計項目異象在今天是否仍然存在？定義選擇與加權方法如何影響結論？

## 數據來源

- Kenneth French Data Library：應計排序投資組合（月度，1963-07 至 2026-10）、Fama-French 三因子及動量因子。網址、下載日期與校驗碼見 `data/SOURCES.md`。
- 其後數週將加入 Open Source Asset Pricing 的 Accruals 信號，以及以 SEC EDGAR 自建的公司層面應計數據。

注意：French 的 AC/B 定義（每股營運資金變動除以每股賬面權益）與 Sloan 的原始定義（營運資金應計除以平均總資產）並不相同。

## 運行方法

```bash
pip install -r requirements.txt
python3 src/download_data.py   # 重新下載原始數據（可選，data/ 已附）
python3 src/analysis.py        # 第 1 週表格與圖表（results/）
python3 src/analysis_week2.py  # 第 2 週：滾動 alpha、四因子、單調性、成本
```

## 初步發現

市值加權十分位長短組合（低應計減高應計）：

| 時期 | 月均回報 | 年化回報 | t 值 | Sharpe 比率 | FF3 alpha／月 | alpha t 值 (NW) |
|---|---:|---:|---:|---:|---:|---:|
| 全樣本 1963–2026 | 0.273% | 2.78% | 2.53 | 0.32 | 0.304% | 2.83 |
| 1963–1996（原始時期） | 0.413% | 4.65% | 3.18 | 0.55 | 0.368% | 3.32 |
| 1997–2010 | 0.224% | 2.03% | 0.86 | 0.23 | 0.300% | 1.20 |
| 2011–2026 | 0.019% | -0.42% | 0.08 | 0.02 | 0.002% | 0.01 |

此異象在原始時期最強，其後明顯衰減；市值加權版本自 2011 年以來基本消失（alpha 約為零）。等權版本衰減緩慢得多（2011 年後月均回報 0.283%，t = 1.59；全樣本 Sharpe 比率 0.65），顯示效應現主要存在於小型股，而交易成本與容量將是核心討論議題。詳見 `notes/week1.md`。

第 2 週新增結果：滾動 60 個月 FF3 alpha 最後一次達到統計顯著的窗口結束於 2004-02，最新窗口 alpha 為每月 0.026%（t = 0.05）；加入動量因子後原始時期 alpha 約減半（每月 0.368% 降至 0.178%），2011 年以來四因子 alpha 略為負值（每月 -0.058%）；十分位單調性在原始時期強烈（Spearman rho = -0.855），2011 年以來在兩種加權方式下均與平坦梯度無法區分，而殘存的等權價差源於最高應計十分位，並非平滑梯度。詳見 `notes/week2.md` 與草稿 `report/part_a.md`。

## 限制

- 本項目並非 Sloan 的原始樣本；French 投資組合包含公用事業與金融股，而 Sloan 原始樣本的處理方式不同。
- 應計定義不同（見上），結果不能與原文數字逐一對照。
- 長短組合回報未扣除交易成本、借貨成本與市場衝擊；小型股效應在實務上可能無法交易。
- 過去表現不保證未來回報；異象衰減可能反映市場學習、數據挖掘偏差或制度變化。

## 項目路線圖

- 第 1 週（已完成）：下載數據、建立程式架構、組合層面第一批結果（長短組合、分時期、FF3 alpha）。
- 第 2 週（已完成）：十分位單調性、滾動 alpha、四因子 alpha、交易成本與容量討論、撰寫 Part A 草稿。
- 第 3 週：Open Source Asset Pricing Accruals 信號對照（定義三角驗證）。
- 第 4–5 週：以 SEC EDGAR 自建 QQQ 成分股應計數據（資產負債表版與現金流版），並明確交代倖存者偏差。
- 第 6 週：8–12 頁報告與儲存庫整理；第 7–8 週為緩衝。

## 結果檔案

- `results/long_short_summary.csv`：長短組合分時期統計
- `results/decile_summary_full.csv`：各十分位全樣本統計
- `results/ff3_alpha_long_short.csv`：FF3 alpha（Newey-West t 值）
- `results/cumulative_long_short.png`：累計增長與滾動 5 年平均
- `results/rolling_ff3_alpha_60m.csv/.png`：滾動 60 個月 FF3 alpha
- `results/ff4_alpha_long_short.csv`：FF3 與 FF3+動量 alpha 對照（市值加權及等權）
- `results/decile_monotonicity_by_period.csv`、`results/decile_means_by_period.csv/.png`：分時期單調性
- `results/ew_vs_vw_long_short_by_period.csv`、`results/breakeven_cost_illustrative.csv`：加權對照與示範性成本
- `notes/week1.md`、`notes/week2.md`：每週筆記
- `report/part_a.md`：Part A 草稿（數據、定義、衰減證據）
