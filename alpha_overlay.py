"""8% S&P 500 + 8% CIEQPU inside a Polish 1-3Y government bond portfolio (benchmark GPWB-B1Y3Y).

Run backtest.py first (uses results/history.csv). Outputs results/alpha_*.png, results/alpha.md

Active return vs benchmark = 16% x [ (sleeve - USD cash) - (benchmark - PLN cash) ]
where sleeve = 50/50 S&P 500 / CIEQPU, monthly rebalanced, net of costs, FX-hedged to PLN
(hedged return = USD return - USD cash + PLN cash).
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mt
import numpy as np
import pandas as pd

import backtest as bt

OUT = bt.OUT
W_SLEEVE = 0.16                 # 8% SPX + 8% CIEQPU
BENCH_YTM = 0.0492              # GPWB-B1Y3Y yield to maturity, GPW Benchmark stats 28 Oct 2026
BENCH_DUR = 2.02                # modified duration
PLN_CASH = 0.0389               # WIBOR 3M, 6 Nov 2026
BENCH_PREMIUM = BENCH_YTM - PLN_CASH   # what the displaced bonds earn over PLN cash
ERP = 0.04                      # forward equity risk premium used in the conservative case

h = pd.read_csv(OUT / "history.csv", index_col=0, parse_dates=True)
df = bt.load()
rf = (df["IRX"] / 100 / bt.ANN).reindex(h.index)
ex = pd.DataFrame({"sleeve": h["50/50 ret"] - rf, "spx": h["SPX TR ret"] - rf, "cq": h["CIEQPU ret"] - rf})
mex = (1 + ex).resample("ME").prod() - 1                       # monthly excess over USD cash
active = W_SLEEVE * (mex["sleeve"] - BENCH_PREMIUM / 12)       # monthly active return vs benchmark


def ann(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


def summary(a):
    te = a.std() * np.sqrt(12)
    cum = (1 + a).cumprod()
    r12 = (1 + a).rolling(12).apply(np.prod, raw=True) - 1
    return {"Alpha per year": f"{ann(a):.2%}", "Tracking error": f"{te:.2%}",
            "Information ratio": f"{a.mean() * 12 / te:.2f}",
            "Months ahead of benchmark": f"{(a > 0).mean():.0%}",
            "Rolling 12M periods ahead": f"{(r12.dropna() > 0).mean():.0%}",
            "Worst month vs benchmark": f"{a.min():.2%}", "Best month vs benchmark": f"{a.max():.2%}",
            "Worst 12M vs benchmark": f"{r12.min():.2%}",
            "Deepest shortfall vs benchmark": f"{(cum / cum.cummax() - 1).min():.2%}"}


H = pd.DataFrame({"2020-2026 (full)": summary(active), "2021-2026 (ex-COVID)": summary(active.loc["2021":])})

# forward scenarios: sleeve excess return over USD cash, per year
te = active.loc["2021":].std() * np.sqrt(12)
scen = {
    "History repeats (2020-26)": ann(mex["sleeve"]),
    "Ex-COVID history (2021-26)": ann(mex["sleeve"].loc["2021":]),
    "Conservative: equities +4% over cash, CIEQPU = cash": 0.5 * ERP,
    "Bad: equities = cash, CIEQPU bleeds as in 2023-24": 0.5 * ann(mex["cq"].loc["2023":"2024"]),
}
rows = {}
for k, s in scen.items():
    a = W_SLEEVE * (s - BENCH_PREMIUM)
    rows[k] = {"Sleeve excess over cash": f"{s:.1%}", "Expected alpha": f"{a:+.2%}",
               "Benchmark (yield)": f"{BENCH_YTM:.2%}", "Expected portfolio return": f"{BENCH_YTM + a:.2%}",
               "Information ratio": f"{a / te:.2f}"}
S = pd.DataFrame(rows).T

yr = ((1 + active).groupby(active.index.year).prod() - 1)
Y = pd.DataFrame({"Alpha vs benchmark": yr.map(lambda v: f"{v:+.2%}"),
                  "from S&P 500 (8%)": (0.08 * ((1 + mex["spx"]).groupby(mex.index.year).prod() - 1 - BENCH_PREMIUM)).map(lambda v: f"{v:+.2%}"),
                  "from CIEQPU (8%)": (0.08 * ((1 + mex["cq"]).groupby(mex.index.year).prod() - 1 - BENCH_PREMIUM)).map(lambda v: f"{v:+.2%}")})

# weight sensitivity (ex-COVID history and conservative case)
wrows = {}
for w in [0.04, 0.08, 0.12, 0.16]:
    a = 2 * w * (mex["sleeve"].loc["2021":] - BENCH_PREMIUM / 12)
    wrows[f"{w:.0%} + {w:.0%}"] = {"Alpha, ex-COVID history": f"{ann(a):+.2%}",
                                  "Alpha, conservative": f"{2 * w * (0.5 * ERP - BENCH_PREMIUM):+.2%}",
                                  "Tracking error": f"{a.std() * np.sqrt(12):.2%}",
                                  "Worst month vs benchmark": f"{a.min():.2%}"}
Wt = pd.DataFrame(wrows).T

txt = ["## Inputs\n", f"- Benchmark GPWB-B1Y3Y: yield {BENCH_YTM:.2%}, modified duration {BENCH_DUR}",
       f"- PLN cash (WIBOR 3M): {PLN_CASH:.2%}; benchmark premium over cash {BENCH_PREMIUM:.2%}",
       "\n## Forward scenarios\n", bt.md_table(S), "\n## Historical active return vs benchmark\n", bt.md_table(H),
       "\n## Alpha by calendar year\n", bt.md_table(Y), "\n## Sleeve size\n", bt.md_table(Wt)]
(OUT / "alpha.md").write_text("\n".join(txt) + "\n")
print("\n".join(txt))

# charts
cum = (1 + active).cumprod() - 1
fig, ax = plt.subplots(figsize=(10, 4.2))
ax.fill_between(cum.index, cum, 0, color=bt.COL["50/50"], alpha=0.2, lw=0)
ax.plot(cum.index, cum, color=bt.COL["50/50"], lw=2)
ax.axhline(0, color=bt.INK2, lw=0.8)
ax.yaxis.set_major_formatter(mt.PercentFormatter(1, decimals=0))
ax.annotate(f"{cum.iloc[-1]:+.1%}", (cum.index[-1], cum.iloc[-1]), xytext=(6, 0),
            textcoords="offset points", va="center", fontsize=9)
ax.set_title("Cumulative return ahead of the GPWB 1-3Y benchmark: 8% S&P 500 + 8% CIEQPU sleeve")
ax.margins(x=0.01)
fig.savefig(OUT / "alpha_cumulative.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(10, 3.8))
x = np.arange(len(yr))
b = ax.bar(x, yr, 0.55, color=bt.COL["50/50"])
for rect, v in zip(b, yr):
    ax.annotate(f"{v:+.1%}", (rect.get_x() + rect.get_width() / 2, v), xytext=(0, 3 if v >= 0 else -11),
                textcoords="offset points", ha="center", fontsize=9, color=bt.INK2)
ax.axhline(0, color=bt.INK2, lw=0.8)
ax.set_xticks(x, [f"{y}" + (" YTD" if y == yr.index[-1] else "") for y in yr.index])
ax.yaxis.set_major_formatter(mt.PercentFormatter(1, decimals=0))
ax.grid(axis="x", visible=False)
ax.set_title("Alpha vs benchmark by calendar year")
fig.savefig(OUT / "alpha_by_year.png"); plt.close(fig)
