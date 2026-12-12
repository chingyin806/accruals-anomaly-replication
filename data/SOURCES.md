# Data Sources / 數據來源

Source: Kenneth R. French Data Library (Dartmouth Tuck).
來源：Kenneth R. French Data Library（Dartmouth Tuck）。

| File / 檔案 | Download date / 下載日期 | Source URL / 來源網址 | SHA-256 |
|---|---|---|---|
| Portfolios_Formed_on_AC_CSV.zip | 2026-12-12 (HKT) | https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/Portfolios_Formed_on_AC_CSV.zip | 63a539725fd3d96265edb96dc66785adc251fe165435957b1a602c833d40006d |
| Portfolios_Formed_on_AC.csv (extracted / 解壓) | 2026-12-12 (HKT) | as above / 同上 | f117436dbd595289de9901eb32662913e98b25a9a6a2fd4fb256f97de814e7eb |
| F-F_Research_Data_Factors_CSV.zip | 2026-12-12 (HKT) | https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip | f1a8f8fbe751f733e5d4382744cbf0732160a288f10af8aba400867d8fa029ba |
| F-F_Research_Data_Factors.csv (extracted / 解壓) | 2026-12-12 (HKT) | as above / 同上 | 75e1a6eecb3fa6d5d933606b25f7b82b856c25f41da46600bcea1f3e339d80bf |
| F-F_Momentum_Factor_CSV.zip | 2026-12-13 (HKT) | https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Momentum_Factor_CSV.zip | ea83a1f0152077a624330ebe273e38b7e2c817c51950acf5365fd299b25ac60b |
| F-F_Momentum_Factor.csv (extracted / 解壓) | 2026-12-13 (HKT) | as above / 同上 | 4e14235536d818f850a39c18a1b6c81b96367692c90b6eb85f94b61d14dff89a |

## Content verification / 內容核實

- Accrual portfolios: formed using the 202610 CRSP database; portfolios formed at the end of June each year; AC/B is the change in operating working capital per split-adjusted share from t-2 to t-1, divided by book equity per split-adjusted share at t-1; utilities and financials are included; missing values are coded -99.99 or -999.
  應計投資組合：以 202610 CRSP 數據庫形成；每年 6 月底形成組合；AC/B 為每股（經拆股調整）營運資金由 t-2 至 t-1 的變化，除以 t-1 每股（經拆股調整）賬面權益；包含公用事業與金融股；缺失值以 -99.99 或 -999 表示。
- Monthly value-weighted and equal-weighted accrual portfolio returns: 1963-07 to 2026-10, 760 months; no missing values in the decile columns.
  月度市值加權及等權應計組合回報：1963-07 至 2026-10，共 760 個月；十分位欄位沒有缺失值。
- Fama-French 3 factors (monthly): 1926-07 to 2026-10, 1,204 months.
  Fama-French 三因子（月度）：1926-07 至 2026-10，共 1,204 個月。
- Momentum factor (Mom, monthly): 1927-01 to 2026-10. Constructed from six value-weighted portfolios formed on size and prior return (months -12 to -2), per the file header.
  動量因子（Mom，月度）：1927-01 至 2026-10。按檔案說明，由六個按規模及前期回報（-12 至 -2 個月）形成的市值加權組合構成。
- Returns are in percent; code divides by 100 to convert to decimals.
  回報單位為百分比；程式除以 100 轉換為小數。

## Key definition difference / 重要定義差異

The French AC/B definition differs from Sloan's (1996) original definition (working-capital accruals scaled by average total assets). This project is a conceptual replication, not a figure-by-figure reproduction of the original CRSP/Compustat sample.
French 的 AC/B 定義與 Sloan (1996) 原始定義（營運資金應計除以平均總資產）不同。本項目屬於概念性複製，並非逐一重現原始 CRSP/Compustat 樣本。
