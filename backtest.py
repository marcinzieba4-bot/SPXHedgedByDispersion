"""SPX hedged by dispersion: 35% S&P 500 Total Return + 65% Citi CIEQPU backtest.

Usage:
    python backtest.py            # uses cached data/market.csv
    python backtest.py --download # refreshes market data from Yahoo first
    python backtest.py --cost high # none | low | average (default) | high

Outputs: results/*.png, results/stats.md, results/history.csv
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mt
import numpy as np
import pandas as pd

ROOT = Path(__file__).parent
DATA, OUT = ROOT / "data", ROOT / "results"
OUT.mkdir(exist_ok=True)
ANN = 252

# categorical slots (fixed order): SPX, CIEQPU, pair
PAIR = [0.35, 0.65]            # S&P 500 / CIEQPU weights of the pair
LABEL = "35/65"
COL = {"SPX TR": "#257de0", "CIEQPU": "#f47230", LABEL: "#00b894"}
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({
    "font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": INK2,
    "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "axes.axisbelow": True, "figure.dpi": 160, "savefig.bbox": "tight",
    "axes.titlelocation": "left", "axes.titleweight": "bold",
})


# ---------------------------------------------------------------- data
def download_market():
    import yfinance as yf
    px = yf.download(["^SP500TR", "^VIX", "^IRX"], start="2019-12-30",
                     auto_adjust=True, progress=False)["Close"]
    px.columns = ["SP500TR", "IRX", "VIX"] if list(px.columns) == ["^IRX", "^SP500TR", "^VIX"] \
        else [c.strip("^") for c in px.columns]
    px = px.rename(columns={"SP500TR": "SP500TR"})
    px.index.name = "date"
    px.to_csv(DATA / "market.csv")


def load():
    c = pd.read_csv(DATA / "cieqpu.csv")
    c.index = pd.to_datetime(c["date_"]).dt.tz_localize(None).dt.normalize()
    m = pd.read_csv(DATA / "market.csv", index_col=0, parse_dates=True)
    df = pd.concat([c["close_"].rename("CIEQPU"), m], axis=1, sort=True)
    df = df.dropna(subset=["CIEQPU", "SP500TR"])
    df[["IRX", "VIX"]] = df[["IRX", "VIX"]].ffill()
    return df


# ---------------------------------------------------------------- portfolio
# Cost assumptions (average / typical; columns are [SPX leg, CIEQPU leg]).
#   fee: running cost per year  - SPX: ETF fee / futures carry
#   tc : cost per unit of notional traded (half-spread + commission)
# CIEQPU: Citi's costs are already embedded in the published index level, so no
# further fee or dealing cost is charged on that leg.
COSTS = {
    "none": {"fee": [0.0, 0.0], "tc": [0.0, 0.0]},
    "low": {"fee": [0.0003, 0.0], "tc": [0.0001, 0.0]},
    "average": {"fee": [0.0007, 0.0], "tc": [0.0002, 0.0]},
    "high": {"fee": [0.0015, 0.0], "tc": [0.0005, 0.0]},
}


def rebalanced(r, w, freq="M", cost="average", detail=False):
    """Fixed-weight portfolio, weights drift between rebalances. freq: D/M/Q/None.

    Running fees accrue daily on each leg; trading cost is charged on the notional
    traded at inception and at every rebalance.
    """
    w = np.asarray(w, float)
    fee, tc = (np.asarray(COSTS[cost][k], float) for k in ("fee", "tc"))
    cur = w * (1 - (w * tc).sum())          # entry cost
    out, idx, traded, paid = [], r.index, 0.0, (w * tc).sum()
    vals = r.values - fee / ANN
    for i in range(len(idx)):
        if i > 0:
            p, q = idx[i - 1], idx[i]
            if (freq == "D" or (freq == "M" and p.month != q.month)
                    or (freq == "Q" and p.quarter != q.quarter)):
                tot = cur.sum()
                trade = np.abs(w * tot - cur)
                c = (trade * tc).sum()
                traded += trade.sum() / tot
                paid += c / tot
                cur = w * (tot - c)
        cur = cur * (1 + vals[i])
        out.append(cur.sum())
    nav = pd.Series(out, index=idx)
    ret = nav.pct_change().fillna(nav.iloc[0] - 1)
    if detail:
        yrs = len(idx) / ANN
        return ret, {"turnover": traded / yrs, "trading cost": paid / yrs,
                     "running fees": float((w * fee).sum())}
    return ret


def dd(nav):
    return nav / nav.cummax() - 1


def stats(r, rf, bench):
    nav = (1 + r).cumprod()
    yrs = len(r) / ANN
    cagr = nav.iloc[-1] ** (1 / yrs) - 1
    vol = r.std() * np.sqrt(ANN)
    ex = r - rf
    down = np.sqrt((np.minimum(ex, 0) ** 2).mean()) * np.sqrt(ANN)
    mdd = dd(nav).min()
    m = (1 + r).resample("ME").prod() - 1
    var95 = r.quantile(0.05)
    beta = np.cov(r, bench)[0, 1] / bench.var()
    up, dn = bench > 0, bench < 0
    return {
        "Total return": nav.iloc[-1] - 1, "CAGR": cagr, "Volatility": vol,
        "Sharpe (vs T-bill)": ex.mean() * ANN / vol, "Sortino": ex.mean() * ANN / down,
        "Max drawdown": mdd, "Calmar": cagr / -mdd,
        "Worst day": r.min(), "Best day": r.max(),
        "Worst month": m.min(), "% positive months": (m > 0).mean(),
        "Daily VaR 95%": var95, "Daily CVaR 95%": r[r <= var95].mean(),
        "Skew (daily)": r.skew(), "Excess kurtosis": r.kurt(),
        "Beta to SPX": beta, "Corr to SPX": r.corr(bench),
        "Up capture": r[up].mean() / bench[up].mean(),
        "Down capture": r[dn].mean() / bench[dn].mean(),
    }


PCT = {"Total return", "CAGR", "Volatility", "Max drawdown", "Worst day", "Best day",
       "Worst month", "% positive months", "Daily VaR 95%", "Daily CVaR 95%"}


def fmt(k, v):
    return f"{v:.1%}" if k in PCT else f"{v:.2f}"


def md_table(df, f=lambda k, v: v):
    cols = list(df.columns)
    lines = ["| | " + " | ".join(map(str, cols)) + " |", "|---|" + "---:|" * len(cols)]
    for k, row in df.iterrows():
        lines.append(f"| {k} | " + " | ".join(f(k, v) for v in row) + " |")
    return "\n".join(lines)


def monthly_table(r):
    """Year x month return grid with a full-year column."""
    m = (1 + r).resample("ME").prod() - 1
    g = m.groupby([m.index.year, m.index.month]).first().unstack()
    g.columns = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][:len(g.columns)]
    g["Year"] = (1 + r).groupby(r.index.year).prod() - 1
    return g.apply(lambda c: c.map(lambda v: "" if pd.isna(v) else f"{v:.1%}".replace("-0.0%", "0.0%")))


def episodes(nav, thresh=-0.08):
    """Peak-to-trough windows of nav with depth beyond thresh."""
    d, out, start = dd(nav), [], None
    for t, v in d.items():
        if v < 0 and start is None:
            start = nav.loc[:t].idxmax()
        if v == 0 and start is not None:
            seg = d.loc[start:t]
            if seg.min() <= thresh:
                out.append((start, seg.idxmin()))
            start = None
    if start is not None and d.loc[start:].min() <= thresh:
        out.append((start, d.loc[start:].idxmin()))
    return out


# ---------------------------------------------------------------- charts
def end_labels(ax, series, fmt_fn, min_gap=12):
    """Direct labels at line ends, nudged apart (in points) when they collide."""
    ys = sorted((s.iloc[-1], n) for n, s in series.items())
    pix = [ax.transData.transform((0, y))[1] * 72 / ax.figure.dpi for y, _ in ys]
    off, last = [], -1e9
    for p in pix:
        q = max(p, last + min_gap)
        off.append(q - p); last = q
    for (y, n), o in zip(ys, off):
        ax.annotate(f"{n}  {fmt_fn(y)}", (series[n].index[-1], y), xytext=(6, o),
                    textcoords="offset points", va="center", fontsize=9, color=INK)


def charts(navs, r, df):
    # 1. growth of 100
    fig, ax = plt.subplots(figsize=(10, 5))
    for n, s in navs.items():
        ax.plot(s.index, 100 * s, color=COL[n], lw=2, label=n)
    ax.set_yscale("log")
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v, _: f"{v:.0f}"))
    ax.yaxis.set_minor_formatter(mt.NullFormatter())
    ax.set_yticks([75, 100, 150, 200, 300, 400])
    end_labels(ax, {n: 100 * s for n, s in navs.items()}, lambda v: f"{v:.0f}")
    ax.legend(frameon=False, loc="upper left", ncol=3)
    ax.set_title(f"Growth of 100 (log scale): S&P 500 TR, CIEQPU, {LABEL} monthly rebalanced")
    ax.margins(x=0.01)
    fig.savefig(OUT / "pnl.png"); plt.close(fig)

    # 2. drawdowns - small multiples, shared axis
    fig, axs = plt.subplots(3, 1, figsize=(10, 6.5), sharex=True, sharey=True)
    for ax, (n, s) in zip(axs, navs.items()):
        d = dd(s)
        ax.fill_between(d.index, d, 0, color=COL[n], alpha=0.25, lw=0)
        ax.plot(d.index, d, color=COL[n], lw=1.2)
        ax.yaxis.set_major_formatter(mt.PercentFormatter(1, decimals=0))
        ax.set_title(f"{n}  -  max drawdown {d.min():.1%} ({d.idxmin():%b %Y})",
                     fontsize=10, fontweight="normal")
        ax.margins(x=0.01)
    fig.suptitle("Drawdown from peak", x=0.125, ha="left", fontweight="bold")
    fig.tight_layout()
    fig.savefig(OUT / "drawdown.png"); plt.close(fig)

    # 3. calendar-year returns
    yr = pd.DataFrame({n: (1 + r[n]).resample("YE").prod() - 1 for n in navs})
    yr.index = yr.index.year
    fig, ax = plt.subplots(figsize=(10, 4.5))
    x, w = np.arange(len(yr)), 0.26
    for i, n in enumerate(yr.columns):
        b = ax.bar(x + (i - 1) * w, yr[n], w * 0.92, color=COL[n], label=n)
        for rect, v in zip(b, yr[n]):
            ax.annotate(f"{v:.0%}", (rect.get_x() + rect.get_width() / 2, v),
                        xytext=(0, 3 if v >= 0 else -10), textcoords="offset points",
                        ha="center", fontsize=7.5, color=INK2)
    ax.axhline(0, color=INK2, lw=0.8)
    ax.set_xticks(x, [f"{y}" + (" YTD" if y == yr.index[-1] else "") for y in yr.index])
    ax.yaxis.set_major_formatter(mt.PercentFormatter(1, decimals=0))
    ax.grid(axis="x", visible=False)
    ax.legend(frameon=False, ncol=3, loc="upper right")
    ax.set_title("Calendar-year returns")
    fig.savefig(OUT / "annual_returns.png"); plt.close(fig)

    # 4. convexity scatter: weekly CIEQPU vs SPX
    wk = pd.DataFrame({n: (1 + r[n]).resample("W").prod() - 1 for n in ["SPX TR", "CIEQPU"]}).dropna()
    fig, ax = plt.subplots(figsize=(7, 5.5))
    ax.scatter(wk["SPX TR"], wk["CIEQPU"], s=22, color=COL["CIEQPU"], alpha=0.55,
               edgecolor="white", lw=0.6)
    xs = np.linspace(wk["SPX TR"].min(), wk["SPX TR"].max(), 100)
    ax.plot(xs, np.polyval(np.polyfit(wk["SPX TR"], wk["CIEQPU"], 2), xs), color=INK, lw=1.5,
            label="quadratic fit")
    ax.axhline(0, color=INK2, lw=0.6); ax.axvline(0, color=INK2, lw=0.6)
    ax.xaxis.set_major_formatter(mt.PercentFormatter(1, decimals=0))
    ax.yaxis.set_major_formatter(mt.PercentFormatter(1, decimals=0))
    ax.set_xlabel("S&P 500 TR weekly return"); ax.set_ylabel("CIEQPU weekly return")
    ax.legend(frameon=False)
    ax.set_title("CIEQPU vs S&P 500, weekly returns: convex in sell-offs")
    fig.savefig(OUT / "convexity.png"); plt.close(fig)

    # 5. rolling 6m correlation
    rc = r["CIEQPU"].rolling(126).corr(r["SPX TR"])
    fig, ax = plt.subplots(figsize=(10, 3.8))
    ax.plot(rc.index, rc, color=COL["CIEQPU"], lw=2)
    ax.axhline(0, color=INK2, lw=0.8)
    ax.set_title("Rolling 6-month correlation of daily returns: CIEQPU vs S&P 500 TR")
    ax.margins(x=0.01)
    fig.savefig(OUT / "rolling_corr.png"); plt.close(fig)
    return yr


# ---------------------------------------------------------------- main
def main():
    if "--download" in sys.argv:
        download_market()
    df = load()
    px = df[["SP500TR", "CIEQPU"]]
    r2 = px.pct_change().dropna()
    rf = (df["IRX"] / 100 / ANN).reindex(r2.index)
    spx, cq = r2["SP500TR"], r2["CIEQPU"]

    scen = sys.argv[sys.argv.index("--cost") + 1] if "--cost" in sys.argv else "average"
    reb = lambda w, f="M", c=scen, **k: rebalanced(r2, w, f, c, **k)

    # all three series are net of costs: single assets are buy-and-hold with running fees
    base, info = reb(PAIR, detail=True)
    r = pd.DataFrame({"SPX TR": reb([1, 0], None), "CIEQPU": reb([0, 1], None), LABEL: base})
    spx_n, cq_n = r["SPX TR"], r["CIEQPU"]
    navs = {n: (1 + r[n]).cumprod() for n in r}
    yr = charts(navs, r, df)

    variants = pd.DataFrame({
        f"{LABEL} daily rebal": reb(PAIR, "D"),
        f"{LABEL} quarterly rebal": reb(PAIR, "Q"),
        f"{LABEL} buy & hold": reb(PAIR, None),
    })
    S = pd.DataFrame({n: stats(r[n], rf, spx_n) for n in r})
    V = pd.DataFrame({n: stats(variants[n], rf, spx_n) for n in variants})

    post = r.loc["2021":]
    X = pd.DataFrame({n: stats(post[n], rf.loc["2021":], post["SPX TR"]) for n in r})

    # cost sensitivity of the pair
    keys = ["CAGR", "Volatility", "Sharpe (vs T-bill)", "Max drawdown"]
    C = {}
    for c in COSTS:
        rr, inf = reb(PAIR, "M", c, detail=True)
        s = stats(rr, rf, spx)
        C[c] = {**{k: fmt(k, s[k]) for k in keys},
                "Turnover / yr (two-way)": f"{inf['turnover']:.0%}",
                "Running fees / yr": f"{inf['running fees']:.2%}",
                "Trading cost / yr": f"{inf['trading cost']:.3%}"}
    C = pd.DataFrame(C)
    A = pd.DataFrame({c: {"SPX running fee / yr": f"{v['fee'][0]:.2%}",
                          "SPX cost per trade": f"{v['tc'][0] * 1e4:.0f} bp",
                          "CIEQPU (embedded in index)": "0"}
                      for c, v in COSTS.items() if c != "none"})

    # weight sweep
    rows = {}
    for w in np.arange(0, 1.01, 0.1):
        s = stats(reb([1 - w, w]), rf, spx_n)
        rows[f"{w:.0%}"] = {k: s[k] for k in ["CAGR", "Volatility", "Sharpe (vs T-bill)",
                                             "Max drawdown", "Calmar", "Beta to SPX"]}
    W = pd.DataFrame(rows)

    # stress episodes on SPX
    ep = []
    for a, b in episodes(navs["SPX TR"]):
        row = {"Window": f"{a:%Y-%m-%d} to {b:%Y-%m-%d}"}
        for n in r:
            row[n] = f"{navs[n].loc[b] / navs[n].loc[a] - 1:.1%}"
        ep.append(row)
    E = pd.DataFrame(ep).set_index("Window")

    # conditional behaviour by SPX daily-return bucket
    bins = [-1, -0.03, -0.02, -0.01, 0, 0.01, 0.02, 1]
    lab = ["< -3%", "-3..-2%", "-2..-1%", "-1..0%", "0..1%", "1..2%", "> 2%"]
    g = r.groupby(pd.cut(spx, bins, labels=lab), observed=True)
    B = g.mean().assign(days=g.size())
    B = B.apply(lambda c: c.map(lambda v: f"{v:.2%}") if c.name != "days" else c.astype(str))

    out = [
        f"Sample: {r.index[0]:%Y-%m-%d} to {r.index[-1]:%Y-%m-%d} ({len(r)} trading days). "
        f"All series net of costs (scenario: {scen}). {LABEL} = {PAIR[0]:.0%} S&P 500 TR / {PAIR[1]:.0%} CIEQPU, monthly rebalanced.",
        "\n## Cost assumptions\n", md_table(A),
        f"\n## {LABEL} monthly rebalanced under each cost scenario\n", md_table(C),
        "\n## Risk statistics\n", md_table(S, fmt),
        "\n## Calendar-year returns\n", md_table(yr, lambda k, v: f"{v:.1%}"),
        *[x for n in [LABEL, "SPX TR", "CIEQPU"]
          for x in (f"\n## Monthly returns: {n}\n", md_table(monthly_table(r[n])))],
        "\n## S&P 500 drawdown episodes (> 8%), peak to trough\n", md_table(E),
        "\n## Average daily return by S&P 500 daily-return bucket\n", md_table(B),
        "\n## Hedge weight sweep (CIEQPU weight, rest in SPX TR, monthly rebalanced)\n",
        md_table(W.T.apply(lambda c: c.map(lambda v: f"{v:.1%}" if c.name in PCT else f"{v:.2f}"))),
        "\n## Robustness: same statistics from 2021-01-01 (excludes the 2020 COVID crash)\n", md_table(X, fmt),
        "\n## Variants\n", md_table(V, fmt),
    ]
    (OUT / "stats.md").write_text("\n".join(out) + "\n")
    hist = pd.DataFrame({f"{n} NAV": 100 * s for n, s in navs.items()}).join(r.add_suffix(" ret"))
    hist.index.name = "date"
    hist.round(6).to_csv(OUT / "history.csv")
    print("\n".join(out))


if __name__ == "__main__":
    main()
