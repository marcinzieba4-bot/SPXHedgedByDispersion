"""18.7% S&P 500 + 8% CIEQPU (a 70/30 pair, CIEQPU capped at 8%) inside a Polish 1-3Y government bond portfolio (benchmark GPWB-B1Y3Y).

Run backtest.py first (uses results/history.csv). Outputs results/alpha_*.png, results/alpha.md

Alpha = portfolio (73.3% benchmark + 18.7% S&P 500 + 8% CIEQPU, reset monthly) minus 100% benchmark
      = 18.7% x [(S&P 500 - USD cash) - (benchmark - PLN cash)]
      + 8%    x [(CIEQPU  - USD cash) - (benchmark - PLN cash)]
Both legs net of costs and FX-hedged to PLN (hedged return = USD return - USD cash + PLN cash).
History uses the actual month-by-month benchmark return (index rebuilt in gpwb.py) and the NBP rate as PLN cash;
the forward scenarios use today's index yield minus WIBOR 3M.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mt
import numpy as np
import pandas as pd

import backtest as bt
import gpwb

OUT = bt.OUT
BENCH_YTM = 0.0492              # GPWB-B1Y3Y yield to maturity, GPW Benchmark stats 28 Oct 2026
BENCH_DUR = 2.02                # modified duration
PLN_CASH = 0.0389               # WIBOR 3M, 6 Nov 2026
BENCH_PREMIUM = BENCH_YTM - PLN_CASH   # what the displaced bonds earn over PLN cash
ERP = 0.04                      # forward equity risk premium used in the conservative case

h = pd.read_csv(OUT / "history.csv", index_col=0, parse_dates=True)
df = bt.load()
rf = (df["IRX"] / 100 / bt.ANN).reindex(h.index)
ex = pd.DataFrame({"spx": h["SPX TR ret"] - rf, "cq": h["CIEQPU ret"] - rf})
mex = (1 + ex).resample("ME").prod() - 1                       # monthly excess over USD cash
W_C = 0.08                                                     # CIEQPU weight in the portfolio (maximum)
W_S = W_C * bt.PAIR[0] / bt.PAIR[1]                            # equity weight follows the pair split: 70/30 -> 18.7%
SN, CN = f"S&P 500 ({W_S:.1%})", f"CIEQPU ({W_C:.0%})"
# Actual benchmark, month by month: index return minus PLN cash
BM = gpwb.monthly(end=h.index[-1]).reindex(mex.index)
bx = BM["excess"]
# Active return vs 100% benchmark, by leg: each leg replaces benchmark bonds of the same weight
leg = pd.DataFrame({SN: W_S * (mex["spx"] - bx), CN: W_C * (mex["cq"] - bx)})
active = leg.sum(axis=1)
LEGCOL = {SN: bt.COL["SPX TR"], CN: bt.COL["CIEQPU"]}


def ann(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


def summary(a):
    te = a.std() * np.sqrt(12)
    cum = (1 + a).cumprod()
    r12 = (1 + a).rolling(12).apply(np.prod, raw=True) - 1
    return {"Alpha per year": f"{ann(a):+.2%}", "Tracking error": f"{te:.2%}",
            "Information ratio": f"{a.mean() * 12 / te:.2f}",
            "Months ahead of benchmark": f"{(a > 0).mean():.0%}",
            "Rolling 12M periods ahead": f"{(r12.dropna() > 0).mean():.0%}",
            "Worst month vs benchmark": f"{a.min():+.2%}", "Best month vs benchmark": f"{a.max():+.2%}",
            "Worst 12M vs benchmark": f"{r12.min():+.2%}",
            "Deepest shortfall vs benchmark": f"{(cum / cum.cummax() - 1).min():+.2%}"}


def cols(d):
    return pd.DataFrame({"Total": summary(d.sum(axis=1)), **{c: summary(d[c]) for c in d}})


H = cols(leg)
HX = cols(leg.loc["2021":])

# forward scenarios: each leg's return over USD cash, per year
scen = {
    "History repeats (2020-26)": (ann(mex["spx"]), ann(mex["cq"])),
    "Ex-COVID history (2021-26)": (ann(mex["spx"].loc["2021":]), ann(mex["cq"].loc["2021":])),
    "Conservative: equities +4% over cash, CIEQPU = cash": (ERP, 0.0),
    "Bad: equities = cash, CIEQPU bleeds as in 2023-24": (0.0, ann(mex["cq"].loc["2023":"2024"])),
}
rows = {}
for k, (s, c) in scen.items():
    a_s, a_c = W_S * (s - BENCH_PREMIUM), W_C * (c - BENCH_PREMIUM)
    rows[k] = {"S&P 500 over cash": f"{s:.1%}", "CIEQPU over cash": f"{c:.1%}",
               f"Alpha from {SN}": f"{a_s:+.2%}", f"Alpha from {CN}": f"{a_c:+.2%}",
               "Total alpha": f"{a_s + a_c:+.2%}", "Portfolio return": f"{BENCH_YTM + a_s + a_c:.2%}"}
S = pd.DataFrame(rows).T

# the benchmark itself, year by year
by = BM.groupby(BM.index.year).apply(lambda g: (1 + g[["bench", "cash"]]).prod() - 1)
by.loc["Per year, 2020-26"] = (1 + BM[["bench", "cash"]]).prod() ** (12 / len(BM)) - 1
by.loc["Per year, 2021-26"] = (1 + BM.loc["2021":, ["bench", "cash"]]).prod() ** (12 / len(BM.loc["2021":])) - 1
B = pd.DataFrame({"GPWB 1-3Y return": by["bench"], "PLN cash (NBP rate)": by["cash"],
                  "Index minus cash": by["bench"] - by["cash"]}).map(lambda v: f"{v:+.2%}")
B["Cost of holding the sleeve instead of bonds"] = [f"{-(W_S + W_C) * (a - b):+.2%}" for a, b in zip(by["bench"], by["cash"])]
B = B.rename(columns={"Cost of holding the sleeve instead of bonds": f"Effect on alpha of not holding {W_S + W_C:.1%} in bonds"})

# yearly alpha (sum of monthly alpha, so the two legs add up to the total)
yl = leg.groupby(leg.index.year).sum()
yl.loc["Average per year"] = leg.sum() / (len(leg) / 12)
Y = yl.assign(**{"Total alpha": yl.sum(axis=1)}).map(lambda v: f"{v:+.2%}")
yl = yl.drop(index="Average per year")


def month_grid(a):
    g = a.groupby([a.index.year, a.index.month]).first().unstack()
    g.columns = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][:len(g.columns)]
    g["Year"] = a.groupby(a.index.year).sum()
    return g.map(lambda v: "" if pd.isna(v) else f"{v * 100:+.2f}".replace("-0.00", "0.00").replace("+0.00", "0.00"))


M = {"Total": month_grid(active), **{c: month_grid(leg[c]) for c in leg}}

# scaling
wrows = {}
for k in [0.25, 0.5, 0.75, 1.0]:
    a = leg.loc["2021":].sum(axis=1) * k
    wrows[f"{k * W_S:.1%} + {k * W_C:.1%}"] = {
        "Scale": f"{k:.3g}x", "Alpha, ex-COVID history": f"{ann(a):+.2%}",
        "Alpha, conservative": f"{k * (W_S * (ERP - BENCH_PREMIUM) - W_C * BENCH_PREMIUM):+.2%}",
        "Tracking error": f"{a.std() * np.sqrt(12):.2%}", "Worst month vs index": f"{a.min():+.2%}"}
Wt = pd.DataFrame(wrows).T
# stock selection in the equity leg
SEL = pd.DataFrame({f"{x:.0%}": {"Extra alpha per year": f"{W_S * x:+.2%}"} for x in [0.01, 0.02, 0.03, 0.05]}).T
# market link of the alpha
ms = (1 + h["SPX TR ret"]).resample("ME").prod() - 1
LINK = pd.DataFrame({"Total alpha": {
    "Correlation with S&P 500 monthly return, 2020-26": f"{active.corr(ms):+.2f}",
    "Correlation with S&P 500 monthly return, 2021-26": f"{active.loc['2021':].corr(ms.loc['2021':]):+.2f}",
    "Average monthly alpha when S&P 500 rises": f"{active[ms > 0].mean():+.2%}",
    "Average monthly alpha when S&P 500 falls": f"{active[ms < 0].mean():+.2%}"}})

# 70/30 vs 60/40 with CIEQPU at its 8% maximum
beta = lambda y, x: np.cov(y, x)[0, 1] / np.var(x, ddof=1)
dly = pd.DataFrame({"s": h["SPX TR ret"], "c": h["CIEQPU ret"]})
R2 = df[["SP500TR", "CIEQPU"]].pct_change().dropna()
CMP = {}
for lab, (ps, pc) in {"70/30": (0.7, 0.3), "60/40": (0.6, 0.4)}.items():
    ws, wc = W_C * ps / pc, W_C
    al = ws * (mex["spx"] - bx) + wc * (mex["cq"] - bx)
    pr = bt.rebalanced(R2, [ps, pc], "M")                           # pair, monthly rebalanced, net of costs
    yrs = al.groupby(al.index.year).sum()
    te = al.loc["2021":].std() * np.sqrt(12)
    exc = ann(al.loc["2021":])
    CMP[f"{lab}: {ws:.1%} S&P 500 + {wc:.0%} CIEQPU"] = {
        "Bonds": f"{1 - ws - wc:.1%}",
        "Pair beta to S&P 500, 2020-26": f"{beta(pr, dly.s):+.2f}",
        "Pair beta to S&P 500, 2021-26": f"{beta(pr.loc['2021':], dly.s.loc['2021':]):+.2f}",
        "Portfolio equity beta (sleeve x pair beta)": f"{(ws + wc) * beta(pr, dly.s):.3f}",
        "Alpha correlation with S&P 500, 2020-26": f"{al.corr(ms):+.2f}",
        "Alpha correlation with S&P 500, 2021-26": f"{al.loc['2021':].corr(ms.loc['2021':]):+.2f}",
        "Avg monthly alpha, S&P 500 up": f"{al[ms > 0].mean():+.2%}",
        "Avg monthly alpha, S&P 500 down": f"{al[ms < 0].mean():+.2%}",
        "Alpha per year, 2020-26": f"{ann(al):+.2%}", "Alpha per year, 2021-26": f"{exc:+.2%}",
        "Alpha, conservative case": f"{ws * (ERP - BENCH_PREMIUM) - wc * BENCH_PREMIUM:+.2%}",
        "Tracking error, 2021-26": f"{te:.2%}", "Information ratio, 2021-26": f"{al.loc['2021':].mean() * 12 / te:.2f}",
        "Alpha in 2020": f"{yrs[2020]:+.2%}", "Alpha in 2022": f"{yrs[2022]:+.2%}",
        "Alpha in March 2020": f"{al['2020-03'].iloc[0]:+.2%}",
        "Worst month vs index": f"{al.min():+.2%}", "Worst 12M vs index": f"{((1 + al).rolling(12).apply(np.prod, raw=True) - 1).min():+.2%}",
    }
CMP = pd.DataFrame(CMP)

txt = [f"Alpha = ({1 - W_S - W_C:.1%} GPWB 1-3Y + {W_S:.1%} S&P 500 + {W_C:.0%} CIEQPU) minus 100% GPWB 1-3Y.",
       "\n## Inputs\n", f"- Benchmark GPWB-B1Y3Y: yield {BENCH_YTM:.2%}, modified duration {BENCH_DUR}",
       f"- PLN cash (WIBOR 3M): {PLN_CASH:.2%}; benchmark premium over cash {BENCH_PREMIUM:.2%}",
       "\n## Forward scenarios\n", bt.md_table(S),
       "\n## The benchmark: rebuilt GPWB 1-3Y vs PLN cash\n", bt.md_table(B),
       "\n## Alpha by calendar year (sum of monthly alpha)\n", bt.md_table(Y),
       *[x for k, g in M.items() for x in (f"\n## Monthly alpha, % of portfolio: {k}\n", bt.md_table(g))],
       "\n## Historical alpha statistics, 2020-2026\n", bt.md_table(H),
       "\n## Historical alpha statistics, 2021-2026 (ex-COVID)\n", bt.md_table(HX),
       "\n## Scaling the sleeve\n", bt.md_table(Wt),
       "\n## Stock selection: S&P 500 leg outperformance per year\n", bt.md_table(SEL),
       "\n## Link between alpha and the equity market\n", bt.md_table(LINK),
       "\n## 70/30 vs 60/40 with CIEQPU at 8%\n", bt.md_table(CMP)]
(OUT / "alpha.md").write_text("\n".join(txt) + "\n")
print("\n".join(txt))

# charts ------------------------------------------------------------------
cum = leg.cumsum().assign(Total=active.cumsum())
fig, ax = plt.subplots(figsize=(10, 4.4))
for c in leg:
    ax.plot(cum.index, cum[c], color=LEGCOL[c], lw=2, label=c)
ax.plot(cum.index, cum["Total"], color=bt.COL[bt.LABEL], lw=2.4, label="Total alpha")
ax.axhline(0, color=bt.INK2, lw=0.8)
ax.yaxis.set_major_formatter(mt.PercentFormatter(1, decimals=0))
bt.end_labels(ax, {**{c: cum[c] for c in leg}, "Total": cum["Total"]}, lambda v: f"{v:+.1%}")
ax.legend(frameon=False, loc="upper left", ncol=3)
ax.set_title("Cumulative alpha vs 100% GPWB 1-3Y (sum of monthly alpha)")
ax.margins(x=0.01)
fig.savefig(OUT / "alpha_cumulative.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(10, 4.2))
x, w = np.arange(len(yl)), 0.3
for i, c in enumerate(leg):
    b = ax.bar(x + (i - 0.5) * w, yl[c], w * 0.92, color=LEGCOL[c], label=c)
    for rect, v in zip(b, yl[c]):
        ax.annotate(f"{v * 100:+.1f}", (rect.get_x() + rect.get_width() / 2, v), xytext=(0, 3 if v >= 0 else -10),
                    textcoords="offset points", ha="center", fontsize=8, color=bt.INK2)
ax.axhline(0, color=bt.INK2, lw=0.8)
tot = yl.sum(axis=1)
ax.set_xticks(x, [f"{y}{' YTD' if y == yl.index[-1] else ''}\ntotal {v * 100:+.1f}%" for y, v in zip(yl.index, tot)])
ax.yaxis.set_major_formatter(mt.PercentFormatter(1, decimals=0))
ax.grid(axis="x", visible=False)
ax.legend(frameon=False, ncol=2, loc="upper right")
ax.set_title("Alpha vs 100% GPWB 1-3Y by calendar year: contribution of each leg")
fig.savefig(OUT / "alpha_by_year.png"); plt.close(fig)
