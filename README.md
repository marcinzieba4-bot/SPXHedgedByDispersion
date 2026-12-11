# S&P 500 hedged by dispersion inside a Polish 1-3Y bond portfolio

**Portfolio: 84% Polish government bonds 1-3Y + 11.2% S&P 500 + 4.8% Citi CIEQPU, measured against 100% GPWB 1-3Y.**

The two risk legs form a 70/30 pair (70% S&P 500, 30% CIEQPU) in a 16% sleeve. This is an equity position with a partial hedge: the dispersion leg is sized to cushion sell-offs, not to drive the result.

- Sample: 2020-01-02 to 2026-12-10, daily closes (1,745 days). Weights are reset on the first trading day of each month.
- Costs: Citi's costs are already embedded in the CIEQPU index level, so nothing further is charged on that leg. The S&P 500 leg carries 0.07% a year running cost and 2 bp per trade. All figures are net.
- S&P 500 is the total-return index (`^SP500TR`). Sharpe ratios are measured against the 13-week T-bill.
- Alpha is the portfolio's return minus the return of 100% GPWB 1-3Y (`GPWB-B1Y3Y`).
- Sleeve size: 16% keeps the total risk allocation where it was in the earlier versions. Holding CIEQPU at 9% with this split would mean 21% in equities; that case is in the scaling table.

Run `python backtest.py`, then `python alpha_overlay.py` and `python make_pdf.py`. Outputs land in `results/`.

## Summary

- **Expected alpha is about +0.3% to +1.0% a year over the index, at about 1.5% tracking error.** That puts the portfolio at roughly 5.2-5.9% a year against the index yield of 4.92%. Over the full 2020-26 history alpha averaged +1.8% a year.
- **The equity leg is now the main source**: about +0.3% to +0.9% a year from the 11.2% in the S&P 500, against -0.05% to +0.15% from the 4.8% in CIEQPU.
- **2020 no longer depends on the sell-off payout.** Alpha in March 2020 was +1.3% (it was +4.5% with the CIEQPU-heavy split), and CIEQPU supplied 3.5 of the year's 5.5 points instead of 6.6 of 7.5.
- **The price is equity exposure.** The pair's beta to the S&P 500 is 0.55 and the alpha's correlation with the S&P 500 is +0.8 to +0.9. Alpha averaged +0.40% in months when the S&P rose and -0.25% when it fell, and 2022 was a losing year against the index (-0.96%).
- **The hedge still does its job in sell-offs**: the pair lost 4% in the COVID crash and 12% in the 2022 bear market, against 34% and 25% for the S&P 500.
- **The alpha can be scaled, and stock selection in the equity leg adds to it** (notes below).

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

The 84% in bonds is assumed to track the index, so alpha comes from the two legs, each replacing index bonds of the same weight.

```
alpha = 11.2% x [ (S&P 500 - USD cash) - (index yield - PLN cash) ]     <- equity leg
      +  4.8% x [ (CIEQPU  - USD cash) - (index yield - PLN cash) ]     <- dispersion leg
```

Both legs are FX-hedged into PLN, so each earns PLN cash plus its USD return over USD cash; the bonds it replaces would have earned PLN cash plus the index's premium over cash. Inputs: index yield 4.92% and modified duration 2.02 (GPW Benchmark statistics, 28 Oct 2026); PLN 3M WIBOR 3.89% (6 Nov 2026). Each leg has to beat cash by 1.03% a year to add alpha.

## Expected alpha: what each leg brings

| Scenario | S&P 500 over cash | CIEQPU over cash | Alpha from S&P 500 (11.2%) | Alpha from CIEQPU (4.8%) | Total alpha | Portfolio return |
|---|---:|---:|---:|---:|---:|---:|
| History repeats (2020-26) | 10.1% | 12.9% | +1.01% | +0.57% | +1.58% | 6.50% |
| Ex-COVID history (2021-26) | 9.0% | 3.9% | +0.89% | +0.14% | +1.03% | 5.95% |
| Conservative: equities +4% over cash, CIEQPU = cash | 4.0% | 0.0% | +0.33% | -0.05% | +0.28% | 5.20% |
| Bad: equities = cash, CIEQPU bleeds as in 2023-24 | 0.0% | -13.7% | -0.12% | -0.71% | -0.82% | 4.10% |

Portfolio return = index yield of 4.92% + total alpha. With the smaller CIEQPU leg, a repeat of its 2023-24 losses costs 0.7% a year instead of 1.3%.

## Alpha by year

Yearly figures are the sum of the monthly alphas, so the two legs add up to the total.

| Year | S&P 500 (11.2%) | CIEQPU (4.8%) | Total alpha |
|---|---:|---:|---:|
| 2020 | +2.00% | +3.52% | +5.52% |
| 2021 | +2.79% | +0.20% | +2.99% |
| 2022 | -2.29% | +1.33% | -0.96% |
| 2023 | +2.06% | -0.86% | +1.20% |
| 2024 | +1.90% | -0.61% | +1.28% |
| 2025 | +1.34% | +0.40% | +1.74% |
| 2026 YTD | +0.04% | +0.62% | +0.65% |
| **Average per year** | +1.12% | +0.66% | +1.77% |

![Alpha by year](results/alpha_by_year.png)

Six of seven years were ahead of the index. In 2022 the equity leg cost 2.3% and CIEQPU recovered 1.3% of it. In 2023 and 2024 the equity leg more than paid for the hedge.

![Cumulative alpha](results/alpha_cumulative.png)

## Monthly alpha

In % of the whole portfolio, versus 100% index. The Year column is the sum of the months.

**Total alpha**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.17 | -0.28 | +1.32 | +1.25 | +0.51 | +0.39 | +0.67 | +0.99 | -0.56 | -0.24 | +1.21 | +0.42 | +5.52 |
| 2021 | -0.08 | +0.38 | +0.42 | +0.48 | +0.09 | +0.37 | +0.20 | +0.40 | -0.46 | +0.71 | +0.02 | +0.47 | +2.99 |
| 2022 | -0.69 | +0.03 | +0.56 | -0.45 | +0.16 | -1.05 | +0.84 | -0.43 | -1.08 | +0.98 | +0.91 | -0.74 | -0.96 |
| 2023 | +0.34 | -0.29 | +0.25 | +0.27 | -0.01 | +0.49 | +0.26 | -0.17 | -0.68 | -0.25 | +0.63 | +0.36 | +1.20 |
| 2024 | +0.01 | +0.45 | +0.25 | -0.49 | +0.40 | +0.35 | +0.10 | +0.04 | +0.10 | -0.18 | +0.48 | -0.23 | +1.28 |
| 2025 | +0.31 | -0.17 | -0.74 | +0.67 | +0.62 | +0.33 | +0.03 | +0.22 | +0.38 | +0.26 | -0.11 | -0.05 | +1.74 |
| 2026 | +0.20 | +0.11 | -0.81 | +0.88 | +0.48 | -0.06 | +0.21 | -0.11 | -0.12 | +0.07 | +0.03 | -0.23 | +0.65 |

**From the 11.2% S&P 500 leg**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.12 | -0.94 | -1.40 | +1.42 | +0.52 | +0.21 | +0.62 | +0.79 | -0.44 | -0.31 | +1.21 | +0.42 | +2.00 |
| 2021 | -0.12 | +0.30 | +0.48 | +0.59 | +0.07 | +0.25 | +0.26 | +0.33 | -0.53 | +0.77 | -0.09 | +0.49 | +2.79 |
| 2022 | -0.59 | -0.35 | +0.40 | -0.99 | 0.00 | -0.95 | +1.00 | -0.49 | -1.07 | +0.86 | +0.58 | -0.69 | -2.29 |
| 2023 | +0.65 | -0.32 | +0.35 | +0.12 | -0.01 | +0.68 | +0.30 | -0.24 | -0.59 | -0.30 | +0.96 | +0.45 | +2.06 |
| 2024 | +0.13 | +0.54 | +0.30 | -0.52 | +0.49 | +0.35 | +0.07 | +0.21 | +0.19 | -0.16 | +0.61 | -0.32 | +1.90 |
| 2025 | +0.26 | -0.19 | -0.68 | -0.13 | +0.65 | +0.52 | +0.20 | +0.18 | +0.36 | +0.21 | -0.01 | -0.04 | +1.34 |
| 2026 | +0.12 | -0.13 | -0.60 | +1.13 | +0.55 | -0.15 | -0.05 | +0.26 | -0.09 | -0.15 | -0.38 | -0.47 | +0.04 |

**From the 4.8% CIEQPU leg**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.04 | +0.66 | +2.72 | -0.17 | -0.01 | +0.18 | +0.05 | +0.20 | -0.12 | +0.07 | -0.01 | 0.00 | +3.52 |
| 2021 | +0.04 | +0.08 | -0.06 | -0.11 | +0.02 | +0.12 | -0.06 | +0.07 | +0.07 | -0.06 | +0.11 | -0.03 | +0.20 |
| 2022 | -0.10 | +0.37 | +0.16 | +0.54 | +0.15 | -0.10 | -0.17 | +0.06 | -0.02 | +0.12 | +0.34 | -0.04 | +1.33 |
| 2023 | -0.32 | +0.03 | -0.10 | +0.15 | 0.00 | -0.19 | -0.04 | +0.07 | -0.09 | +0.05 | -0.33 | -0.09 | -0.86 |
| 2024 | -0.12 | -0.09 | -0.05 | +0.03 | -0.09 | +0.01 | +0.03 | -0.17 | -0.09 | -0.03 | -0.12 | +0.08 | -0.61 |
| 2025 | +0.04 | +0.02 | -0.06 | +0.80 | -0.04 | -0.19 | -0.17 | +0.04 | +0.02 | +0.05 | -0.10 | -0.01 | +0.40 |
| 2026 | +0.08 | +0.24 | -0.21 | -0.25 | -0.07 | +0.10 | +0.26 | -0.37 | -0.03 | +0.22 | +0.41 | +0.24 | +0.62 |

## Alpha statistics

**2020-2026**

|  | Total | S&P 500 (11.2%) | CIEQPU (4.8%) |
|---|---:|---:|---:|
| Alpha per year | +1.77% | +1.11% | +0.65% |
| Tracking error | 1.72% | 1.88% | 1.22% |
| Information ratio | 1.03 | 0.60 | 0.54 |
| Months ahead of benchmark | 65% | 57% | 51% |
| Rolling 12M periods ahead | 88% | 85% | 63% |
| Worst month vs benchmark | -1.08% | -1.40% | -0.37% |
| Best month vs benchmark | +1.32% | +1.42% | +2.72% |
| Worst 12M vs benchmark | -0.99% | -2.30% | -0.99% |
| Deepest shortfall vs benchmark | -2.12% | -3.01% | -1.59% |

**2021-2026 (excludes the COVID crash)**

|  | Total | S&P 500 (11.2%) | CIEQPU (4.8%) |
|---|---:|---:|---:|
| Alpha per year | +1.14% | +0.96% | +0.18% |
| Tracking error | 1.55% | 1.67% | 0.65% |
| Information ratio | 0.74 | 0.58 | 0.27 |
| Months ahead of benchmark | 65% | 57% | 50% |
| Rolling 12M periods ahead | 85% | 82% | 56% |
| Worst month vs benchmark | -1.08% | -1.07% | -0.37% |
| Best month vs benchmark | +0.98% | +1.13% | +0.80% |
| Worst 12M vs benchmark | -0.99% | -2.30% | -0.99% |
| Deepest shortfall vs benchmark | -2.12% | -3.01% | -1.59% |

The equity leg alone has had a 12-month stretch 2.3% behind the index; with the CIEQPU leg the worst was 1.0%.

## Link between alpha and the equity market

|  | Total alpha |
|---|---:|
| Correlation with S&P 500 monthly return, 2020-26 | +0.77 |
| Correlation with S&P 500 monthly return, 2021-26 | +0.92 |
| Average monthly alpha when S&P 500 rises | +0.40% |
| Average monthly alpha when S&P 500 falls | -0.25% |


This alpha is mostly an equity premium with a cushion. It will usually be positive when equities rise and negative when they fall, by less than an unhedged equity position of the same size.

## Note: the alpha can be scaled

Alpha and tracking error are both proportional to the size of the legs, so the information ratio is unchanged and the size can be set from the tracking-error budget. Scale by changing both weights in the same 70/30 proportion, or by holding the legs unfunded (S&P 500 futures, CIEQPU on swap) on top of a full bond portfolio.

| S&P 500 + CIEQPU | Scale | Alpha, ex-COVID history | Alpha, conservative | Tracking error | Worst month vs index |
|---|---:|---:|---:|---:|---:|
| 5.6% + 2.4% | 0.5x | +0.57% | +0.14% | 0.78% | -0.54% |
| **11.2% + 4.8%** | 1x | +1.14% | +0.28% | 1.55% | -1.08% |
| 16.8% + 7.2% | 1.5x | +1.71% | +0.42% | 2.33% | -1.63% |
| 21.0% + 9.0% (CIEQPU at 9%) | 1.88x | +2.13% | +0.53% | 2.91% | -2.03% |

## Note: stock selection in the equity leg can boost the return

The equity leg here is the plain S&P 500 index. If the 11.2% is run as a selection of S&P 500 stocks that beats the index, the outperformance adds straight to alpha: every 1% a year of outperformance is worth about +0.11% a year.

| Equity leg beats the S&P 500 by | Extra alpha per year |
|---|---:|
| 1% | +0.11% |
| 2% | +0.22% |
| 3% | +0.34% |
| 5% | +0.56% |

Two cautions: selection can also subtract, and CIEQPU is built on S&P 500 index and constituent options, so a concentrated stock portfolio that drifts far from the index will be less well matched by the hedge. Keeping the selection diversified and close to index beta preserves the offset.

## Limits of this estimate

- **No GPWB 1-3Y price history was available** (GPW Benchmark publishes only the current level, 1,352.14 on 11 Dec 2026). The historical tables hold the index's premium over cash constant at today's 1.03% and ignore co-movement between Polish bonds and the two legs. With a duration of 2 the index's own volatility is small next to the legs', so tracking error should be close, but monthly and yearly alpha would shift - notably in 2021-22, when Polish front-end yields rose sharply. A daily index series would let me replace this with exact figures.
- **FX hedging is assumed** (rolling USD/PLN forwards, cost already inside the formula through the two cash rates). Unhedged, USD/PLN moves would add roughly 1.5% of tracking error for no expected return.
- **Duration.** If the 84% simply holds index bonds, portfolio duration is about 1.7 against 2.0, a small short-duration position. Extending the bond part slightly, or holding the legs unfunded over a full bond portfolio, removes it.

# Part 3: why it works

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
