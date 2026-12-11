"""Which S&P 500 / CIEQPU split is market-neutral? Outputs results/neutral.md and neutral_*.png."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mt
import numpy as np
import pandas as pd

import backtest as bt

OUT = bt.OUT
df = bt.load()
r2 = df[["SP500TR", "CIEQPU"]].pct_change().dropna()
rf = (df["IRX"] / 100 / bt.ANN).reindex(r2.index)
spx, cq = bt.rebalanced(r2, [1, 0], None), bt.rebalanced(r2, [0, 1], None)
mo = lambda x: (1 + x).resample("ME").prod() - 1
ms, mc = mo(spx), mo(cq)
beta = lambda y, x: np.cov(y, x)[0, 1] / np.var(x, ddof=1)
neutral_w = lambda b: -b / (1 - b)          # S&P 500 weight that zeroes the pair's beta

# 1. CIEQPU's beta depends on how you measure it
post = slice("2021", None)
B = {
    "Daily, 2020-26": beta(cq, spx),
    "Monthly, 2020-26": beta(mc, ms),
    "Daily, 2021-26": beta(cq[post], spx[post]),
    "Monthly, 2021-26": beta(mc[post], ms[post]),
    "Ordinary days (S&P move under 2%)": beta(cq[spx.abs() < 0.02], spx[spx.abs() < 0.02]),
    "Sell-off days (S&P below -2%)": beta(cq[spx < -0.02], spx[spx < -0.02]),
    "Rally days (S&P above +2%)": beta(cq[spx > 0.02], spx[spx > 0.02]),
}
T1 = pd.DataFrame({k: {"CIEQPU beta to S&P 500": f"{b:+.2f}",
                       "S&P 500 weight for a neutral pair": f"{neutral_w(b):.0%}" if b < 0 else "none"}
                   for k, b in B.items()}).T

# 2. weight grid
eps = bt.episodes((1 + spx).cumprod())
named = {"COVID crash 2020": eps[0], "2022 bear market": eps[2], "Spring 2025": eps[4]}
grid, series = {}, {}
for ws in [0.6, 0.5, 0.4, 0.35, 0.3, 0.25, 0.2]:
    r = bt.rebalanced(r2, [ws, 1 - ws], "M")
    series[ws] = r
    mr, nav = mo(r), (1 + r).cumprod()
    s, sx = bt.stats(r, rf, spx), bt.stats(r[post], rf[post], spx[post])
    grid[f"{ws:.0%} / {1 - ws:.0%}"] = {
        "Beta daily": f"{s['Beta to SPX']:+.2f}", "Beta monthly": f"{beta(mr, ms):+.2f}",
        "Beta daily 2021-26": f"{sx['Beta to SPX']:+.2f}", "Beta monthly 2021-26": f"{beta(mr[post], ms[post]):+.2f}",
        "Avg month, S&P up": f"{mr[ms > 0].mean():+.1%}", "Avg month, S&P down": f"{mr[ms < 0].mean():+.1%}",
        **{k: f"{nav.loc[b] / nav.loc[a] - 1:+.1%}" for k, (a, b) in named.items()},
        "CAGR": f"{s['CAGR']:.1%}", "Volatility": f"{s['Volatility']:.1%}", "Sharpe": f"{s['Sharpe (vs T-bill)']:.2f}",
        "Max drawdown": f"{s['Max drawdown']:.1%}",
        "CAGR 2021-26": f"{sx['CAGR']:.1%}", "Sharpe 2021-26": f"{sx['Sharpe (vs T-bill)']:.2f}",
    }
G = pd.DataFrame(grid).T

# 3. the same 16% sleeve inside the bond portfolio, split neutrally
PREM = 0.0492 - 0.0389
exm = pd.DataFrame({"s": mo(spx - rf), "c": mo(cq - rf)})
ann = lambda x: (1 + x).prod() ** (12 / len(x)) - 1
sc = {"History repeats (2020-26)": (ann(exm.s), ann(exm.c)),
      "Ex-COVID history (2021-26)": (ann(exm.s[post]), ann(exm.c[post])),
      "Conservative: equities +4%, CIEQPU = cash": (0.04, 0.0),
      "Bad: equities = cash, CIEQPU bleeds as 2023-24": (0.0, ann(exm.c["2023":"2024"]))}
A = {}
for lab, (a, b) in {"8% + 8% (50/50)": (0.08, 0.08), "5.6% + 10.4% (35/65)": (0.056, 0.104),
                    "4.8% + 11.2% (30/70)": (0.048, 0.112)}.items():
    al = a * (exm.s - PREM / 12) + b * (exm.c - PREM / 12)
    A[lab] = {**{k: f"{a * (x - PREM) + b * (y - PREM):+.2f}%".replace("%", "") + "%" if False else f"{a * (x - PREM) + b * (y - PREM):+.2%}"
                 for k, (x, y) in sc.items()},
              "Tracking error (2021-26)": f"{al[post].std() * np.sqrt(12):.2%}",
              "Correlation of monthly alpha with S&P 500": f"{al.corr(ms):+.2f}",
              "Same, 2021-26": f"{al[post].corr(ms[post]):+.2f}",
              "Alpha in March 2020": f"{al['2020-03'].iloc[0]:+.2%}",
              "Worst month vs index": f"{al.min():+.2%}"}
A = pd.DataFrame(A)

txt = ["## CIEQPU beta to the S&P 500, by measure\n", bt.md_table(T1),
       "\n## S&P 500 / CIEQPU weight grid (monthly rebalanced, net of costs)\n", bt.md_table(G),
       "\n## 16% sleeve vs 100% GPWB 1-3Y: alpha by split (S&P 500 + CIEQPU)\n", bt.md_table(A)]
(OUT / "neutral.md").write_text("\n".join(txt) + "\n")
print("\n".join(txt))

# chart 1: pair beta vs S&P weight under four measures
ws = np.linspace(0, 0.8, 81)
lines = {"Daily, 2020-26": bt.COL["SPX TR"], "Monthly, 2020-26": bt.COL["CIEQPU"],
         "Daily, 2021-26": bt.COL[bt.LABEL], "Ordinary days (S&P move under 2%)": "#f2a600"}
fig, ax = plt.subplots(figsize=(10, 4.6))
ser = {}
for k, c in lines.items():
    y = ws + (1 - ws) * B[k]
    ax.plot(ws, y, color=c, lw=2, label=f"{k}: neutral at {neutral_w(B[k]):.0%} S&P 500")
    ax.plot([neutral_w(B[k])], [0], "o", color=c, ms=8, mec="white", mew=2, zorder=5)
ax.axhline(0, color=bt.INK, lw=1)
ax.axvline(0.5, color=bt.INK2, lw=0.8, ls=":")
ax.annotate("50 / 50", (0.5, ax.get_ylim()[0]), xytext=(4, 6), textcoords="offset points", fontsize=9, color=bt.INK2)
ax.xaxis.set_major_formatter(mt.PercentFormatter(1, decimals=0))
ax.set_xlabel("S&P 500 weight in the pair (rest in CIEQPU)"); ax.set_ylabel("Beta of the pair to the S&P 500")
ax.legend(frameon=False, loc="upper left")
ax.set_title("Where the pair is market-neutral depends on how beta is measured")
ax.margins(x=0)
fig.savefig(OUT / "neutral_beta.png"); plt.close(fig)

# chart 2: growth of 100, 50/50 vs 30/70
fig, ax = plt.subplots(figsize=(10, 4.6))
navs = {"50/50": (100 * (1 + series[0.5]).cumprod(), bt.COL[bt.LABEL]),
        "30/70 (market-neutral)": (100 * (1 + series[0.3]).cumprod(), "#6a4ce2"),
        "SPX TR": (100 * (1 + spx).cumprod(), bt.COL["SPX TR"])}
for n, (s, c) in navs.items():
    ax.plot(s.index, s, color=c, lw=2, label=n)
ax.set_yscale("log"); ax.set_yticks([75, 100, 150, 200, 300])
ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v, _: f"{v:.0f}")); ax.yaxis.set_minor_formatter(mt.NullFormatter())
bt.end_labels(ax, {n: s for n, (s, c) in navs.items()}, lambda v: f"{v:.0f}")
ax.legend(frameon=False, loc="upper left", ncol=3)
ax.set_title("Growth of 100 (log scale): 50/50 vs the market-neutral 30/70 split")
ax.margins(x=0.01)
fig.savefig(OUT / "neutral_pnl.png"); plt.close(fig)
