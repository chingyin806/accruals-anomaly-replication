"""Week 1 analysis: accrual-sorted portfolios (French Data Library).

Long-short = Lo 10 (lowest accrual decile) minus Hi 10 (highest accrual
decile), value-weighted monthly returns. Also quintile version for reference.
FF3 alpha via OLS with Newey-West (lag 6) standard errors.
Returns in source files are in percent; converted to decimals here.
"""
from pathlib import Path
import io
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)

MISSING = [-99.99, -999.0]


def parse_french_section(path: Path, section_marker: str) -> pd.DataFrame:
    """Parse one monthly section of a French library CSV file."""
    lines = path.read_text(errors="replace").splitlines()
    start = None
    for i, line in enumerate(lines):
        if section_marker in line:
            start = i + 1  # header row follows the marker
            break
    if start is None:
        raise ValueError(f"Section {section_marker!r} not found in {path}")
    rows = [lines[start]]
    for line in lines[start + 1:]:
        stripped = line.strip()
        if not stripped:
            break
        first = stripped.split(",")[0].strip()
        if len(first) != 6 or not first.isdigit():
            break  # annual section (YYYY) or next block
        rows.append(line)
    df = pd.read_csv(io.StringIO("\n".join(rows)), index_col=0)
    df.index = pd.PeriodIndex(df.index.astype(str), freq="M")
    df = df.apply(pd.to_numeric, errors="coerce")
    df = df.replace(MISSING, np.nan) / 100.0
    return df


def parse_factors(path: Path) -> pd.DataFrame:
    lines = path.read_text(errors="replace").splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith(",Mkt-RF"))
    rows = [lines[start]]
    for line in lines[start + 1:]:
        first = line.strip().split(",")[0].strip()
        if len(first) != 6 or not first.isdigit():
            break
        rows.append(line)
    df = pd.read_csv(io.StringIO("\n".join(rows)), index_col=0)
    df.index = pd.PeriodIndex(df.index.astype(str), freq="M")
    return df.apply(pd.to_numeric, errors="coerce").replace(MISSING, np.nan) / 100.0


def summary_stats(r: pd.Series) -> dict:
    r = r.dropna()
    n = len(r)
    mean_m = r.mean()
    sd_m = r.std(ddof=1)
    t = mean_m / (sd_m / np.sqrt(n)) if sd_m > 0 else np.nan
    ann_ret = (1 + r).prod() ** (12 / n) - 1
    ann_vol = sd_m * np.sqrt(12)
    sharpe = mean_m / sd_m * np.sqrt(12) if sd_m > 0 else np.nan
    cum = (1 + r).prod() - 1
    return {
        "n_months": n,
        "mean_monthly_pct": mean_m * 100,
        "ann_return_pct": ann_ret * 100,
        "ann_vol_pct": ann_vol * 100,
        "t_stat_mean": t,
        "sharpe_ann": sharpe,
        "cumulative_pct": cum * 100,
    }


def ols_newey_west(y: np.ndarray, X: np.ndarray, lags: int = 6):
    """OLS with Newey-West HAC covariance. Returns coef, t-stats, R2."""
    n, k = X.shape
    XtX_inv = np.linalg.inv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    resid = y - X @ beta
    # HAC meat
    S = np.zeros((k, k))
    for t in range(n):
        xt = X[t][:, None]
        S += resid[t] ** 2 * (xt @ xt.T)
    for lag in range(1, lags + 1):
        w = 1 - lag / (lags + 1)
        for t in range(lag, n):
            xt, xtl = X[t][:, None], X[t - lag][:, None]
            S += w * resid[t] * resid[t - lag] * (xt @ xtl.T + xtl @ xt.T)
    cov = XtX_inv @ S @ XtX_inv
    se = np.sqrt(np.diag(cov))
    ss_res = (resid ** 2).sum()
    ss_tot = ((y - y.mean()) ** 2).sum()
    return beta, beta / se, 1 - ss_res / ss_tot


PERIODS = {
    "full": ("1963-07", "2100-01"),
    "1963-1996_original_era": ("1963-07", "1996-12"),
    "1997-2010": ("1997-01", "2010-12"),
    "2011-latest": ("2011-01", "2100-01"),
}


def slice_period(s, start, end):
    idx = s.index
    mask = (idx >= pd.Period(start, "M")) & (idx <= pd.Period(end, "M"))
    return s[mask]


def main() -> None:
    ac = parse_french_section(DATA / "Portfolios_Formed_on_AC.csv",
                              "Value Weighted Returns -- Monthly")
    ac_ew = parse_french_section(DATA / "Portfolios_Formed_on_AC.csv",
                                 "Equal Weighted Returns -- Monthly")
    ff = parse_factors(DATA / "F-F_Research_Data_Factors.csv")

    print(f"AC VW monthly: {ac.index.min()} to {ac.index.max()}, {len(ac)} months")
    print(f"AC EW monthly: {ac_ew.index.min()} to {ac_ew.index.max()}, {len(ac_ew)} months")
    print(f"FF3 monthly:   {ff.index.min()} to {ff.index.max()}, {len(ff)} months")
    print("Missing cells in AC VW deciles:",
          int(ac[["Lo 10", "Hi 10"]].isna().sum().sum()))

    ls_decile = ac["Lo 10"] - ac["Hi 10"]
    ls_quintile = ac["Lo 20"] - ac["Hi 20"]
    ls_ew = ac_ew["Lo 10"] - ac_ew["Hi 10"]

    # --- summary by period ---
    rows = []
    for label, series in [("decile_VW_Lo-Hi", ls_decile),
                          ("quintile_VW_Lo-Hi", ls_quintile),
                          ("decile_EW_Lo-Hi", ls_ew)]:
        for pname, (a, b) in PERIODS.items():
            st = summary_stats(slice_period(series, a, b))
            rows.append({"portfolio": label, "period": pname, **st})
    summary = pd.DataFrame(rows)
    summary.to_csv(RESULTS / "long_short_summary.csv", index=False)
    print(summary.to_string(index=False, float_format=lambda x: f"{x:.3f}"))

    # --- decile means (full sample) ---
    dec_cols = ["Lo 10"] + [f"Dec {i}" for i in range(2, 10)] + ["Hi 10"]
    dec = pd.DataFrame([summary_stats(ac[c]) for c in dec_cols], index=dec_cols)
    dec.to_csv(RESULTS / "decile_summary_full.csv")
    print("\nDecile means (monthly %):")
    print((dec["mean_monthly_pct"]).round(3).to_string())

    # --- FF3 alpha for long-short ---
    alpha_rows = []
    for pname, (a, b) in PERIODS.items():
        y_s = slice_period(ls_decile, a, b)
        X_df = ff.reindex(y_s.index)[["Mkt-RF", "SMB", "HML"]]
        ok = y_s.notna() & X_df.notna().all(axis=1)
        y = y_s[ok].values
        X = np.column_stack([np.ones(ok.sum()), X_df[ok].values])
        beta, tstats, r2 = ols_newey_west(y, X, lags=6)
        alpha_rows.append({
            "period": pname, "n_months": int(ok.sum()),
            "alpha_monthly_pct": beta[0] * 100, "alpha_t_NW6": tstats[0],
            "beta_MktRF": beta[1], "beta_SMB": beta[2], "beta_HML": beta[3],
            "t_MktRF": tstats[1], "t_SMB": tstats[2], "t_HML": tstats[3],
            "R2": r2,
        })
    alpha = pd.DataFrame(alpha_rows)
    alpha.to_csv(RESULTS / "ff3_alpha_long_short.csv", index=False)
    print("\nFF3 alpha (decile VW long-short):")
    print(alpha.to_string(index=False, float_format=lambda x: f"{x:.3f}"))

    # --- chart: cumulative growth ---
    fig, axes = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
    dates = ls_decile.index.to_timestamp()
    for label, series in [("Decile VW Lo-Hi", ls_decile),
                          ("Quintile VW Lo-Hi", ls_quintile),
                          ("Decile EW Lo-Hi", ls_ew)]:
        growth = (1 + series.fillna(0)).cumprod()
        axes[0].plot(dates, growth, label=label, linewidth=1.2)
    axes[0].set_yscale("log")
    axes[0].set_ylabel("Growth of $1 (log scale)")
    axes[0].set_title("Accrual long-short (low minus high accrual), French portfolios")
    axes[0].legend()
    axes[0].grid(alpha=0.3)
    roll = ls_decile.rolling(60).mean() * 12 * 100
    axes[1].plot(dates, roll, linewidth=1.2)
    axes[1].axhline(0, color="black", linewidth=0.8)
    axes[1].set_ylabel("Rolling 5y mean, annualised %")
    axes[1].grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(RESULTS / "cumulative_long_short.png", dpi=150)
    print(f"\nChart saved: {RESULTS / 'cumulative_long_short.png'}")


if __name__ == "__main__":
    main()
