# SPX hedged by dispersion (50% S&P 500 TR + 50% Citi CIEQPU)

Backtest of a portfolio that holds the S&P 500 and hedges it with Citi's put-spread dispersion index CIEQPU.

- Sample: 2020-01-02 to 2026-12-10, daily closes (1,745 days).
- 50/50 portfolio, **rebalanced monthly** to target on the first trading day of each month.
- **Costs:** Citi's costs are already embedded in the CIEQPU index level, so nothing further is charged on that leg. The S&P 500 leg carries average holding and dealing costs (assumptions below). All figures are net.
- S&P 500 leg is the total-return index (`^SP500TR`). Sharpe/Sortino are measured against the 13-week T-bill.

Run `python backtest.py` (add `--download` to refresh market data, `--cost none|low|average|high` to change the cost scenario). Outputs land in `results/`: charts, `stats.md` (all tables), `history.csv` (daily NAVs and returns).

## Result in one paragraph

After costs, the 50/50 mix returned **16.4% a year at 11.7% volatility (Sharpe 1.11) with a maximum drawdown of -10.7%**, against 13.4% a year, 20.3% volatility (Sharpe 0.58) and -33.8% for the S&P 500 alone. Costs are negligible at about 0.03% a year, because the dispersion leg is already net and monthly rebalancing trades little. The gain comes from CIEQPU behaving like a tail hedge that pays for itself over the cycle: it is negatively correlated with the S&P 500 (-0.36 daily, -0.65 on days the S&P falls more than 1%) and gained 82% during the COVID crash. That one episode matters a lot: starting from 2021 the mix earns less than the S&P 500 (10.8% vs 12.7% a year) but still with roughly half the volatility and a third of the drawdown (-8.9% vs -24.5%), so Sharpe stays ahead at 0.79 vs 0.60.

![PnL](results/pnl.png)

## Trading costs

The CIEQPU index level is published net of Citi's costs (option dealing, hedging and index fees), so no additional fee or dealing cost is applied to that leg. Only the S&P 500 leg is charged, at typical market levels; the "average" column is what every number in this report uses.

| | Low | **Average** | High |
|---|---:|---:|---:|
| S&P 500 leg: running cost per year (ETF fee / futures carry) | 0.03% | **0.07%** | 0.15% |
| S&P 500 leg: cost per trade (of notional traded) | 1 bp | **2 bp** | 5 bp |
| CIEQPU leg: additional cost | none | **none** | none |

Trading cost is charged on the S&P 500 notional bought or sold at inception and at each monthly rebalance; the running cost accrues daily.

### Effect on the 50/50 monthly-rebalanced portfolio

| | No costs | Low | **Average** | High |
|---|---:|---:|---:|---:|
| CAGR | 16.4% | 16.4% | **16.4%** | 16.3% |
| Volatility | 11.7% | 11.7% | **11.7%** | 11.7% |
| Sharpe (vs T-bill) | 1.11 | 1.11 | **1.11** | 1.10 |
| Max drawdown | -10.7% | -10.7% | **-10.7%** | -10.7% |
| Turnover per year (buys + sells) | 35% | 35% | **35%** | 35% |
| Running cost per year | 0.00% | 0.01% | **0.03%** | 0.07% |
| Rebalancing cost per year | 0.000% | 0.002% | **0.005%** | 0.012% |

Monthly rebalancing trades only about 35% of the portfolio a year, half of it in the S&P 500 leg, so dealing costs are a rounding error. Total cost drag is about 0.04% a year in the average case and under 0.1% in the high case.

## Risk statistics (net of costs)

| | SPX TR | CIEQPU | 50/50 |
|---|---:|---:|---:|
| Total return | 138.5% | 184.6% | 185.8% |
| CAGR | 13.4% | 16.3% | 16.4% |
| Volatility | 20.3% | 20.4% | 11.7% |
| Sharpe (vs T-bill) | 0.58 | 0.70 | 1.11 |
| Sortino | 0.81 | 1.30 | 1.77 |
| Max drawdown | -33.8% | -22.4% | -10.7% |
| Calmar | 0.40 | 0.73 | 1.53 |
| Worst day | -12.0% | -9.9% | -4.6% |
| Worst month | -12.4% | -7.4% | -5.1% |
| % positive months | 60.7% | 53.6% | 70.2% |
| Daily VaR 95% | -1.8% | -1.4% | -1.0% |
| Daily CVaR 95% | -3.0% | -2.3% | -1.6% |
| Skew (daily) | -0.31 | 4.15 | 1.54 |
| Beta to SPX | 1.00 | -0.36 | 0.27 |
| Corr to SPX | 1.00 | -0.36 | 0.47 |
| Up capture | 1.00 | -0.14 | 0.42 |
| Down capture | 1.00 | -0.33 | 0.32 |

![Drawdown](results/drawdown.png)

### Calendar years

| | SPX TR | CIEQPU | 50/50 |
|---|---:|---:|---:|
| 2020 | 17.3% | 85.6% | 55.6% |
| 2021 | 28.6% | 5.2% | 16.7% |
| 2022 | -18.2% | 34.1% | 5.9% |
| 2023 | 26.2% | -11.8% | 6.3% |
| 2024 | 24.9% | -6.8% | 8.3% |
| 2025 | 17.8% | 12.7% | 15.9% |
| 2026 YTD | 4.0% | 17.3% | 11.4% |

![Annual returns](results/annual_returns.png)

The 50/50 mix had no losing calendar year. The price is 2023-24: CIEQPU lost about 18% over two years of calm, rising markets, so the mix made 6-8% a year while the S&P made 25%.

### Monthly returns

Net of costs. January 2020 starts on the 3rd and December 2026 runs to the 10th.

**50/50 portfolio (monthly rebalanced)**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | **Year** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.8% | 2.9% | 22.2% | 4.6% | 2.3% | 2.9% | 3.4% | 5.7% | -3.1% | -0.6% | 5.4% | 2.0% | 55.6% |
| 2021 | 0.0% | 2.3% | 1.6% | 1.6% | 0.6% | 2.4% | 0.6% | 2.3% | -1.6% | 2.9% | 0.8% | 2.0% | 16.7% |
| 2022 | -3.6% | 2.5% | 3.5% | 1.4% | 1.8% | -5.1% | 3.0% | -1.2% | -4.6% | 5.5% | 6.5% | -3.1% | 5.9% |
| 2023 | 0.1% | -0.6% | 1.0% | 2.5% | 0.5% | 1.6% | 1.4% | 0.2% | -3.1% | -0.3% | 1.4% | 1.6% | 6.3% |
| 2024 | -0.2% | 2.0% | 1.3% | -1.5% | 1.8% | 2.1% | 1.2% | -0.3% | 0.3% | -0.5% | 1.8% | -0.1% | 8.3% |
| 2025 | 2.1% | -0.2% | -3.2% | 8.2% | 3.0% | 0.7% | -0.4% | 1.6% | 2.2% | 1.9% | -0.7% | 0.1% | 15.9% |
| 2026 | 1.8% | 2.3% | -4.5% | 2.8% | 2.1% | 0.7% | 2.9% | -2.3% | -0.3% | 2.1% | 3.0% | 0.6% | 11.4% |

**S&P 500 TR**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | **Year** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.9% | -8.2% | -12.4% | 12.8% | 4.8% | 2.0% | 5.6% | 7.2% | -3.8% | -2.7% | 10.9% | 3.8% | 17.3% |
| 2021 | -1.0% | 2.8% | 4.4% | 5.3% | 0.7% | 2.3% | 2.4% | 3.0% | -4.7% | 7.0% | -0.7% | 4.5% | 28.6% |
| 2022 | -5.2% | -3.0% | 3.7% | -8.7% | 0.2% | -8.3% | 9.2% | -4.1% | -9.2% | 8.1% | 5.6% | -5.8% | -18.2% |
| 2023 | 6.3% | -2.4% | 3.7% | 1.6% | 0.4% | 6.6% | 3.2% | -1.6% | -4.8% | -2.1% | 9.1% | 4.5% | 26.2% |
| 2024 | 1.7% | 5.3% | 3.2% | -4.1% | 5.0% | 3.6% | 1.2% | 2.4% | 2.1% | -0.9% | 5.9% | -2.4% | 24.9% |
| 2025 | 2.8% | -1.3% | -5.6% | -0.7% | 6.3% | 5.1% | 2.2% | 2.0% | 3.6% | 2.3% | 0.2% | 0.1% | 17.8% |
| 2026 | 1.4% | -0.8% | -5.0% | 10.5% | 5.3% | -1.0% | -0.1% | 2.7% | -0.4% | -0.9% | -3.0% | -4.0% | 4.0% |

**CIEQPU**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | **Year** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.7% | 14.0% | 56.8% | -3.5% | -0.2% | 3.9% | 1.2% | 4.2% | -2.5% | 1.5% | -0.1% | 0.2% | 85.6% |
| 2021 | 1.0% | 1.8% | -1.2% | -2.2% | 0.5% | 2.6% | -1.1% | 1.6% | 1.5% | -1.2% | 2.3% | -0.5% | 5.2% |
| 2022 | -1.9% | 7.9% | 3.4% | 11.5% | 3.4% | -1.9% | -3.2% | 1.7% | 0.0% | 3.0% | 7.4% | -0.5% | 34.1% |
| 2023 | -6.2% | 1.2% | -1.6% | 3.5% | 0.6% | -3.4% | -0.4% | 2.0% | -1.5% | 1.6% | -6.3% | -1.4% | -11.8% |
| 2024 | -2.0% | -1.4% | -0.6% | 1.1% | -1.3% | 0.6% | 1.2% | -3.0% | -1.4% | 0.0% | -2.2% | 2.1% | -6.8% |
| 2025 | 1.3% | 0.9% | -0.8% | 17.1% | -0.3% | -3.6% | -3.1% | 1.3% | 0.7% | 1.4% | -1.6% | 0.1% | 12.7% |
| 2026 | 2.1% | 5.3% | -3.9% | -4.8% | -1.1% | 2.4% | 5.9% | -7.4% | -0.3% | 5.0% | 9.0% | 5.3% | 17.3% |

The mix was positive in 59 of 84 months (70%), with a worst month of -5.1% (June 2022) and a best of +22.2% (March 2020).

### S&P 500 sell-offs deeper than 8% (peak to trough)

| Window | SPX TR | CIEQPU | 50/50 |
|---|---:|---:|---:|
| 2020-02-19 to 2020-03-23 | -33.8% | 81.8% | 18.1% |
| 2020-09-02 to 2020-09-23 | -9.5% | -1.5% | -5.5% |
| 2022-01-03 to 2022-10-12 | -24.5% | 21.0% | -3.4% |
| 2024-07-16 to 2024-08-05 | -8.5% | 2.0% | -3.3% |
| 2025-02-19 to 2025-04-08 | -18.8% | 18.5% | -0.9% |
| 2026-01-27 to 2026-03-30 | -8.9% | 2.0% | -3.6% |
| 2026-10-06 to 2026-11-20 | -11.5% | 16.4% | 1.9% |

CIEQPU was up in six of seven sell-offs. The hedge is strong in sharp, large moves and weak in shallow or short ones (roughly flat in the three 8-9% corrections).

### The hedge is convex

| S&P 500 daily move | days | CIEQPU avg | 50/50 avg |
|---|---:|---:|---:|
| below -3% | 29 | +4.09% | +0.05% |
| -3% to -2% | 42 | +0.41% | -1.01% |
| -2% to -1% | 163 | +0.18% | -0.60% |
| -1% to 0% | 565 | +0.11% | -0.14% |
| 0% to 1% | 664 | -0.02% | +0.20% |
| 1% to 2% | 223 | -0.25% | +0.55% |
| above 2% | 58 | -0.61% | +1.21% |

On the 29 worst S&P days CIEQPU fully offset the equity loss; on ordinary down days it offsets only a small part. It costs about 0.6% on the best S&P days.

![Convexity](results/convexity.png)

### How much hedge?

| CIEQPU weight | CAGR | Vol | Sharpe | Max DD | Beta to SPX |
|---|---:|---:|---:|---:|---:|
| 0% | 13.4% | 20.3% | 0.58 | -33.8% | 1.00 |
| 20% | 15.0% | 14.8% | 0.82 | -16.5% | 0.69 |
| 30% | 15.6% | 12.9% | 0.96 | -12.6% | 0.55 |
| 40% | 16.1% | 11.9% | 1.07 | -10.2% | 0.41 |
| **50%** | **16.4%** | **11.7%** | **1.11** | **-10.7%** | **0.27** |
| 60% | 16.6% | 12.5% | 1.06 | -11.2% | 0.14 |
| 70% | 16.7% | 13.9% | 0.97 | -12.1% | 0.01 |

50/50 is close to the in-sample minimum-variance and maximum-Sharpe point; 40-50% is a flat optimum. Rebalancing frequency barely matters (daily, monthly and quarterly all give Sharpe 1.11-1.13), but never rebalancing lowers Sharpe to 0.98: part of the return is the rebalancing gain from selling CIEQPU after a spike and buying equities low.

If CIEQPU is an excess-return index traded on swap (see caveats), it can be run as an overlay instead: 100% S&P 500 + 50% CIEQPU notional gave 23.8% a year, 19.1% volatility, Sharpe 1.06, max drawdown -16.9% - S&P-like volatility with roughly half the drawdown.

## Market-neutral weights

A 50/50 split is not market-neutral. In ordinary markets it is net long (beta to the S&P 500 of about +0.3), and in sell-offs it is flat to positive. That is the profile of a defensive equity holding: it keeps roughly 40% of the upside and little of the downside. To make the pair neutral, the S&P 500 weight has to come down to **about 30%, with 70% in CIEQPU**. Run `python neutral.py` to reproduce (`results/neutral.md`).

### Why there is no single neutral weight

CIEQPU's sensitivity to the S&P 500 is not constant. It is small on ordinary days and very large in sell-offs, so the neutral weight depends on what you want to be neutral to.

| How CIEQPU's beta is measured | CIEQPU beta to S&P 500 | S&P 500 weight that makes the pair neutral |
|---|---:|---:|
| Daily returns, 2020-26 | -0.36 | 27% |
| Monthly returns, 2020-26 | -0.69 | 41% |
| Daily returns, 2021-26 | -0.29 | 23% |
| Monthly returns, 2021-26 | -0.33 | 25% |
| Ordinary days only (S&P move under 2%) | -0.17 | 15% |
| Sell-off days only (S&P below -2%) | -1.63 | 62% |
| Rally days only (S&P above +2%) | +0.21 | none |

![Neutral weights](results/neutral_beta.png)

Most measures put the neutral point between 23% and 41% S&P 500. 50/50 is neutral only to sell-off days, which is why it behaves defensively.

### What each split looks like

Monthly rebalanced, net of costs. Weights are S&P 500 / CIEQPU.

| Split | Beta, daily | Beta, monthly | Beta, daily 2021-26 | Avg month when S&P up | Avg month when S&P down | Sharpe | Sharpe 2021-26 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 60&nbsp;/&nbsp;40 | +0.41 | +0.32 | +0.47 | +2.4% | -0.4% | 1.07 | 0.80 |
| 50&nbsp;/&nbsp;50 | +0.27 | +0.16 | +0.34 | +1.9% | +0.4% | 1.11 | 0.79 |
| 40&nbsp;/&nbsp;60 | +0.14 | -0.01 | +0.21 | +1.5% | +1.2% | 1.06 | 0.72 |
| 35&nbsp;/&nbsp;65 | +0.08 | -0.10 | +0.15 | +1.2% | +1.6% | 1.02 | 0.67 |
| **30&nbsp;/&nbsp;70** | **+0.01** | **-0.18** | **+0.09** | **+1.0%** | **+1.9%** | **0.97** | **0.62** |
| 25&nbsp;/&nbsp;75 | -0.05 | -0.27 | +0.02 | +0.8% | +2.3% | 0.92 | 0.56 |
| 20&nbsp;/&nbsp;80 | -0.11 | -0.35 | -0.04 | +0.5% | +2.7% | 0.87 | 0.51 |

| Split | COVID crash 2020 | 2022 bear market | Spring 2025 | CAGR | Volatility | Max drawdown | CAGR 2021-26 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 60&nbsp;/&nbsp;40 | +6.8% | -7.9% | -4.6% | 16.1% | 11.9% | -10.2% | 11.3% |
| 50&nbsp;/&nbsp;50 | +18.1% | -3.4% | -0.9% | 16.4% | 11.7% | -10.7% | 10.8% |
| 40&nbsp;/&nbsp;60 | +29.9% | +1.2% | +2.9% | 16.6% | 12.5% | -11.2% | 10.3% |
| 35&nbsp;/&nbsp;65 | +35.9% | +3.6% | +4.8% | 16.7% | 13.1% | -11.6% | 10.0% |
| **30&nbsp;/&nbsp;70** | **+42.1%** | **+6.0%** | **+6.7%** | **16.7%** | **13.9%** | **-12.1%** | **9.7%** |
| 25&nbsp;/&nbsp;75 | +48.4% | +8.4% | +8.6% | 16.7% | 14.8% | -12.7% | 9.3% |
| 20&nbsp;/&nbsp;80 | +54.8% | +10.9% | +10.6% | 16.7% | 15.8% | -13.3% | 9.0% |

![50/50 vs 30/70](results/neutral_pnl.png)

- **30 / 70 is the closest to market-neutral on average**: daily beta of +0.01 over the full sample and +0.09 since 2021, and it earns about the same in months when the S&P rises (+1.0%) as when it falls (+1.9%).
- **40 / 60 is neutral on monthly returns over the full sample**, but that is driven by 2020; since 2021 it still carries a beta of +0.2.
- **Neutral on average is not neutral in a crash.** Because CIEQPU's beta jumps in sell-offs, a 30/70 pair turns into a long-crash position: +42% in the COVID crash against +18% for 50/50. It gives up some return in strong rallies in exchange.
- **The cost of neutrality is efficiency.** 50/50 is close to the best Sharpe ratio (1.11, or 0.79 since 2021); 30/70 drops to 0.97 and 0.62. With less equity, more of the return has to come from CIEQPU's own performance, which since 2021 has been modest.

### The same choice inside the bond portfolio (16% sleeve vs 100% GPWB 1-3Y)

| | 8% + 8% (50/50) | 5.6% + 10.4% (35/65) | 4.8% + 11.2% (30/70) |
|---|---:|---:|---:|
| Alpha: history repeats (2020-26) | +1.67% | +1.74% | +1.76% |
| Alpha: ex-COVID history (2021-26) | +0.87% | +0.75% | +0.71% |
| Alpha: conservative (equities +4%, CIEQPU earns cash) | +0.16% | +0.06% | +0.03% |
| Alpha: bad (equities earn cash, CIEQPU bleeds as 2023-24) | -1.26% | -1.59% | -1.70% |
| Tracking error (2021-26) | 1.28% | 1.35% | 1.42% |
| Correlation of monthly alpha with S&P 500, 2020-26 | +0.22 | -0.11 | -0.19 |
| Same, 2021-26 | +0.61 | +0.23 | +0.11 |
| Alpha in March 2020 | +3.53% | +5.19% | +5.74% |
| Worst month vs index | -0.84% | -0.75% | -0.75% |

Moving the sleeve from 8% + 8% to about 5% + 11% cuts the link between alpha and the equity market from a correlation of +0.6 to +0.1 (since 2021). The price is a lower expected alpha in normal conditions (+0.03% to +0.7% a year instead of +0.2% to +0.9%), because the equity premium was the more dependable source, and a larger loss if CIEQPU has another stretch like 2023-24.

## 8% S&P 500 + 8% CIEQPU inside a Polish 1-3Y bond portfolio: alpha vs 100% GPWB 1-3Y

The portfolio is 84% Polish front-end government bonds + 8% S&P 500 + 8% CIEQPU, reset to those weights monthly. **Alpha is the portfolio's return minus the return of holding 100% of the benchmark index, GPWB 1-3Y (`GPWB-B1Y3Y`).** The 84% is assumed to track the index, so alpha comes from the two 8% legs, each of which replaces 8% of index bonds. Run `python alpha_overlay.py` to reproduce (`results/alpha.md`).

```
alpha = 8% x [ (S&P 500 - USD cash) - (index yield - PLN cash) ]     <- equity leg
      + 8% x [ (CIEQPU  - USD cash) - (index yield - PLN cash) ]     <- dispersion leg
```

Both legs are FX-hedged into PLN, so each earns PLN cash plus its USD return over USD cash; the bonds it replaces would have earned PLN cash plus the index's premium over cash. Inputs: index yield 4.92% and modified duration 2.02 (GPW Benchmark statistics, 28 Oct 2026); PLN 3M WIBOR 3.89% (6 Nov 2026). Each leg therefore has to beat cash by 1.03% a year to add alpha. Both legs are net of costs as in the sections above.

### Expected alpha: what each 8% brings

| Scenario | S&P 500 over cash | CIEQPU over cash | Alpha from 8% S&P 500 | Alpha from 8% CIEQPU | **Total alpha** | Portfolio return |
|---|---:|---:|---:|---:|---:|---:|
| History repeats (2020-26) | 10.1% | 12.9% | +0.72% | +0.95% | **+1.67%** | 6.59% |
| Ex-COVID history (2021-26) | 9.0% | 3.9% | +0.63% | +0.23% | **+0.87%** | 5.79% |
| Conservative: equities +4% over cash, CIEQPU earns cash | 4.0% | 0.0% | +0.24% | -0.08% | **+0.16%** | 5.08% |
| Bad: equities earn cash, CIEQPU bleeds as in 2023-24 | 0.0% | -13.7% | -0.08% | -1.18% | **-1.26%** | 3.66% |

Portfolio return = index yield of 4.92% + total alpha. A reasonable planning range is **+0.2% to +0.9% a year over the index, with about 1.3% tracking error**. In normal conditions the equity leg supplies most of the expected alpha (about +0.2% to +0.6% a year); the CIEQPU leg is expected to add little on average and earns its place by paying in equity sell-offs, which is what keeps the total positive in years like 2022.

### Alpha by year

Yearly figures are the sum of the monthly alphas, so the two legs add up to the total.

| Year | S&P 500 (8%) | CIEQPU (8%) | Total alpha |
|---|---:|---:|---:|
| 2020 | +1.43% | +5.87% | +7.30% |
| 2021 | +1.99% | +0.33% | +2.32% |
| 2022 | -1.64% | +2.22% | +0.58% |
| 2023 | +1.47% | -1.43% | +0.04% |
| 2024 | +1.35% | -1.02% | +0.33% |
| 2025 | +0.96% | +0.67% | +1.62% |
| 2026 YTD | +0.03% | +1.03% | +1.05% |
| **Average per year** | +0.80% | +1.09% | +1.89% |

![Alpha by year](results/alpha_by_year.png)

The total was ahead of the index in every calendar year because the legs take turns: CIEQPU carried 2020 and 2022, the S&P 500 carried 2021, 2023 and 2024. Over the full sample the equity leg brought about +0.8% a year and the CIEQPU leg about +1.1%; excluding 2020 it is +0.7% and +0.3%.

![Cumulative alpha](results/alpha_cumulative.png)

### Monthly alpha

In % of the whole portfolio, versus 100% index. The Year column is the sum of the months.

**Total alpha (8% S&P 500 + 8% CIEQPU)**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.16 | +0.43 | +3.53 | +0.73 | +0.35 | +0.45 | +0.53 | +0.90 | -0.52 | -0.11 | +0.86 | +0.31 | +7.30 |
| 2021 | -0.02 | +0.35 | +0.24 | +0.24 | +0.08 | +0.38 | +0.09 | +0.35 | -0.27 | +0.45 | +0.12 | +0.31 | +2.32 |
| 2022 | -0.58 | +0.38 | +0.55 | +0.20 | +0.26 | -0.84 | +0.44 | -0.24 | -0.79 | +0.82 | +0.97 | -0.57 | +0.58 |
| 2023 | -0.06 | -0.17 | +0.08 | +0.33 | 0.00 | +0.17 | +0.15 | -0.06 | -0.58 | -0.13 | +0.14 | +0.17 | +0.04 |
| 2024 | -0.11 | +0.23 | +0.13 | -0.32 | +0.21 | +0.26 | +0.10 | -0.13 | -0.02 | -0.16 | +0.22 | -0.09 | +0.33 |
| 2025 | +0.26 | -0.10 | -0.59 | +1.24 | +0.41 | +0.05 | -0.14 | +0.19 | +0.28 | +0.23 | -0.17 | -0.05 | +1.62 |
| 2026 | +0.22 | +0.30 | -0.77 | +0.39 | +0.27 | +0.05 | +0.40 | -0.43 | -0.12 | +0.26 | +0.41 | +0.07 | +1.05 |

**From the 8% S&P 500 leg**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.09 | -0.67 | -1.00 | +1.02 | +0.37 | +0.15 | +0.44 | +0.57 | -0.31 | -0.22 | +0.87 | +0.30 | +1.43 |
| 2021 | -0.09 | +0.21 | +0.34 | +0.42 | +0.05 | +0.18 | +0.18 | +0.24 | -0.38 | +0.55 | -0.06 | +0.35 | +1.99 |
| 2022 | -0.42 | -0.25 | +0.29 | -0.71 | 0.00 | -0.68 | +0.72 | -0.35 | -0.76 | +0.61 | +0.41 | -0.49 | -1.64 |
| 2023 | +0.47 | -0.23 | +0.25 | +0.09 | -0.01 | +0.48 | +0.22 | -0.17 | -0.42 | -0.21 | +0.69 | +0.32 | +1.47 |
| 2024 | +0.09 | +0.39 | +0.22 | -0.37 | +0.35 | +0.25 | +0.05 | +0.15 | +0.13 | -0.11 | +0.43 | -0.23 | +1.35 |
| 2025 | +0.19 | -0.14 | -0.48 | -0.09 | +0.47 | +0.37 | +0.14 | +0.13 | +0.26 | +0.15 | -0.01 | -0.03 | +0.96 |
| 2026 | +0.09 | -0.09 | -0.43 | +0.81 | +0.39 | -0.11 | -0.04 | +0.19 | -0.06 | -0.10 | -0.27 | -0.34 | +0.03 |

**From the 8% CIEQPU leg**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.07 | +1.11 | +4.53 | -0.29 | -0.02 | +0.30 | +0.08 | +0.33 | -0.20 | +0.11 | -0.01 | +0.01 | +5.87 |
| 2021 | +0.07 | +0.14 | -0.10 | -0.18 | +0.03 | +0.20 | -0.09 | +0.12 | +0.11 | -0.10 | +0.18 | -0.04 | +0.33 |
| 2022 | -0.16 | +0.62 | +0.26 | +0.91 | +0.26 | -0.17 | -0.28 | +0.11 | -0.03 | +0.21 | +0.56 | -0.07 | +2.22 |
| 2023 | -0.53 | +0.06 | -0.17 | +0.24 | 0.00 | -0.31 | -0.07 | +0.11 | -0.16 | +0.08 | -0.55 | -0.15 | -1.43 |
| 2024 | -0.20 | -0.15 | -0.09 | +0.05 | -0.14 | +0.01 | +0.05 | -0.28 | -0.15 | -0.04 | -0.21 | +0.14 | -1.02 |
| 2025 | +0.07 | +0.04 | -0.10 | +1.33 | -0.06 | -0.32 | -0.28 | +0.07 | +0.03 | +0.08 | -0.16 | -0.02 | +0.67 |
| 2026 | +0.14 | +0.39 | -0.34 | -0.42 | -0.12 | +0.16 | +0.43 | -0.62 | -0.06 | +0.37 | +0.68 | +0.40 | +1.03 |

### Alpha statistics

| | Total, 2020-26 | S&P 500 leg | CIEQPU leg | Total, 2021-26 | S&P 500 leg | CIEQPU leg |
|---|---:|---:|---:|---:|---:|---:|
| Alpha per year | +1.89% | +0.79% | +1.08% | +0.99% | +0.69% | +0.29% |
| Tracking error | 1.86% | 1.34% | 2.03% | 1.28% | 1.19% | 1.08% |
| Information ratio | 1.02 | 0.60 | 0.54 | 0.77 | 0.58 | 0.27 |
| Months ahead of index | 64% | 57% | 51% | 62% | 57% | 50% |
| Rolling 12-month periods ahead | 90% | 85% | 62% | 89% | 82% | 54% |
| Worst month vs index | -0.84% | -1.00% | -0.62% | -0.84% | -0.76% | -0.62% |
| Worst 12 months vs index | -0.70% | -1.64% | -1.64% | -0.70% | -1.64% | -1.64% |

Each leg alone has had a 12-month stretch 1.6% behind the index; together the worst was 0.7%. The combination has a higher information ratio than either leg.

### Note: the alpha can be scaled

Alpha and tracking error are both proportional to the size of the legs, so the information ratio is unchanged and the size can be set from the tracking-error budget. Scaling can be done by changing the weights, or by holding the legs unfunded (S&P 500 futures, CIEQPU on swap) on top of a full bond portfolio.

| S&P 500 + CIEQPU | Alpha, ex-COVID history | Alpha, conservative | Tracking error | Worst month vs index |
|---|---:|---:|---:|---:|
| 4% + 4% | +0.49% | +0.08% | 0.64% | -0.42% |
| **8% + 8%** | **+0.99%** | **+0.16%** | **1.28%** | **-0.84%** |
| 12% + 12% | +1.48% | +0.23% | 1.93% | -1.26% |
| 16% + 16% | +1.97% | +0.31% | 2.57% | -1.68% |

### Note: stock selection in the equity leg can boost the return

The equity leg here is the plain S&P 500 index. If the 8% is instead run as a selection of S&P 500 stocks that beats the index, the outperformance adds straight to alpha: every 1% a year of outperformance is worth +0.08% a year at an 8% weight.

| Equity leg beats the S&P 500 by | Extra portfolio alpha per year |
|---|---:|
| 1% | +0.08% |
| 2% | +0.16% |
| 3% | +0.24% |
| 5% | +0.40% |

Two cautions: selection can also subtract, and CIEQPU is built on S&P 500 index and constituent options, so a concentrated stock portfolio that drifts far from the index will be less well matched by the hedge. Keeping the selection diversified and close to index beta preserves the offset.

### Limits of this estimate

- **No GPWB 1-3Y price history was available** (GPW Benchmark publishes only the current level, 1,352.14 on 11 Dec 2026). The historical tables therefore hold the index's premium over cash constant at today's 1.03% and ignore co-movement between Polish bonds and the two legs. With a duration of 2 the index's own volatility is small next to the legs', so tracking error should be close, but monthly and yearly alpha would shift - notably in 2021-22, when Polish front-end yields rose sharply. A daily index series would let me replace this with exact figures.
- **FX hedging is assumed** (rolling USD/PLN forwards, cost already inside the formula through the two cash rates). Unhedged, USD/PLN moves would add roughly 1.5% of tracking error for no expected return.
- **Duration.** If the 84% simply holds index bonds, portfolio duration is about 1.7 against 2.0, a small short-duration position. Extending the bond part slightly, or holding the legs unfunded over a full bond portfolio, removes it.

## Why a put-spread dispersion can work as an equity hedge

I could not find a public brochure or rulebook for CIEQPU (Citi's index pages returned nothing for this ticker), so the description of the structure comes from your summary - **sell put spreads on the index, buy put spreads on the constituents** - plus what Citi has said publicly about its dispersion platform (listed options only, systematic rolling, rule-based sizing of long and short legs, daily delta hedging) and what the price history shows. Points marked *(inferred)* are my reading of the data, not Citi's documentation.

### 1. Implied correlation is the thing being sold

Index variance is the weighted sum of constituent variances and covariances. Solving for the single average correlation that makes index option prices consistent with single-stock option prices gives implied correlation:

```
rho_implied ~ sigma_index^2 / (sum_i w_i * sigma_i)^2
```

Selling index options and buying single-stock options is a short position in that number. It makes money when realised correlation turns out lower than implied. Historically implied correlation has exceeded realised on average - the **correlation risk premium** - and it is the core carry in every dispersion trade.

### 2. Why that premium exists: the flow imbalance

- **Index options are structurally bid.** Pension funds, insurers and other institutions buy index puts for protection under solvency and drawdown constraints. Index implied volatility sits above realised most of the time.
- **Single-stock options are structurally offered.** Covered-call ETFs, overwriting programmes, retail put selling and structured-product issuance (autocallables, reverse convertibles) supply single-stock volatility, often pushing it to or below realised.
- Dealers end up short index volatility and long correlation from this flow. A dispersion index takes the other side, which is why banks are willing to package it.

### 3. Why puts, and the skew effect

The imbalance is biggest on the downside. Index skew is much steeper than single-stock skew, which means implied correlation is higher for downside strikes than at the money (the "correlation skew": the market prices a crash as a moment when everything falls together). Trading the dispersion in puts sells correlation where it is most expensive and buys single-stock downside where it is relatively cheap.

### 4. Why spreads rather than outright puts

- **Capped loss on the short index leg.** The danger in dispersion is a crash in which correlation goes to one. A short index put would then lose without limit; a short put *spread* loses at most the strike width.
- **Less net tail and skew exposure.** Buying back the lower index strike returns part of the expensive index wing, and selling the lower single-stock strike finances the long leg. The position is concentrated in the zone where the premium is richest instead of in far tails.
- **Lower cost and margin**, which lets the long single-stock leg be carried with less time decay.

### 5. Convexity: a portfolio of options beats an option on the portfolio

A basket of put spreads on stocks pays whenever individual names fall, even if the index barely moves - stock-specific shocks such as earnings, guidance cuts or the AI winner/loser rotation. The index put spread pays only when most names fall together. Because the maximum of several payoffs is worth more than the payoff of the average, the long leg has more ways to win, and stock-specific moves cancel in the index (which is what the short leg is tied to).

### 6. Why it rises when the S&P falls *(inferred)*

A pure correlation short should lose in a crash, since realised correlation spikes. CIEQPU did the opposite (+82% in Feb-Mar 2020, +21% in 2022, +18% in spring 2025), with daily skew of +4.2 and a beta of -0.36. That pattern says the long single-stock leg is the larger exposure, so the index is net long volatility and gamma - consistent with what Citi calls its "defensive" (gamma- or vega-neutral style) dispersion variants, which it describes as having a "hedge-like, long-volatility profile". In a sell-off:

- single-stock volatilities rise in absolute terms at least as much as index volatility, on a bigger long position;
- high-beta and weak names fall further than the index, pushing many stock put spreads deep in the money while the short index spread is capped;
- delta hedging the long gamma leg harvests the large daily moves.

These gains outweigh the loss from correlation rising. The correlation premium is then what pays the time decay on the long leg in normal markets, which is why this hedge has cost far less to carry than buying index puts outright.

### 7. When it does not work

- **Calm, rising markets with low volatility** (2023-24: -18% over two years). Little stock-specific movement to harvest, time decay on the long leg, and a negative beta in a bull market.
- **Slow grinding declines and shallow corrections.** Protection was close to nil in the three 8-9% S&P corrections; capped spreads and steady hedging do not pay much without a volatility shock.
- **A correlated crash with little dispersion,** where stocks fall together by similar amounts and single-stock volatility lags index volatility. Not seen in this sample, but it is the scenario the structure is short.
- **Crowding.** Dispersion has attracted large inflows; if the correlation premium is compressed, carry is lower and unwinds can be sharp.

## Caveats

- **One event dominates.** The COVID crash contributes most of CIEQPU's outperformance. From 2021 CIEQPU alone has a Sharpe of 0.33 and the mix lags the S&P by about 2% a year; the durable benefit is risk reduction, not extra return.
- **Index history may include a back-tested period.** I do not know the live date of CIEQPU; anything before launch is simulated by the sponsor.
- **Return type is unknown.** If CIEQPU is an excess-return index, a funded 50% allocation would also earn cash on collateral (not included, so results are understated). Access is normally by swap or note, with Citi counterparty exposure.
- **Costs.** CIEQPU is taken as net of Citi's costs, as you confirmed. If access is through a swap or note that charges a separate fee on top of the index, deduct that fee times the CIEQPU weight. The S&P 500 leg uses typical ETF/futures costs. Tax is not modelled.
- Market data comes from Yahoo Finance; CIEQPU prices are from the file supplied (`data/cieqpu.csv`).

## Sources

- [Citi's systematic approach to equity dispersion - The Hedge Fund Journal](https://thehedgefundjournal.com/citi-systematic-dispersion-fund-x-ucits-equity/)
- [Variance dispersion and correlation swaps - Jacquier & Slaoui](https://arxiv.org/pdf/1004.0125)
- [Dispersion trading - Quantpedia](https://quantpedia.com/strategies/dispersion-trading)
- [Cboe S&P 500 Dispersion Index methodology](https://cdn.cboe.com/resources/indices/documents/methodology-the-dispersion-index.pdf)
- [GPWB-B1Y3Y index factsheet - GPW Benchmark](https://gpwbenchmark.pl/en-karta-indeksu?isin=PL9999996652)
