"""Variant: the equity leg is the long side of the Long/Short IV Skew strategy (18 longs, unhedged)
instead of the S&P 500. Same weights as alpha_overlay.py: 18.7% equity leg + 8% CIEQPU vs 100% GPWB 1-3Y.

Long-side NAV: data/ivskew.csv (daily, simulated, net of the strategy's own costs).
Outputs results/ivskew.md, results/ivskew_*.png
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mt
import numpy as np
import pandas as pd

import backtest as bt
import gpwb

OUT = bt.OUT
W_C = 0.08
W_E = W_C * bt.PAIR[0] / bt.PAIR[1]            # 18.67%
PREM = 0.0492 - 0.0389                         # today's index yield minus PLN cash (forward scenarios)
ERP = 0.04
VIOLET = "#6a4ce2"

df = bt.load()
iv = pd.read_csv(bt.DATA / "ivskew.csv", index_col=0, parse_dates=True)["long_unhedged"]
px = pd.concat([df[["SP500TR", "CIEQPU", "IRX"]], iv.rename("LONG")], axis=1, sort=True).dropna()
r = px[["SP500TR", "CIEQPU", "LONG"]].pct_change().dropna()
r["SP500TR"] -= bt.COSTS["average"]["fee"][0] / bt.ANN
rf = (px["IRX"] / 100 / bt.ANN).reindex(r.index)
mo = lambda x: (1 + x).resample("ME").prod() - 1
ann = lambda x: (1 + x).prod() ** (12 / len(x)) - 1
beta = lambda y, x: np.cov(y, x)[0, 1] / np.var(x, ddof=1)
mex = pd.DataFrame({k: mo(r[k] - rf) for k in r})
ms = mo(r["SP500TR"])

bx = gpwb.monthly(end=r.index[-1])["excess"].reindex(mex.index)   # actual benchmark return minus PLN cash
legs = {"S&P 500 version": W_E * (mex["SP500TR"] - bx),
        "IV Skew long version": W_E * (mex["LONG"] - bx)}
cq = W_C * (mex["CIEQPU"] - bx)
tot = {k: v + cq for k, v in legs.items()}
sel = W_E * (mex["LONG"] - mex["SP500TR"])           # what stock selection adds

# 1. the equity leg on its own
def leg_stats(x):
    nav = (1 + x).cumprod()
    return {"Return per year": f"{nav.iloc[-1] ** (bt.ANN / len(x)) - 1:.1%}", "Volatility": f"{x.std() * np.sqrt(bt.ANN):.1%}",
            "Sharpe (vs T-bill)": f"{(x - rf).mean() * bt.ANN / (x.std() * np.sqrt(bt.ANN)):.2f}",
            "Max drawdown": f"{(nav / nav.cummax() - 1).min():.1%}",
            "Beta to S&P 500": f"{beta(x, r['SP500TR']):.2f}", "Correlation with S&P 500": f"{x.corr(r['SP500TR']):.2f}",
            "Correlation with CIEQPU": f"{x.corr(r['CIEQPU']):.2f}"}
pair = {"S&P 500": r["SP500TR"], "IV Skew long side": r["LONG"],
        "70/30 S&P 500 + CIEQPU": bt.rebalanced(r[["SP500TR", "CIEQPU"]], bt.PAIR, "M", "none"),
        "70/30 IV Skew long + CIEQPU": bt.rebalanced(r[["LONG", "CIEQPU"]], bt.PAIR, "M", "none")}
L = pd.DataFrame({k: leg_stats(v) for k, v in pair.items()})

# 2. alpha statistics, both versions
def summary(a):
    te = a.std() * np.sqrt(12)
    cum = (1 + a).cumprod()
    r12 = (1 + a).rolling(12).apply(np.prod, raw=True) - 1
    post = a.loc["2021":]
    return {"Alpha per year, 2020-26": f"{ann(a):+.2%}", "Alpha per year, 2021-26": f"{ann(post):+.2%}",
            "Tracking error, 2020-26": f"{te:.2%}", "Tracking error, 2021-26": f"{post.std() * np.sqrt(12):.2%}",
            "Information ratio, 2020-26": f"{a.mean() * 12 / te:.2f}",
            "Information ratio, 2021-26": f"{post.mean() / post.std() * np.sqrt(12):.2f}",
            "Months ahead of index": f"{(a > 0).mean():.0%}", "Rolling 12M periods ahead": f"{(r12.dropna() > 0).mean():.0%}",
            "Worst month vs index": f"{a.min():+.2%}", "Worst 12M vs index": f"{r12.min():+.2%}",
            "Deepest shortfall vs index": f"{(cum / cum.cummax() - 1).min():+.2%}",
            "Correlation with S&P 500, 2020-26": f"{a.corr(ms):+.2f}",
            "Avg monthly alpha, S&P 500 up": f"{a[ms > 0].mean():+.2%}", "Avg monthly alpha, S&P 500 down": f"{a[ms < 0].mean():+.2%}"}
H = pd.DataFrame({k: summary(v) for k, v in tot.items()})

# 3. yearly
g = lambda x: x.groupby(x.index.year).sum()
Y = pd.DataFrame({"S&P 500 version, total alpha": g(tot["S&P 500 version"]),
                  f"IV Skew long leg ({W_E:.1%})": g(legs["IV Skew long version"]),
                  f"CIEQPU leg ({W_C:.0%})": g(cq),
                  "IV Skew version, total alpha": g(tot["IV Skew long version"]),
                  "Added by stock selection": g(sel)})
Y.loc["Average per year"] = Y.sum() / (len(cq) / 12)
Yf = Y.map(lambda v: f"{v:+.2%}")

def month_grid(a):
    t = a.groupby([a.index.year, a.index.month]).first().unstack()
    t.columns = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][:len(t.columns)]
    t["Year"] = a.groupby(a.index.year).sum()
    return t.map(lambda v: "" if pd.isna(v) else f"{v * 100:+.2f}".replace("-0.00", "0.00").replace("+0.00", "0.00"))
M = month_grid(tot["IV Skew long version"])

# 4. forward scenarios with a haircut on the historical selection edge
edge = ann(mex["LONG"]) - ann(mex["SP500TR"])
edge21 = ann(mex["LONG"].loc["2021":]) - ann(mex["SP500TR"].loc["2021":])
rows = {}
for lab, e in {"Selection edge as in history": edge21, "Half the historical edge": edge21 / 2,
               "A quarter of the historical edge": edge21 / 4, "No edge (same as S&P 500 version)": 0.0}.items():
    for sc, (s, c) in {"ex-COVID history": (ann(mex["SP500TR"].loc["2021":]), ann(mex["CIEQPU"].loc["2021":])),
                       "conservative": (ERP, 0.0)}.items():
        rows.setdefault(lab, {"Long side beats S&P 500 by": f"{e:.1%}"})[f"Total alpha, {sc}"] = \
            f"{W_E * (s + e - PREM) + W_C * (c - PREM):+.2%}"
F = pd.DataFrame(rows).T

txt = [f"Sample {r.index[0]:%Y-%m-%d} to {r.index[-1]:%Y-%m-%d}. Weights: {W_E:.1%} equity leg + {W_C:.0%} CIEQPU + {1 - W_E - W_C:.1%} bonds.",
       f"Historical edge of the long side over the S&P 500: {edge:.1%} a year (2020-26), {edge21:.1%} (2021-26).",
       "\n## The equity leg and the 70/30 pair\n", bt.md_table(L),
       "\n## Alpha vs 100% GPWB 1-3Y: both versions\n", bt.md_table(H),
       "\n## Alpha by calendar year\n", bt.md_table(Yf),
       "\n## Monthly alpha, IV Skew version, % of portfolio\n", bt.md_table(M),
       "\n## Expected alpha with a haircut on the selection edge\n", bt.md_table(F)]
(OUT / "ivskew.md").write_text("\n".join(txt) + "\n")
print("\n".join(txt))

# charts
cols = {"S&P 500 version": bt.COL["SPX TR"], "IV Skew long version": VIOLET}
fig, ax = plt.subplots(figsize=(10, 4.4))
cum = {k: v.cumsum() for k, v in tot.items()}
for k, c in cols.items():
    ax.plot(cum[k].index, cum[k], color=c, lw=2, label=k)
ax.axhline(0, color=bt.INK2, lw=0.8)
ax.yaxis.set_major_formatter(mt.PercentFormatter(1, decimals=0))
bt.end_labels(ax, cum, lambda v: f"{v:+.1%}")
ax.legend(frameon=False, loc="upper left", ncol=2)
ax.set_title("Cumulative alpha vs 100% GPWB 1-3Y: equity leg as S&P 500 or as IV Skew long side")
ax.margins(x=0.01)
fig.savefig(OUT / "ivskew_cumulative.png"); plt.close(fig)

yl = pd.DataFrame({k: g(v) for k, v in tot.items()})
fig, ax = plt.subplots(figsize=(10, 4.2))
x, w = np.arange(len(yl)), 0.3
for i, (k, c) in enumerate(cols.items()):
    b = ax.bar(x + (i - 0.5) * w, yl[k], w * 0.92, color=c, label=k)
    for rect, v in zip(b, yl[k]):
        ax.annotate(f"{v * 100:+.1f}", (rect.get_x() + rect.get_width() / 2, v), xytext=(0, 3 if v >= 0 else -10),
                    textcoords="offset points", ha="center", fontsize=8, color=bt.INK2)
ax.axhline(0, color=bt.INK2, lw=0.8)
ax.set_xticks(x, [f"{y}{' YTD' if y == yl.index[-1] else ''}" for y in yl.index])
ax.yaxis.set_major_formatter(mt.PercentFormatter(1, decimals=0))
ax.grid(axis="x", visible=False)
ax.legend(frameon=False, ncol=2, loc="upper right")
ax.set_title("Alpha vs 100% GPWB 1-3Y by calendar year, both versions")
fig.savefig(OUT / "ivskew_by_year.png"); plt.close(fig)
