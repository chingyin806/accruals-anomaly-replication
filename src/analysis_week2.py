"""Week 2 analysis: rolling alpha, four-factor alpha, monotonicity, EW vs VW.

Extends Week 1 (src/analysis.py). Adds the Fama-French momentum factor,
rolling 60-month FF3 alpha, FF3+Momentum alphas, subperiod decile
monotonicity (Spearman), and an illustrative break-even transaction-cost
calculation for the equal-weighted long-short portfolio.

Returns in source files are in percent; converted to decimals here.
Alpha regressions use OLS with Newey-West (lag 6) standard errors.
"""
from pathlib import Path
import sys
import io
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import spearmanr

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analysis import (  # noqa: E402
    DATA, RESULTS, MISSING, PERIODS,
    parse_french_section, parse_factors, summary_stats,
    ols_newey_west, slice_period,
)

DEC_COLS = ["Lo 10"] + [f"Dec {i}" for i in range(2, 10)] + ["Hi 10"]


def parse_momentum(path: Path) -> pd.DataFrame:
    lines = path.read_text(errors="replace").splitlines()
    start = next(i for i, l in enumerate(lines) if l.strip() == ",Mom")
    rows = [lines[start]]
    for line in lines[start + 1:]:
        first = line.strip().split(",")[0].strip()
        if len(first) != 6 or not first.isdigit():
            break
        rows.append(line)
    df = pd.read_csv(io.StringIO("\n".join(rows)), index_col=0)
    df.index = pd.PeriodIndex(df.index.astype(str), freq="M")
    return df.apply(pd.to_numeric, errors="coerce").replace(MISSING, np.nan) / 100.0


def alpha_regression(y_s: pd.Series, X_df: pd.DataFrame) -> dict:
    ok = y_s.notna() & X_df.notna().all(axis=1)
    y = y_s[ok].values
    X = np.column_stack([np.ones(ok.sum()), X_df[ok].values])
    beta, tstats, r2 = ols_newey_west(y, X, lags=6)
    out = {"n_months": int(ok.sum()),
           "alpha_monthly_pct": beta[0] * 100, "alpha_t_NW6": tstats[0],
           "R2": r2}
    for j, col in enumerate(X_df.columns):
        out[f"beta_{col}"] = beta[j + 1]
        out[f"t_{col}"] = tstats[j + 1]
    return out


def main() -> None:
    ac = parse_french_section(DATA / "Portfolios_Formed_on_AC.csv",
                              "Value Weighted Returns -- Monthly")
    ac_ew = parse_french_section(DATA / "Portfolios_Formed_on_AC.csv",
                                 "Equal Weighted Returns -- Monthly")
    ff = parse_factors(DATA / "F-F_Research_Data_Factors.csv")
    mom = parse_momentum(DATA / "F-F_Momentum_Factor.csv")
    factors = ff.join(mom, how="left")

    print(f"AC VW monthly: {ac.index.min()} to {ac.index.max()}, {len(ac)} months")
    print(f"AC EW monthly: {ac_ew.index.min()} to {ac_ew.index.max()}, {len(ac_ew)} months")
    print(f"FF3 monthly:   {ff.index.min()} to {ff.index.max()}, {len(ff)} months")
    print(f"Mom monthly:   {mom.index.min()} to {mom.index.max()}, {len(mom)} months")
    print("Missing cells AC VW deciles:", int(ac[DEC_COLS].isna().sum().sum()))
    print("Missing cells AC EW deciles:", int(ac_ew[DEC_COLS].isna().sum().sum()))
    overlap = ac.index.intersection(factors.index)
    print("Missing Mom in AC sample:",
          int(factors.loc[overlap, "Mom"].isna().sum()))

    ls_vw = ac["Lo 10"] - ac["Hi 10"]
    ls_ew = ac_ew["Lo 10"] - ac_ew["Hi 10"]

    # --- 1. Rolling 60-month FF3 alpha (VW decile long-short) ---
    X3 = factors.reindex(ls_vw.index)[["Mkt-RF", "SMB", "HML"]]
    roll_rows = []
    window = 60
    for end in range(window, len(ls_vw) + 1):
        y_s = ls_vw.iloc[end - window:end]
        res = alpha_regression(y_s, X3.iloc[end - window:end])
        roll_rows.append({
            "window_end": str(y_s.index[-1]),
            "window_start": str(y_s.index[0]),
            "alpha_monthly_pct": res["alpha_monthly_pct"],
            "alpha_t_NW6": res["alpha_t_NW6"],
            "mean_monthly_pct": y_s.mean() * 100,
        })
    roll = pd.DataFrame(roll_rows)
    roll.to_csv(RESULTS / "rolling_ff3_alpha_60m.csv", index=False)
    print("\nRolling 60m FF3 alpha: "
          f"{roll['window_end'].iloc[0]} to {roll['window_end'].iloc[-1]}, "
          f"{len(roll)} windows")
    print("Last window:", roll.iloc[-1].to_dict())
    print("Share of windows alpha>0: "
          f"{(roll['alpha_monthly_pct'] > 0).mean():.3f}; "
          f"alpha t>1.96: {(roll['alpha_t_NW6'] > 1.96).mean():.3f}")
    print("Max alpha window:")
    print(roll.loc[roll['alpha_monthly_pct'].idxmax()].to_dict())
    print("Min alpha window:")
    print(roll.loc[roll['alpha_monthly_pct'].idxmin()].to_dict())
    # first window-end where alpha turns <=0 and stays mostly so: report last
    # window with t>1.96
    sig = roll[roll["alpha_t_NW6"] > 1.96]
    if len(sig):
        print("Last window with alpha t>1.96:", sig.iloc[-1]["window_end"])

    dates = pd.PeriodIndex(roll["window_end"], freq="M").to_timestamp()
    fig, axes = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
    axes[0].plot(dates, roll["alpha_monthly_pct"], linewidth=1.2,
                 label="Rolling 60-month FF3 alpha (%/month)")
    axes[0].axhline(0, color="black", linewidth=0.8)
    axes[0].set_ylabel("Alpha (%/month)")
    axes[0].set_title("Rolling 5-year FF3 alpha: accrual long-short "
                      "(VW decile, low minus high)")
    axes[0].legend(); axes[0].grid(alpha=0.3)
    axes[1].plot(dates, roll["alpha_t_NW6"], linewidth=1.2, color="tab:orange")
    axes[1].axhline(1.96, color="grey", linestyle="--", linewidth=0.8)
    axes[1].axhline(-1.96, color="grey", linestyle="--", linewidth=0.8)
    axes[1].axhline(0, color="black", linewidth=0.8)
    axes[1].set_ylabel("Alpha t-stat (Newey-West)")
    axes[1].grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(RESULTS / "rolling_ff3_alpha_60m.png", dpi=150)
    plt.close(fig)

    # --- 2. Four-factor alpha (FF3 + Mom), VW and EW, vs FF3 ---
    rows = []
    for label, series in [("decile_VW_Lo-Hi", ls_vw),
                          ("decile_EW_Lo-Hi", ls_ew)]:
        for pname, (a, b) in PERIODS.items():
            y_s = slice_period(series, a, b)
            for model, cols in [("FF3", ["Mkt-RF", "SMB", "HML"]),
                                ("FF3+Mom", ["Mkt-RF", "SMB", "HML", "Mom"])]:
                res = alpha_regression(
                    y_s, factors.reindex(y_s.index)[cols])
                rows.append({"portfolio": label, "period": pname,
                             "model": model, **res})
    alphas = pd.DataFrame(rows)
    alphas.to_csv(RESULTS / "ff4_alpha_long_short.csv", index=False)
    print("\nFF3 vs FF3+Mom alpha:")
    print(alphas[["portfolio", "period", "model", "n_months",
                  "alpha_monthly_pct", "alpha_t_NW6", "R2"]]
          .to_string(index=False, float_format=lambda x: f"{x:.3f}"))
    vw4 = alphas[(alphas.portfolio == "decile_VW_Lo-Hi")
                 & (alphas.model == "FF3+Mom")]
    print("\nVW FF3+Mom loadings:")
    print(vw4[["period", "beta_Mkt-RF", "beta_SMB", "beta_HML", "beta_Mom",
               "t_Mom"]].to_string(index=False,
                                   float_format=lambda x: f"{x:.3f}"))

    # --- 3. Subperiod decile monotonicity ---
    mono_rows, mean_rows = [], []
    for wlabel, frame in [("VW", ac), ("EW", ac_ew)]:
        for pname, (a, b) in PERIODS.items():
            sub = frame.loc[(frame.index >= pd.Period(a, "M"))
                            & (frame.index <= pd.Period(b, "M")), DEC_COLS]
            means = sub.mean() * 100
            rho, pval = spearmanr(np.arange(1, 11), means.values)
            mono_rows.append({
                "weighting": wlabel, "period": pname,
                "n_months": len(sub),
                "spearman_rho_decile_vs_mean": rho, "spearman_p": pval,
                "lo10_mean_pct": means.iloc[0], "hi10_mean_pct": means.iloc[-1],
                "lo_minus_hi_pct": means.iloc[0] - means.iloc[-1],
            })
            for i, col in enumerate(DEC_COLS, start=1):
                mean_rows.append({"weighting": wlabel, "period": pname,
                                  "decile": i, "column": col,
                                  "mean_monthly_pct": means[col],
                                  "n_months": int(sub[col].notna().sum())})
    mono = pd.DataFrame(mono_rows)
    mono.to_csv(RESULTS / "decile_monotonicity_by_period.csv", index=False)
    dec_means = pd.DataFrame(mean_rows)
    dec_means.to_csv(RESULTS / "decile_means_by_period.csv", index=False)
    print("\nDecile monotonicity (Spearman, decile rank vs mean return):")
    print(mono.to_string(index=False, float_format=lambda x: f"{x:.3f}"))

    fig, ax = plt.subplots(figsize=(10, 5.5))
    for pname in PERIODS:
        d = dec_means[(dec_means.weighting == "VW")
                      & (dec_means.period == pname)]
        ax.plot(d["decile"], d["mean_monthly_pct"], marker="o",
                label=pname, linewidth=1.2)
    ax.set_xlabel("Accrual decile (1 = lowest accrual, 10 = highest)")
    ax.set_ylabel("Mean monthly return (%)")
    ax.set_title("Mean return by accrual decile and subperiod (value-weighted)")
    ax.set_xticks(range(1, 11)); ax.legend(); ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(RESULTS / "decile_means_by_period.png", dpi=150)
    plt.close(fig)

    # --- 4. EW vs VW subperiod stats + illustrative break-even cost ---
    rows = []
    for label, series in [("decile_VW_Lo-Hi", ls_vw),
                          ("decile_EW_Lo-Hi", ls_ew)]:
        for pname, (a, b) in PERIODS.items():
            st = summary_stats(slice_period(series, a, b))
            rows.append({"portfolio": label, "period": pname, **st})
    ewvw = pd.DataFrame(rows)
    ewvw.to_csv(RESULTS / "ew_vs_vw_long_short_by_period.csv", index=False)
    print("\nEW vs VW long-short by period:")
    print(ewvw[["portfolio", "period", "n_months", "mean_monthly_pct",
                "ann_return_pct", "t_stat_mean", "sharpe_ann"]]
          .to_string(index=False, float_format=lambda x: f"{x:.3f}"))

    # Illustrative break-even cost: portfolios reform each June. Assume each
    # leg replaces a fraction T of its holdings once a year (one-way
    # turnover T per leg). Traded notional per year = 2 legs x 2 sides x T
    # = 4T times capital. Break-even cost per unit traded =
    # (mean monthly return x 12) / (4T). Gross of lending fees.
    cost_rows = []
    for pname, (a, b) in PERIODS.items():
        for label, series in [("decile_VW_Lo-Hi", ls_vw),
                              ("decile_EW_Lo-Hi", ls_ew)]:
            mean_m = slice_period(series, a, b).mean()
            for turnover in [0.5, 1.0, 1.5]:
                be = (mean_m * 12) / (4 * turnover)
                cost_rows.append({
                    "portfolio": label, "period": pname,
                    "mean_monthly_pct": mean_m * 100,
                    "assumed_oneway_turnover_per_leg_pa": turnover,
                    "breakeven_cost_bps_per_trade": be * 10000,
                })
    costs = pd.DataFrame(cost_rows)
    costs.to_csv(RESULTS / "breakeven_cost_illustrative.csv", index=False)
    print("\nIllustrative break-even cost (bps per trade):")
    print(costs.to_string(index=False, float_format=lambda x: f"{x:.1f}"))

    print("\nWeek 2 outputs written to", RESULTS)


if __name__ == "__main__":
    main()
