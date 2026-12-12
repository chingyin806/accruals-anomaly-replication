# 數據來源

下載日期：2026-12-12（HKT）
來源：Kenneth R. French Data Library（Dartmouth Tuck）

| 檔案 | 來源 URL | SHA-256 |
|---|---|---|
| Portfolios_Formed_on_AC_CSV.zip | https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/Portfolios_Formed_on_AC_CSV.zip | 63a539725fd3d96265edb96dc66785adc251fe165435957b1a602c833d40006d |
| Portfolios_Formed_on_AC.csv（解壓） | 同上 | f117436dbd595289de9901eb32662913e98b25a9a6a2fd4fb256f97de814e7eb |
| F-F_Research_Data_Factors_CSV.zip | https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip | f1a8f8fbe751f733e5d4382744cbf0732160a288f10af8aba400867d8fa029ba |
| F-F_Research_Data_Factors.csv（解壓） | 同上 | 75e1a6eecb3fa6d5d933606b25f7b82b856c25f41da46600bcea1f3e339d80bf |

## 內容核實

- Accrual portfolios：檔案頭註明用 202610 CRSP database 形成；每年 6 月底形成組合；AC/B = operating working capital per split-adjusted share 由 t-2 至 t-1 嘅變化，除以 t-1 book equity per split-adjusted share；包含 utilities 同 financials；缺失值以 -99.99 或 -999 表示。
- 月度 value-weighted 同 equal-weighted 回報：1963-07 至 2026-10，共 760 個月；decile 欄位冇缺失值。
- Fama-French 3 factors 月度：1926-07 至 2026-10，共 1,204 個月。
- 回報單位係百分比，程式入面除以 100 轉小數。

## 重要定義差異

French 嘅 AC/B 定義同 Sloan (1996) 原始定義（working capital accruals 除以平均總資產）唔同。本項目係 conceptual replication，唔係用原始 CRSP/Compustat 樣本逐一重現。
