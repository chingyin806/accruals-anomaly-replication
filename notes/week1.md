# 第 1 週筆記（2026-12-12）

## 做咗啲乜

- 由 French Data Library 下載 accrual-sorted portfolios 同 FF3 factors，
  記錄來源、日期同 SHA-256（`data/SOURCES.md`）。
- 寫好 `src/download_data.py`（可重現下載）同 `src/analysis.py`
  （解析 French 格式、處理 -99.99/-999 缺失碼、long-short 統計、
  分時期、FF3 alpha 連 Newey-West t-stat、累計增長圖）。
- 數據核實：月度組合 1963-07 至 2026-10，共 760 個月；
  value-weighted decile 欄位冇缺失值，冇缺失碼污染。

## 初步發現（value-weighted decile long-short：低 accrual 減高 accrual）

| 時期 | 月均回報 | 年化回報 | t-stat | Sharpe | FF3 alpha/月 | alpha t (NW) |
|---|---:|---:|---:|---:|---:|---:|
| 全樣本 1963–2026 | 0.273% | 2.78% | 2.53 | 0.32 | 0.304% | 2.83 |
| 1963–1996 原始期 | 0.413% | 4.65% | 3.18 | 0.55 | 0.368% | 3.32 |
| 1997–2010 | 0.224% | 2.03% | 0.86 | 0.23 | 0.300% | 1.20 |
| 2011–2026 | 0.019% | -0.42% | 0.08 | 0.02 | 0.002% | 0.01 |

- Anomaly 喺原始期最強，之後明顯衰減；2011 年後 value-weighted 版本
  基本消失（alpha 約零）。
- Equal-weighted 版本衰減慢好多：2011 年後月均仍有 0.283%（t=1.59），
  全樣本 Sharpe 0.65。呢個差異提示效應主要留喺細盤股，
  交易成本同容量會係關鍵討論點。
- Quintile VW 版本 2011 年後月均 0.135%（t=0.78），比 decile 版好，
  顯示最極端 decile 嘅高 accrual 股票近年表現唔再咁差。
- Decile 月均回報大致由低 accrual 嘅 1.104% 降至高 accrual 嘅 0.831%，
  但中間唔完全單調（Dec 2 最高 1.144%，Dec 7 有 1.083%）。
- Long-short 對 SMB 載荷為負（全樣本 -0.133，t=-2.76），
  即低 accrual 組合相對偏大盤；原始期 HML 載荷為正（0.220，t=3.65），
  之後轉負，值得第 2 週跟進。

## 未解問題

- 衰減係市場學習（論文發表後套利）、會計制度變化（現金流表普及、
  fair value），定係定義問題？第 3 週 OSAP 對照可以幫手分辨。
- Equal-weighted 效應扣交易成本後仲剩幾多？
- 高 accrual decile 近年改善，係咪同科技公司 working capital 結構有關？

## 第 2 週下一步

1. Rolling 5 年 alpha 圖同分時期 decile 單調性檢驗。
2. 加入 momentum factor 做四因子 alpha。
3. 寫 Part A 草稿：數據、定義差異、衰減證據、成本討論。
4. 準備第 3 週 OSAP Accruals signal 下載。
