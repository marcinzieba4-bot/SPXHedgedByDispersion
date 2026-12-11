# S&P 500 hedged by dispersion inside a Polish 1-3Y bond portfolio

**Portfolio: 73.3% Polish government bonds 1-3Y + 18.7% S&P 500 + 8% Citi CIEQPU, measured against 100% GPWB 1-3Y.**

The two risk legs form a 70/30 pair (70% S&P 500, 30% CIEQPU). CIEQPU is held at its 8% maximum, so the equity leg is 8% x 70/30 = 18.7%. This is an equity position with a partial hedge: the dispersion leg cushions sell-offs, and the equity leg drives the result.

- Sample: 2020-01-02 to 2026-12-10, daily closes (1,745 days). Weights are reset on the first trading day of each month.
- Costs: Citi's costs are already embedded in the CIEQPU index level, so nothing further is charged on that leg. The S&P 500 leg carries 0.07% a year running cost and 2 bp per trade. All figures are net.
- S&P 500 is the total-return index (`^SP500TR`). Sharpe ratios are measured against the 13-week T-bill.
- Alpha is the portfolio's return minus the return of 100% GPWB 1-3Y (`GPWB-B1Y3Y`).

Run `python backtest.py`, then `python alpha_overlay.py`, `python alpha_ivskew.py` and `python make_pdf.py`. Outputs land in `results/`.

## Summary

- **Expected alpha is about +0.5% to +1.7% a year over the index, at about 2.6% tracking error.** That puts the portfolio at roughly 5.4-6.6% a year against the index yield of 4.92%. Over the full 2020-26 history alpha averaged +3.0% a year.
- **The equity leg is the main source**: about +0.6% to +1.5% a year from the 18.7% in the S&P 500, against -0.1% to +0.2% from the 8% in CIEQPU.
- **This is equity exposure, not a neutral position.** The pair's beta to the S&P 500 is 0.55 and the alpha's correlation with the S&P 500 is +0.8 to +0.9. Alpha averaged +0.67% in months when the S&P rose and -0.41% when it fell.
- **2022 was a losing year against the index (-1.60%)**: the equity leg cost 3.8% and CIEQPU recovered 2.2% of it. The other six years were ahead.
- **The hedge does its job in sell-offs**: the pair lost 4% in the COVID crash and 12% in the 2022 bear market, against 34% and 25% for the S&P 500.
- **Tracking error is large for a short-bond portfolio.** The worst month against the index was -1.8% and the deepest shortfall -3.5%. The size can be scaled down in the same 70/30 proportion (note below).
- **Stock selection in the equity leg adds to alpha** (note below). Part 3 shows a version where the equity leg is the long side of the Long/Short IV Skew strategy: in simulation it raises alpha from about +3.0% to +4.6% a year and turns 2022 positive.

# Part 1: the 70/30 pair

After costs, the pair returned **15.6% a year at 12.9% volatility (Sharpe 0.96) with a maximum drawdown of -12.6%**, against 13.4%, 20.3% (Sharpe 0.58) and -33.8% for the S&P 500 alone. It takes about half the market's moves (beta 0.55) while earning more than the market over this sample. Excluding 2020, the pair returned 11.8% a year against 12.7% for the S&P 500, with a Sharpe of 0.76 against 0.60 and half the drawdown (-12.6% against -24.5%).

![PnL](results/pnl.png)

## Risk statistics

|  | SPX TR | CIEQPU | 70/30 |
|---|---:|---:|---:|
| Total return | 138.5% | 184.6% | 172.7% |
| CAGR | 13.4% | 16.3% | 15.6% |
| Volatility | 20.3% | 20.4% | 12.9% |
| Sharpe (vs T-bill) | 0.58 | 0.70 | 0.96 |
| Sortino | 0.81 | 1.30 | 1.45 |
| Max drawdown | -33.8% | -22.4% | -12.6% |
| Calmar | 0.40 | 0.73 | 1.24 |
| Worst day | -12.0% | -9.9% | -4.5% |
| Worst month | -12.4% | -7.4% | -6.5% |
| % positive months | 60.7% | 53.6% | 69.0% |
| Daily VaR 95% | -1.8% | -1.4% | -1.2% |
| Daily CVaR 95% | -3.0% | -2.3% | -1.8% |
| Skew (daily) | -0.31 | 4.15 | 0.73 |
| Beta to SPX | 1.00 | -0.36 | 0.55 |
| Corr to SPX | 1.00 | -0.36 | 0.86 |
| Up capture | 1.00 | -0.14 | 0.65 |
| Down capture | 1.00 | -0.33 | 0.59 |

**From 2021 (excludes the COVID crash)**

|  | SPX TR | CIEQPU | 70/30 |
|---|---:|---:|---:|
| CAGR | 12.7% | 7.5% | 11.8% |
| Volatility | 16.8% | 15.3% | 11.1% |
| Sharpe (vs T-bill) | 0.60 | 0.33 | 0.76 |
| Max drawdown | -24.5% | -22.4% | -12.6% |
| Worst month | -9.2% | -7.4% | -6.5% |
| Beta to SPX | 1.00 | -0.29 | 0.60 |
| Corr to SPX | 1.00 | -0.32 | 0.91 |

![Drawdown](results/drawdown.png)

## Calendar years

| Year | SPX TR | CIEQPU | 70/30 |
|---|---:|---:|---:|
| 2020 | 17.3% | 85.6% | 41.2% |
| 2021 | 28.6% | 5.2% | 21.4% |
| 2022 | -18.2% | 34.1% | -4.2% |
| 2023 | 26.2% | -11.8% | 14.1% |
| 2024 | 24.9% | -6.8% | 14.8% |
| 2025 | 17.8% | 12.7% | 16.8% |
| 2026 YTD | 4.0% | 17.3% | 8.6% |

![Annual returns](results/annual_returns.png)

The pair follows the equity market in direction and softens it in size: it kept 14-15% in 2023 and 2024 when the S&P 500 made about 25%, and lost 4% in 2022 when the S&P 500 lost 18%.

## Monthly returns

Net of costs. January 2020 starts on the 3rd and December 2026 runs to the 10th.

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.8% | -1.6% | 8.4% | 7.9% | 3.3% | 2.5% | 4.3% | 6.3% | -3.4% | -1.4% | 7.6% | 2.7% | 41.2% |
| 2021 | -0.4% | 2.5% | 2.7% | 3.1% | 0.6% | 2.4% | 1.3% | 2.6% | -2.8% | 4.5% | 0.2% | 3.0% | 21.4% |
| 2022 | -4.2% | 0.3% | 3.6% | -2.7% | 1.1% | -6.3% | 5.5% | -2.4% | -6.5% | 6.6% | 6.1% | -4.2% | -4.2% |
| 2023 | 2.5% | -1.4% | 2.1% | 2.1% | 0.5% | 3.6% | 2.1% | -0.5% | -3.8% | -1.0% | 4.5% | 2.8% | 14.1% |
| 2024 | 0.6% | 3.3% | 2.1% | -2.5% | 3.1% | 2.7% | 1.2% | 0.8% | 1.1% | -0.7% | 3.5% | -1.0% | 14.8% |
| 2025 | 2.3% | -0.6% | -4.2% | 4.7% | 4.3% | 2.5% | 0.6% | 1.8% | 2.8% | 2.1% | -0.3% | 0.1% | 16.8% |
| 2026 | 1.6% | 1.0% | -4.7% | 5.9% | 3.3% | 0.0% | 1.7% | -0.3% | -0.3% | 0.9% | 0.6% | -1.2% | 8.6% |

## S&P 500 sell-offs deeper than 8% (peak to trough)

| Window | SPX TR | CIEQPU | 70/30 |
|---|---:|---:|---:|
| 2020-02-19 to 2020-03-23 | -33.8% | 81.8% | -4.0% |
| 2020-09-02 to 2020-09-23 | -9.5% | -1.5% | -7.1% |
| 2022-01-03 to 2022-10-12 | -24.5% | 21.0% | -12.2% |
| 2024-07-16 to 2024-08-05 | -8.5% | 2.0% | -5.4% |
| 2025-02-19 to 2025-04-08 | -18.8% | 18.5% | -8.2% |
| 2026-01-27 to 2026-03-30 | -8.9% | 2.0% | -5.7% |
| 2026-10-06 to 2026-11-20 | -11.5% | 16.4% | -3.6% |

The pair lost money in every sell-off, but between an eighth and three-quarters of what the S&P 500 lost. The cushion is largest in sharp crashes (COVID) and smallest in shallow corrections, where CIEQPU barely moves.

## Behaviour by size of S&P 500 daily move

| S&P 500 daily move | SPX TR | CIEQPU | 70/30 | days |
|---|---:|---:|---:|---:|
| < -3% | -4.58% | 4.09% | -1.71% | 29 |
| -3..-2% | -2.45% | 0.41% | -1.58% | 42 |
| -2..-1% | -1.39% | 0.18% | -0.92% | 163 |
| -1..0% | -0.39% | 0.11% | -0.24% | 565 |
| 0..1% | 0.43% | -0.02% | 0.29% | 664 |
| 1..2% | 1.37% | -0.25% | 0.88% | 223 |
| > 2% | 3.29% | -0.61% | 2.00% | 58 |

On ordinary days the pair moves about 60-70% as much as the S&P 500. On the worst days (below -3%) it moves under 40% as much, because that is where CIEQPU pays.

![Convexity](results/convexity.png)

## Trading costs

|  | none | low | average | high |
|---|---:|---:|---:|---:|
| CAGR | 15.7% | 15.6% | 15.6% | 15.5% |
| Volatility | 12.9% | 12.9% | 12.9% | 12.9% |
| Sharpe (vs T-bill) | 0.97 | 0.97 | 0.96 | 0.96 |
| Max drawdown | -12.6% | -12.6% | -12.6% | -12.6% |
| Turnover / yr (two-way) | 30% | 30% | 30% | 30% |
| Running fees / yr | 0.00% | 0.02% | 0.05% | 0.10% |
| Trading cost / yr | 0.000% | 0.003% | 0.005% | 0.013% |

Cost drag is about 0.05% a year in the average case. Monthly rebalancing trades about 30% of the pair a year.

# Part 2: alpha vs 100% GPWB 1-3Y

The 73.3% in bonds is assumed to track the index, so alpha comes from the two legs, each replacing index bonds of the same weight.

```
alpha = 18.7% x [ (S&P 500 - USD cash) - (index yield - PLN cash) ]     <- equity leg
      +  8.0% x [ (CIEQPU  - USD cash) - (index yield - PLN cash) ]     <- dispersion leg
```

Both legs are FX-hedged into PLN, so each earns PLN cash plus its USD return over USD cash; the bonds it replaces would have earned PLN cash plus the index's premium over cash. Inputs: index yield 4.92% and modified duration 2.02 (GPW Benchmark statistics, 28 Oct 2026); PLN 3M WIBOR 3.89% (6 Nov 2026). Each leg has to beat cash by 1.03% a year to add alpha.

## Expected alpha: what each leg brings

| Scenario | S&P 500 over cash | CIEQPU over cash | Alpha from S&P 500 (18.7%) | Alpha from CIEQPU (8%) | Total alpha | Portfolio return |
|---|---:|---:|---:|---:|---:|---:|
| History repeats (2020-26) | 10.1% | 12.9% | +1.68% | +0.95% | +2.63% | 7.55% |
| Ex-COVID history (2021-26) | 9.0% | 3.9% | +1.48% | +0.23% | +1.71% | 6.63% |
| Conservative: equities +4% over cash, CIEQPU = cash | 4.0% | 0.0% | +0.55% | -0.08% | +0.47% | 5.39% |
| Bad: equities = cash, CIEQPU bleeds as in 2023-24 | 0.0% | -13.7% | -0.19% | -1.18% | -1.37% | 3.55% |

Portfolio return = index yield of 4.92% + total alpha.

## Alpha by year

Yearly figures are the sum of the monthly alphas, so the two legs add up to the total.

| Year | S&P 500 (18.7%) | CIEQPU (8%) | Total alpha |
|---|---:|---:|---:|
| 2020 | +3.33% | +5.87% | +9.20% |
| 2021 | +4.65% | +0.33% | +4.98% |
| 2022 | -3.82% | +2.22% | -1.60% |
| 2023 | +3.43% | -1.43% | +1.99% |
| 2024 | +3.16% | -1.02% | +2.14% |
| 2025 | +2.23% | +0.67% | +2.90% |
| 2026 YTD | +0.06% | +1.03% | +1.09% |
| **Average per year** | +1.86% | +1.09% | +2.96% |

![Alpha by year](results/alpha_by_year.png)

In 2023 and 2024 the equity leg more than paid for the hedge. In 2020, 5.9 of the 9.2 points came from CIEQPU during the sell-off.

![Cumulative alpha](results/alpha_cumulative.png)

## Monthly alpha

In % of the whole portfolio, versus 100% index. The Year column is the sum of the months.

**Total alpha**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.28 | -0.47 | +2.20 | +2.08 | +0.85 | +0.65 | +1.12 | +1.65 | -0.93 | -0.40 | +2.01 | +0.71 | +9.20 |
| 2021 | -0.14 | +0.64 | +0.70 | +0.80 | +0.15 | +0.62 | +0.33 | +0.67 | -0.77 | +1.19 | +0.03 | +0.78 | +4.98 |
| 2022 | -1.15 | +0.04 | +0.93 | -0.75 | +0.26 | -1.74 | +1.39 | -0.71 | -1.81 | +1.64 | +1.52 | -1.23 | -1.60 |
| 2023 | +0.56 | -0.48 | +0.42 | +0.45 | -0.02 | +0.82 | +0.43 | -0.29 | -1.14 | -0.41 | +1.05 | +0.60 | +1.99 |
| 2024 | +0.01 | +0.75 | +0.42 | -0.82 | +0.67 | +0.59 | +0.17 | +0.07 | +0.16 | -0.31 | +0.80 | -0.39 | +2.14 |
| 2025 | +0.51 | -0.28 | -1.23 | +1.12 | +1.03 | +0.54 | +0.05 | +0.36 | +0.63 | +0.43 | -0.18 | -0.09 | +2.90 |
| 2026 | +0.34 | +0.18 | -1.35 | +1.46 | +0.79 | -0.09 | +0.35 | -0.19 | -0.20 | +0.12 | +0.05 | -0.38 | +1.09 |

**From the 18.7% S&P 500 leg**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.21 | -1.57 | -2.33 | +2.37 | +0.87 | +0.35 | +1.03 | +1.32 | -0.73 | -0.51 | +2.02 | +0.70 | +3.33 |
| 2021 | -0.21 | +0.50 | +0.80 | +0.98 | +0.11 | +0.42 | +0.43 | +0.55 | -0.89 | +1.29 | -0.15 | +0.82 | +4.65 |
| 2022 | -0.98 | -0.58 | +0.67 | -1.65 | 0.00 | -1.58 | +1.67 | -0.82 | -1.78 | +1.43 | +0.96 | -1.15 | -3.82 |
| 2023 | +1.09 | -0.54 | +0.59 | +0.20 | -0.02 | +1.13 | +0.50 | -0.40 | -0.98 | -0.49 | +1.60 | +0.75 | +3.43 |
| 2024 | +0.21 | +0.90 | +0.50 | -0.86 | +0.82 | +0.58 | +0.12 | +0.35 | +0.31 | -0.26 | +1.01 | -0.53 | +3.16 |
| 2025 | +0.44 | -0.32 | -1.13 | -0.21 | +1.09 | +0.87 | +0.33 | +0.30 | +0.60 | +0.35 | -0.02 | -0.06 | +2.23 |
| 2026 | +0.20 | -0.21 | -1.00 | +1.88 | +0.91 | -0.25 | -0.09 | +0.43 | -0.14 | -0.24 | -0.64 | -0.79 | +0.06 |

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

## Alpha statistics

**2020-2026**

|  | Total | S&P 500 (18.7%) | CIEQPU (8%) |
|---|---:|---:|---:|
| Alpha per year | +2.96% | +1.83% | +1.08% |
| Tracking error | 2.86% | 3.13% | 2.03% |
| Information ratio | 1.03 | 0.60 | 0.54 |
| Months ahead of benchmark | 65% | 57% | 51% |
| Rolling 12M periods ahead | 88% | 81% | 62% |
| Worst month vs benchmark | -1.81% | -2.33% | -0.62% |
| Best month vs benchmark | +2.20% | +2.37% | +4.53% |
| Worst 12M vs benchmark | -1.68% | -3.83% | -1.64% |
| Deepest shortfall vs benchmark | -3.53% | -5.00% | -2.63% |

**2021-2026 (excludes the COVID crash)**

|  | Total | S&P 500 (18.7%) | CIEQPU (8%) |
|---|---:|---:|---:|
| Alpha per year | +1.90% | +1.59% | +0.29% |
| Tracking error | 2.59% | 2.78% | 1.08% |
| Information ratio | 0.74 | 0.58 | 0.27 |
| Months ahead of benchmark | 65% | 57% | 50% |
| Rolling 12M periods ahead | 85% | 77% | 54% |
| Worst month vs benchmark | -1.81% | -1.78% | -0.62% |
| Best month vs benchmark | +1.64% | +1.88% | +1.33% |
| Worst 12M vs benchmark | -1.68% | -3.83% | -1.64% |
| Deepest shortfall vs benchmark | -3.53% | -5.00% | -2.63% |

The equity leg alone has had a 12-month stretch 3.8% behind the index; with the CIEQPU leg the worst was 1.7%.

## Link between alpha and the equity market

|  | Total alpha |
|---|---:|
| Correlation with S&P 500 monthly return, 2020-26 | +0.77 |
| Correlation with S&P 500 monthly return, 2021-26 | +0.92 |
| Average monthly alpha when S&P 500 rises | +0.67% |
| Average monthly alpha when S&P 500 falls | -0.41% |

This alpha is mostly an equity premium with a cushion. It will usually be positive when equities rise and negative when they fall, by less than an unhedged equity position of the same size.

## Note: the alpha can be scaled

Alpha and tracking error are both proportional to the size of the legs, so the information ratio is unchanged and the size can be set from the tracking-error budget. With CIEQPU capped at 8%, the version shown is the largest; smaller versions keep the same 70/30 proportion.

| S&P 500 + CIEQPU | Scale | Alpha, ex-COVID history | Alpha, conservative | Tracking error | Worst month vs index |
|---|---:|---:|---:|---:|---:|
| 4.7% + 2.0% | 0.25x | +0.48% | +0.12% | 0.65% | -0.45% |
| 9.3% + 4.0% | 0.5x | +0.95% | +0.24% | 1.29% | -0.90% |
| 14.0% + 6.0% | 0.75x | +1.43% | +0.35% | 1.94% | -1.36% |
| **18.7% + 8.0% (CIEQPU at maximum)** | 1x | +1.90% | +0.47% | 2.59% | -1.81% |

## Note: stock selection in the equity leg can boost the return

The equity leg here is the plain S&P 500 index. If the 18.7% is run as a selection of S&P 500 stocks that beats the index, the outperformance adds straight to alpha: every 1% a year of outperformance is worth about +0.19% a year. With this much in equities, selection is as important as the hedge.

| Equity leg beats the S&P 500 by | Extra alpha per year |
|---|---:|
| 1% | +0.19% |
| 2% | +0.37% |
| 3% | +0.56% |
| 5% | +0.93% |

Two cautions: selection can also subtract by the same amounts, and CIEQPU is built on S&P 500 index and constituent options, so a concentrated stock portfolio that drifts far from the index will be less well matched by the hedge. Keeping the selection diversified and close to index beta preserves the offset.

## Limits of this estimate

- **No GPWB 1-3Y price history was available** (GPW Benchmark publishes only the current level, 1,352.14 on 11 Dec 2026). The historical tables hold the index's premium over cash constant at today's 1.03% and ignore co-movement between Polish bonds and the two legs. With a duration of 2 the index's own volatility is small next to the legs', so tracking error should be close, but monthly and yearly alpha would shift - notably in 2021-22, when Polish front-end yields rose sharply. A daily index series would let me replace this with exact figures.
- **FX hedging is assumed** (rolling USD/PLN forwards, cost already inside the formula through the two cash rates). Unhedged, USD/PLN moves would add roughly 2.5% of tracking error for no expected return.
- **Duration.** If the 73.3% simply holds index bonds, portfolio duration is about 1.5 against 2.0, a short-duration position of half a year. Extending the bond part, or holding the legs unfunded (S&P 500 futures, CIEQPU on swap) over a full bond portfolio, removes it.

# Part 3: variant with the Long/Short IV Skew long side as the equity leg

This is an addition to the base case, not a replacement. The 18.7% equity leg is run as the **long side of the Long/Short IV Skew strategy** (its "18 longs, unhedged" series) instead of the S&P 500 index. CIEQPU stays at 8% and bonds at 73.3%. Run `python alpha_ivskew.py` to reproduce (`results/ivskew.md`).

The strategy holds up to 18 large US stocks, at most one per sector in each of two sleeves (momentum and reversal), chosen from the options market's implied-volatility skew and rebuilt about every three weeks. Its daily series ends on 4 Dec 2026, so both versions below are measured from 3 Jan 2020 to that date; the S&P 500 figures therefore differ slightly from Part 2, which runs to 10 Dec.

**Read the numbers with this in mind:** the long-side series is a simulation, not live trading. It uses today's index constituents, which flatters past returns, and assumes 10 bp per side in costs with no market impact. The haircut table at the end of this part shows what is left if the edge is smaller.

## The equity leg and the pair

|  | S&P 500 | IV Skew long side | 70/30 S&P 500 + CIEQPU | 70/30 IV Skew long + CIEQPU |
|---|---:|---:|---:|---:|
| Return per year | 14.0% | 23.9% | 16.0% | 22.6% |
| Volatility | 20.3% | 18.6% | 12.9% | 12.1% |
| Sharpe (vs T-bill) | 0.61 | 1.09 | 0.99 | 1.51 |
| Max drawdown | -33.8% | -26.8% | -12.6% | -8.3% |
| Beta to S&P 500 | 1.00 | 0.76 | 0.55 | 0.39 |
| Correlation with S&P 500 | 1.00 | 0.83 | 0.86 | 0.66 |
| Correlation with CIEQPU | -0.36 | -0.36 | 0.14 | 0.18 |

Over this sample the long side beat the S&P 500 by 9.5% a year (5.3% a year since 2021), with slightly lower volatility and a beta of 0.76. Its correlation with CIEQPU is the same as the index's (-0.36), so the hedge still works against it.

## Alpha vs 100% GPWB 1-3Y: both versions

|  | S&P 500 version | IV Skew long version |
|---|---:|---:|
| Alpha per year, 2020-26 | +3.04% | +4.60% |
| Alpha per year, 2021-26 | +2.00% | +2.86% |
| Tracking error, 2020-26 | 2.85% | 3.19% |
| Tracking error, 2021-26 | 2.58% | 2.44% |
| Information ratio, 2020-26 | 1.07 | 1.43 |
| Information ratio, 2021-26 | 0.78 | 1.17 |
| Months ahead of index | 67% | 67% |
| Rolling 12M periods ahead | 88% | 97% |
| Worst month vs index | -1.81% | -1.54% |
| Worst 12M vs index | -1.68% | -1.42% |
| Deepest shortfall vs index | -3.53% | -2.17% |
| Correlation with S&P 500, 2020-26 | +0.77 | +0.47 |
| Avg monthly alpha, S&P 500 up | +0.67% | +0.67% |
| Avg monthly alpha, S&P 500 down | -0.40% | -0.07% |

![Cumulative alpha, both versions](results/ivskew_cumulative.png)

## Alpha by year

| Year | S&P 500 version, total alpha | IV Skew long leg (18.7%) | CIEQPU leg (8%) | IV Skew version, total alpha | Added by stock selection |
|---|---:|---:|---:|---:|---:|
| 2020 | +9.21% | +8.86% | +5.87% | +14.74% | +5.53% |
| 2021 | +4.98% | +4.75% | +0.33% | +5.08% | +0.10% |
| 2022 | -1.60% | -0.26% | +2.22% | +1.96% | +3.57% |
| 2023 | +1.99% | +1.82% | -1.43% | +0.39% | -1.61% |
| 2024 | +2.14% | +3.97% | -1.02% | +2.95% | +0.81% |
| 2025 | +2.90% | +2.91% | +0.67% | +3.58% | +0.68% |
| 2026 YTD | +1.65% | +2.22% | +0.95% | +3.17% | +1.51% |
| **Average per year** | +3.04% | +3.47% | +1.08% | +4.55% | +1.51% |

![Alpha by year, both versions](results/ivskew_by_year.png)

- **Every year is ahead of the index, including 2022** (+1.96% against -1.60% with the S&P 500), because the long side lost far less than the index that year.
- **Selection added about 1.5% of alpha a year on average**, but not every year: it subtracted 1.6% in 2023, when the index was led by a few very large stocks.
- **2020 is very large (+14.7%)**, with 5.5 points from selection on top of 5.9 from CIEQPU. Treat it as the top of the range, not a typical year.

## Monthly alpha, IV Skew version

In % of the whole portfolio, versus 100% index. The Year column is the sum of the months.

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | +0.36 | -0.03 | +4.08 | +2.68 | +1.25 | +1.39 | +0.35 | +2.23 | -0.96 | -0.26 | +3.03 | +0.62 | +14.74 |
| 2021 | +0.26 | +0.95 | +0.84 | +0.22 | +0.48 | +0.50 | -0.25 | +0.46 | -0.57 | +0.45 | +0.71 | +1.03 | +5.08 |
| 2022 | -0.65 | +0.69 | +1.10 | -0.13 | +0.29 | -1.54 | +1.00 | -0.08 | -1.28 | +1.45 | +2.08 | -0.98 | +1.96 |
| 2023 | +0.44 | -0.64 | -0.14 | -0.08 | -0.09 | +0.99 | +0.82 | -0.76 | -1.24 | -0.19 | +0.47 | +0.81 | +0.39 |
| 2024 | -0.12 | +0.90 | +0.40 | -0.25 | +0.16 | +0.02 | +0.55 | -0.08 | +0.52 | -0.02 | +1.04 | -0.18 | +2.95 |
| 2025 | +0.21 | +0.10 | -0.74 | +0.90 | +1.23 | +0.14 | +0.27 | +0.39 | +0.61 | +0.50 | -0.29 | +0.25 | +3.58 |
| 2026 | +1.67 | +1.06 | -1.31 | +0.22 | +0.88 | +0.58 | +0.10 | -0.55 | -0.68 | +0.22 | +0.61 | +0.38 | +3.17 |

## Expected alpha if the selection edge is smaller than in the backtest

| Assumption | Long side beats S&P 500 by | Total alpha, ex-COVID history | Total alpha, conservative |
|---|---:|---:|---:|
| Selection edge as in history | 5.3% | +2.81% | +1.47% |
| Half the historical edge | 2.7% | +2.32% | +0.97% |
| A quarter of the historical edge | 1.3% | +2.07% | +0.72% |
| No edge (same as S&P 500 version) | 0.0% | +1.82% | +0.47% |


"Ex-COVID history" uses 2021-26 returns for the S&P 500 and CIEQPU; "conservative" assumes equities earn 4% over cash and CIEQPU earns cash. Each 1% a year by which the long side beats the S&P 500 adds 0.19% of alpha. Even at a quarter of the backtested edge the variant adds about 0.25% a year over the S&P 500 version; if the long side lags the index, it subtracts at the same rate.

## What changes in practice

- **Concentration.** Up to 18 stocks instead of 500. Single-stock events will show up in monthly alpha in a way they do not with the index.
- **Hedge match.** CIEQPU is built on S&P 500 index and constituent options. It protects against market sell-offs, not against losses specific to the 18 names. The long side's lower beta (0.76) means the 70/30 pair runs at a beta of about 0.4.
- **Turnover and costs.** The basket is rebuilt about every three weeks; the series already charges 10 bp per side, but real costs depend on size.
- **Track record.** There is no live history. A period of running it alongside the S&P 500 version would show how much of the backtested edge is real.

# Part 4: why it works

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

- **One event dominates.** The COVID crash contributes most of CIEQPU's outperformance. From 2021 CIEQPU alone has a Sharpe of 0.33 and the 70/30 pair lags the S&P 500 by about 1% a year; the durable benefit is risk reduction, not extra return.
- **Index history may include a back-tested period.** I do not know the live date of CIEQPU; anything before launch is simulated by the sponsor.
- **Return type is unknown.** If CIEQPU is an excess-return index, a funded allocation would also earn cash on collateral (not included, so results are understated). Access is normally by swap or note, with Citi counterparty exposure.
- **Costs.** CIEQPU is taken as net of Citi's costs, as you confirmed. If access is through a swap or note that charges a separate fee on top of the index, deduct that fee times the CIEQPU weight. The S&P 500 leg uses typical ETF/futures costs. Tax is not modelled.
- Market data comes from Yahoo Finance; CIEQPU prices are from the file supplied (`data/cieqpu.csv`).

## Sources

- [Citi's systematic approach to equity dispersion - The Hedge Fund Journal](https://thehedgefundjournal.com/citi-systematic-dispersion-fund-x-ucits-equity/)
- [Variance dispersion and correlation swaps - Jacquier & Slaoui](https://arxiv.org/pdf/1004.0125)
- [Dispersion trading - Quantpedia](https://quantpedia.com/strategies/dispersion-trading)
- [Cboe S&P 500 Dispersion Index methodology](https://cdn.cboe.com/resources/indices/documents/methodology-the-dispersion-index.pdf)
- [GPWB-B1Y3Y index factsheet - GPW Benchmark](https://gpwbenchmark.pl/en-karta-indeksu?isin=PL9999996652)
- [Long/Short IV Skew tear sheet - ZembiHF](https://zembihf.xyz/Strategies/LongShortIVSkew/)
