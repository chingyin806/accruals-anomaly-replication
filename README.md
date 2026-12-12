# Sloan (1996) Accruals Anomaly — Conceptual Replication

## 項目定位

呢個項目係 **conceptual replication + definition triangulation + modern extension**，
唔係用 Sloan 原始 CRSP/Compustat 樣本逐一重現。免費數據做唔到原始樣本嘅完全重現，
誠實講清定義差異同樣本差異，本身就係研究判斷力嘅一部分。

## 研究問題

Sloan (1996) 發現：盈利入面 accrual 成分高嘅公司，盈利持續性較低，
市場似乎高估咗呢類盈利，低 accrual 股票其後回報高過高 accrual 股票。
呢個 accruals anomaly 喺今日仲存唔存在？定義選擇同加權方法點影響結論？

## 數據來源

- Kenneth French Data Library：accrual-sorted portfolios（1963-07 至 2026-10 月度）
  同 Fama-French 3 factors。詳見 `data/SOURCES.md`。
- 之後週次會加 Open Source Asset Pricing signal 同 SEC EDGAR firm-level 自建數據。

注意：French 嘅 AC/B 定義（operating working capital per share 變化 / book equity
per share）同 Sloan 原始定義（working capital accruals / 平均總資產）唔同。

## 點樣運行

```bash
pip install -r requirements.txt
python3 src/download_data.py   # 重新下載原始數據（可選，data/ 已有）
python3 src/analysis.py        # 產生 results/ 入面嘅表格同圖
```

## 週計劃

- 第 1 週（完成）：下載數據、程式架構、組合層面第一批結果（long-short、分時期、FF3 alpha）。
- 第 2 週：decile 單調性、rolling alpha、交易成本同容量討論、寫 Part A。
- 第 3 週：Open Source Asset Pricing Accruals signal 對照（定義三角驗證）。
- 第 4–5 週：SEC EDGAR 自建 QQQ 成分股 accruals（balance-sheet 版同 cash-flow 版），明言 survivorship bias。
- 第 6 週：8–12 頁報告同 repo 整理；第 7–8 週緩衝。

## 限制

- 唔係 Sloan 原始樣本；French 組合包含 utilities 同 financials，Sloan 原始樣本處理唔同。
- Accrual 定義唔同（見上），結果唔可以直接同原文數字逐一對照。
- Long-short 回報未扣交易成本、借貨成本同市場衝擊；細盤股效應可能無法實際交易。
- 過去表現唔保證未來；anomaly 衰減可能反映市場學習、數據挖掘偏差或制度變化。

## 結果檔案

- `results/long_short_summary.csv`：long-short 分時期統計
- `results/decile_summary_full.csv`：各 decile 全樣本統計
- `results/ff3_alpha_long_short.csv`：FF3 alpha（Newey-West t-stat）
- `results/cumulative_long_short.png`：累計增長同 rolling 5 年平均
- `notes/week1.md`：第 1 週筆記同初步發現
