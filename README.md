# S&P 500 hedged by dispersion inside a Polish 1-3Y bond portfolio

**Portfolio: 86.15% Polish government bonds 1-3Y + 4.85% S&P 500 + 9% Citi CIEQPU, measured against 100% GPWB 1-3Y.**

The two risk legs form a 35/65 pair (35% S&P 500, 65% CIEQPU), the split at which the pair is close to market-neutral. With CIEQPU fixed at 9% of the portfolio, the equity leg is 9% x 35/65 = 4.85%.

- Sample: 2020-01-02 to 2026-12-10, daily closes (1,745 days). Weights are reset on the first trading day of each month.
- Costs: Citi's costs are already embedded in the CIEQPU index level, so nothing further is charged on that leg. The S&P 500 leg carries 0.07% a year running cost and 2 bp per trade. All figures are net.
- S&P 500 is the total-return index (`^SP500TR`). Sharpe ratios are measured against the 13-week T-bill.
- Alpha is the portfolio's return minus the return of 100% GPWB 1-3Y (`GPWB-B1Y3Y`).

Run `python backtest.py`, then `python alpha_overlay.py` and `python make_pdf.py`. Outputs land in `results/`.

## Summary

- **Expected alpha is about +0.05% to +0.7% a year over the index, at about 1.2% tracking error.** That puts the portfolio at roughly 5.0-5.6% a year against the index yield of 4.92%. Over the full 2020-26 history alpha averaged +1.7% a year, but that leans on the COVID crash.
- **The alpha is close to market-neutral.** Its correlation with the S&P 500 is -0.11 over the full sample and +0.23 since 2021, and it averaged +0.12% in months when the S&P rose and +0.17% when it fell.
- **Most of the expected alpha in normal conditions comes from the 4.85% equity leg** (about +0.1% to +0.4% a year). The 9% CIEQPU leg is expected to add little on average and pays in sell-offs: +4.5% of alpha in March 2020, +2.5% over 2022.
- **It is not ahead every year.** Alpha was negative in 2023 (-0.72%) and 2024 (-0.33%), when calm rising markets made CIEQPU lose and the small equity leg could not cover it.
- **The alpha can be scaled, and stock selection in the equity leg adds to it** (notes below).

# Part 1: the 35/65 pair

After costs, the pair returned **16.7% a year at 13.1% volatility (Sharpe 1.02) with a maximum drawdown of -11.6%**, against 13.4%, 20.3% (Sharpe 0.58) and -33.8% for the S&P 500 alone. Its beta to the S&P 500 is 0.08 and the correlation 0.12. Excluding 2020, the pair returned 10.0% a year against 12.7% for the S&P 500, with a Sharpe of 0.67 against 0.60 and a maximum drawdown of -8.1% against -24.5%.

![PnL](results/pnl.png)

## Risk statistics

|  | SPX TR | CIEQPU | 35/65 |
|---|---:|---:|---:|
| Total return | 138.5% | 184.6% | 190.5% |
| CAGR | 13.4% | 16.3% | 16.7% |
| Volatility | 20.3% | 20.4% | 13.1% |
| Sharpe (vs T-bill) | 0.58 | 0.70 | 1.02 |
| Sortino | 0.81 | 1.30 | 1.76 |
| Max drawdown | -33.8% | -22.4% | -11.6% |
| Calmar | 0.40 | 0.73 | 1.44 |
| Worst day | -12.0% | -9.9% | -4.8% |
| Worst month | -12.4% | -7.4% | -4.3% |
| % positive months | 60.7% | 53.6% | 71.4% |
| Daily VaR 95% | -1.8% | -1.4% | -0.9% |
| Daily CVaR 95% | -3.0% | -2.3% | -1.6% |
| Skew (daily) | -0.31 | 4.15 | 2.99 |
| Beta to SPX | 1.00 | -0.36 | 0.08 |
| Corr to SPX | 1.00 | -0.36 | 0.12 |
| Up capture | 1.00 | -0.14 | 0.25 |
| Down capture | 1.00 | -0.33 | 0.12 |

**From 2021 (excludes the COVID crash)**

|  | SPX TR | CIEQPU | 35/65 |
|---|---:|---:|---:|
| CAGR | 12.7% | 7.5% | 10.0% |
| Volatility | 16.8% | 15.3% | 9.9% |
| Sharpe (vs T-bill) | 0.60 | 0.33 | 0.67 |
| Max drawdown | -24.5% | -22.4% | -8.1% |
| Worst month | -9.2% | -7.4% | -4.3% |
| Beta to SPX | 1.00 | -0.29 | 0.15 |
| Corr to SPX | 1.00 | -0.32 | 0.25 |

![Drawdown](results/drawdown.png)

## Calendar years

| Year | SPX TR | CIEQPU | 35/65 |
|---|---:|---:|---:|
| 2020 | 17.3% | 85.6% | 65.5% |
| 2021 | 28.6% | 5.2% | 13.2% |
| 2022 | -18.2% | 34.1% | 14.0% |
| 2023 | 26.2% | -11.8% | 0.7% |
| 2024 | 24.9% | -6.8% | 3.6% |
| 2025 | 17.8% | 12.7% | 15.0% |
| 2026 YTD | 4.0% | 17.3% | 13.4% |

![Annual returns](results/annual_returns.png)

The pair had no losing calendar year, but 2023 and 2024 were close to flat (+0.7% and +3.6%) while the S&P 500 made about 25% in each. With 65% in CIEQPU the pair depends on the dispersion leg, and that leg lost 12% and 7% in those two years.

## Monthly returns

Net of costs. January 2020 starts on the 3rd and December 2026 runs to the 10th.

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.8% | 6.2% | 32.6% | 2.2% | 1.6% | 3.2% | 2.7% | 5.3% | -2.9% | 0.1% | 3.8% | 1.5% | 65.5% |
| 2021 | 0.3% | 2.2% | 0.8% | 0.5% | 0.6% | 2.5% | 0.1% | 2.1% | -0.7% | 1.7% | 1.3% | 1.3% | 13.2% |
| 2022 | -3.1% | 4.1% | 3.5% | 4.4% | 2.3% | -4.1% | 1.1% | -0.4% | -3.2% | 4.8% | 6.8% | -2.3% | 14.0% |
| 2023 | -1.8% | -0.1% | 0.3% | 2.8% | 0.5% | 0.1% | 0.9% | 0.7% | -2.6% | 0.3% | -0.9% | 0.7% | 0.7% |
| 2024 | -0.7% | 0.9% | 0.8% | -0.7% | 0.9% | 1.7% | 1.2% | -1.1% | -0.2% | -0.3% | 0.6% | 0.6% | 3.6% |
| 2025 | 1.8% | 0.1% | -2.5% | 10.9% | 2.0% | -0.6% | -1.2% | 1.5% | 1.7% | 1.7% | -1.0% | 0.1% | 15.0% |
| 2026 | 1.9% | 3.2% | -4.3% | 0.5% | 1.1% | 1.2% | 3.8% | -3.8% | -0.3% | 3.0% | 4.8% | 2.0% | 13.4% |

## S&P 500 sell-offs deeper than 8% (peak to trough)

| Window | SPX TR | CIEQPU | 35/65 |
|---|---:|---:|---:|
| 2020-02-19 to 2020-03-23 | -33.8% | 81.8% | 35.9% |
| 2020-09-02 to 2020-09-23 | -9.5% | -1.5% | -4.3% |
| 2022-01-03 to 2022-10-12 | -24.5% | 21.0% | 3.6% |
| 2024-07-16 to 2024-08-05 | -8.5% | 2.0% | -1.7% |
| 2025-02-19 to 2025-04-08 | -18.8% | 18.5% | 4.8% |
| 2026-01-27 to 2026-03-30 | -8.9% | 2.0% | -1.9% |
| 2026-10-06 to 2026-11-20 | -11.5% | 16.4% | 6.1% |

The pair gained in the four larger sell-offs and lost 2-4% in the three shallow 8-9% corrections, where CIEQPU barely moved.

## Behaviour by size of S&P 500 daily move

| S&P 500 daily move | SPX TR | CIEQPU | 35/65 | days |
|---|---:|---:|---:|---:|
| < -3% | -4.58% | 4.09% | 1.31% | 29 |
| -3..-2% | -2.45% | 0.41% | -0.58% | 42 |
| -2..-1% | -1.39% | 0.18% | -0.36% | 163 |
| -1..0% | -0.39% | 0.11% | -0.07% | 565 |
| 0..1% | 0.43% | -0.02% | 0.13% | 664 |
| 1..2% | 1.37% | -0.25% | 0.31% | 223 |
| > 2% | 3.29% | -0.61% | 0.65% | 58 |

The pair is roughly flat on ordinary days in either direction and gains on the largest down days. That is what market-neutral on average, long a crash, looks like.

![Convexity](results/convexity.png)

## Why 35/65

CIEQPU's sensitivity to the S&P 500 is small on ordinary days (beta about -0.2) and very large on sell-off days (about -1.6), so no fixed split is neutral in every state. Depending on the measure, the neutral point lies between 23% and 41% S&P 500. At 35/65 the pair's daily beta is +0.08 over the full sample and +0.15 since 2021. `python neutral.py` reproduces the full weight grid (`results/neutral.md`).

## Trading costs

|  | none | low | average | high |
|---|---:|---:|---:|---:|
| CAGR | 16.7% | 16.7% | 16.7% | 16.6% |
| Volatility | 13.1% | 13.1% | 13.1% | 13.1% |
| Sharpe (vs T-bill) | 1.02 | 1.02 | 1.02 | 1.02 |
| Max drawdown | -11.6% | -11.6% | -11.6% | -11.6% |
| Turnover / yr (two-way) | 32% | 32% | 32% | 32% |
| Running fees / yr | 0.00% | 0.01% | 0.02% | 0.05% |
| Trading cost / yr | 0.000% | 0.002% | 0.004% | 0.011% |

Cost drag is under 0.03% a year in the average case. Monthly rebalancing trades about 32% of the pair a year and matters: never rebalancing lowers the Sharpe ratio from 1.02 to 0.88.

# Part 2: alpha vs 100% GPWB 1-3Y

The 86.15% in bonds is assumed to track the index, so alpha comes from the two legs, each replacing index bonds of the same weight.

```
alpha = 4.85% x [ (S&P 500 - USD cash) - (index yield - PLN cash) ]     <- equity leg
      + 9.00% x [ (CIEQPU  - USD cash) - (index yield - PLN cash) ]     <- dispersion leg
```

Both legs are FX-hedged into PLN, so each earns PLN cash plus its USD return over USD cash; the bonds it replaces would have earned PLN cash plus the index's premium over cash. Inputs: index yield 4.92% and modified duration 2.02 (GPW Benchmark statistics, 28 Oct 2026); PLN 3M WIBOR 3.89% (6 Nov 2026). Each leg has to beat cash by 1.03% a year to add alpha.

## Expected alpha: what each leg brings

| Scenario | S&P 500 over cash | CIEQPU over cash | Alpha from S&P 500 (4.85%) | Alpha from CIEQPU (9%) | Total alpha | Portfolio return |
|---|---:|---:|---:|---:|---:|---:|
| History repeats (2020-26) | 10.1% | 12.9% | +0.44% | +1.07% | +1.50% | 6.42% |
| Ex-COVID history (2021-26) | 9.0% | 3.9% | +0.38% | +0.26% | +0.65% | 5.57% |
| Conservative: equities +4% over cash, CIEQPU = cash | 4.0% | 0.0% | +0.14% | -0.09% | +0.05% | 4.97% |
| Bad: equities = cash, CIEQPU bleeds as in 2023-24 | 0.0% | -13.7% | -0.05% | -1.33% | -1.38% | 3.54% |

Portfolio return = index yield of 4.92% + total alpha. The break-even is low for the equity leg and demanding for CIEQPU: in the conservative case, where CIEQPU only earns cash, the 9% leg costs 0.09% a year and the total is just above zero.

## Alpha by year

Yearly figures are the sum of the monthly alphas, so the two legs add up to the total.

| Year | S&P 500 (4.85%) | CIEQPU (9%) | Total alpha |
|---|---:|---:|---:|
| 2020 | +0.86% | +6.61% | +7.47% |
| 2021 | +1.21% | +0.37% | +1.58% |
| 2022 | -0.99% | +2.49% | +1.50% |
| 2023 | +0.89% | -1.61% | -0.72% |
| 2024 | +0.82% | -1.15% | -0.33% |
| 2025 | +0.58% | +0.75% | +1.33% |
| 2026 YTD | +0.02% | +1.16% | +1.17% |
| **Average per year** | +0.48% | +1.23% | +1.71% |

![Alpha by year](results/alpha_by_year.png)

![Cumulative alpha](results/alpha_cumulative.png)

## Monthly alpha

In % of the whole portfolio, versus 100% index. The Year column is the sum of the months.

**Total alpha**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.14 | +0.84 | +4.49 | +0.29 | +0.20 | +0.43 | +0.36 | +0.72 | -0.42 | -0.01 | +0.51 | +0.19 | +7.47 |
| 2021 | +0.02 | +0.29 | +0.09 | +0.05 | +0.07 | +0.33 | +0.01 | +0.28 | -0.10 | +0.22 | +0.16 | +0.16 | +1.58 |
| 2022 | -0.44 | +0.55 | +0.46 | +0.59 | +0.29 | -0.60 | +0.12 | -0.09 | -0.49 | +0.61 | +0.88 | -0.38 | +1.50 |
| 2023 | -0.31 | -0.07 | -0.04 | +0.33 | 0.00 | -0.06 | +0.05 | +0.02 | -0.43 | -0.04 | -0.20 | +0.02 | -0.72 |
| 2024 | -0.17 | +0.06 | +0.03 | -0.17 | +0.05 | +0.16 | +0.09 | -0.23 | -0.09 | -0.12 | +0.03 | +0.02 | -0.33 |
| 2025 | +0.20 | -0.04 | -0.41 | +1.44 | +0.22 | -0.14 | -0.23 | +0.15 | +0.18 | +0.18 | -0.19 | -0.04 | +1.33 |
| 2026 | +0.21 | +0.39 | -0.65 | +0.02 | +0.10 | +0.11 | +0.47 | -0.58 | -0.10 | +0.35 | +0.60 | +0.25 | +1.17 |

**From the 4.85% S&P 500 leg**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.05 | -0.41 | -0.60 | +0.62 | +0.23 | +0.09 | +0.27 | +0.34 | -0.19 | -0.13 | +0.53 | +0.18 | +0.86 |
| 2021 | -0.05 | +0.13 | +0.21 | +0.25 | +0.03 | +0.11 | +0.11 | +0.14 | -0.23 | +0.33 | -0.04 | +0.21 | +1.21 |
| 2022 | -0.26 | -0.15 | +0.17 | -0.43 | 0.00 | -0.41 | +0.43 | -0.21 | -0.46 | +0.37 | +0.25 | -0.30 | -0.99 |
| 2023 | +0.28 | -0.14 | +0.15 | +0.05 | 0.00 | +0.29 | +0.13 | -0.10 | -0.25 | -0.13 | +0.42 | +0.19 | +0.89 |
| 2024 | +0.06 | +0.23 | +0.13 | -0.22 | +0.21 | +0.15 | +0.03 | +0.09 | +0.08 | -0.07 | +0.26 | -0.14 | +0.82 |
| 2025 | +0.11 | -0.08 | -0.29 | -0.05 | +0.28 | +0.23 | +0.09 | +0.08 | +0.16 | +0.09 | -0.01 | -0.02 | +0.58 |
| 2026 | +0.05 | -0.05 | -0.26 | +0.49 | +0.24 | -0.07 | -0.02 | +0.11 | -0.04 | -0.06 | -0.17 | -0.20 | +0.02 |

**From the 9% CIEQPU leg**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.08 | +1.24 | +5.10 | -0.33 | -0.02 | +0.34 | +0.09 | +0.37 | -0.23 | +0.13 | -0.01 | +0.01 | +6.61 |
| 2021 | +0.08 | +0.16 | -0.11 | -0.20 | +0.04 | +0.22 | -0.10 | +0.13 | +0.13 | -0.12 | +0.20 | -0.05 | +0.37 |
| 2022 | -0.18 | +0.70 | +0.29 | +1.02 | +0.29 | -0.19 | -0.31 | +0.12 | -0.03 | +0.23 | +0.63 | -0.08 | +2.49 |
| 2023 | -0.59 | +0.06 | -0.19 | +0.27 | 0.00 | -0.35 | -0.08 | +0.13 | -0.18 | +0.09 | -0.61 | -0.17 | -1.61 |
| 2024 | -0.22 | -0.17 | -0.10 | +0.05 | -0.16 | +0.01 | +0.06 | -0.32 | -0.17 | -0.05 | -0.23 | +0.15 | -1.15 |
| 2025 | +0.08 | +0.05 | -0.11 | +1.50 | -0.07 | -0.36 | -0.32 | +0.08 | +0.03 | +0.09 | -0.18 | -0.03 | +0.75 |
| 2026 | +0.15 | +0.44 | -0.39 | -0.47 | -0.13 | +0.18 | +0.49 | -0.70 | -0.06 | +0.41 | +0.77 | +0.45 | +1.16 |

## Alpha statistics

**2020-2026**

|  | Total | S&P 500 (4.85%) | CIEQPU (9%) |
|---|---:|---:|---:|
| Alpha per year | +1.71% | +0.48% | +1.21% |
| Tracking error | 2.05% | 0.81% | 2.28% |
| Information ratio | 0.84 | 0.60 | 0.54 |
| Months ahead of benchmark | 63% | 57% | 51% |
| Rolling 12M periods ahead | 73% | 85% | 62% |
| Worst month vs benchmark | -0.65% | -0.60% | -0.70% |
| Best month vs benchmark | +4.49% | +0.62% | +5.10% |
| Worst 12M vs benchmark | -1.12% | -0.99% | -1.84% |
| Deepest shortfall vs benchmark | -1.67% | -1.31% | -2.96% |

**2021-2026 (excludes the COVID crash)**

|  | Total | S&P 500 (4.85%) | CIEQPU (9%) |
|---|---:|---:|---:|
| Alpha per year | +0.75% | +0.42% | +0.33% |
| Tracking error | 1.17% | 0.72% | 1.22% |
| Information ratio | 0.65 | 0.58 | 0.27 |
| Months ahead of benchmark | 61% | 57% | 50% |
| Rolling 12M periods ahead | 67% | 82% | 54% |
| Worst month vs benchmark | -0.65% | -0.46% | -0.70% |
| Best month vs benchmark | +1.44% | +0.49% | +1.50% |
| Worst 12M vs benchmark | -1.12% | -0.99% | -1.84% |
| Deepest shortfall vs benchmark | -1.67% | -1.31% | -2.96% |

## Link between alpha and the equity market

|  | Total alpha |
|---|---:|
| Correlation with S&P 500 monthly return, 2020-26 | -0.11 |
| Correlation with S&P 500 monthly return, 2021-26 | +0.23 |
| Average monthly alpha when S&P 500 rises | +0.12% |
| Average monthly alpha when S&P 500 falls | +0.17% |


## Note: the alpha can be scaled

Alpha and tracking error are both proportional to the size of the legs, so the information ratio is unchanged and the size can be set from the tracking-error budget. Scale by changing both weights in the same 35/65 proportion, or by holding the legs unfunded (S&P 500 futures, CIEQPU on swap) on top of a full bond portfolio.

| S&P 500 + CIEQPU | Scale | Alpha, ex-COVID history | Alpha, conservative | Tracking error | Worst month vs index |
|---|---:|---:|---:|---:|---:|
| 2.4% + 4.5% | 0.5x | +0.38% | +0.03% | 0.58% | -0.32% |
| **4.85% + 9.0%** | 1x | +0.75% | +0.05% | 1.17% | -0.65% |
| 7.3% + 13.5% | 1.5x | +1.12% | +0.08% | 1.75% | -0.97% |
| 9.7% + 18.0% | 2x | +1.49% | +0.10% | 2.34% | -1.30% |

## Note: stock selection in the equity leg can boost the return

The equity leg here is the plain S&P 500 index. If the 4.85% is run as a selection of S&P 500 stocks that beats the index, the outperformance adds straight to alpha: every 1% a year of outperformance is worth about +0.05% a year.

| Equity leg beats the S&P 500 by | Extra alpha per year |
|---|---:|
| 1% | +0.048% |
| 2% | +0.097% |
| 3% | +0.145% |
| 5% | +0.242% |

Because the pair is close to market-neutral, selection is a larger share of the alpha here than in an equity-heavy sleeve. Two cautions: selection can also subtract, and CIEQPU is built on S&P 500 index and constituent options, so a concentrated stock portfolio that drifts far from the index will be less well matched by the hedge. Keeping the selection diversified and close to index beta preserves the offset.

## Limits of this estimate

- **No GPWB 1-3Y price history was available** (GPW Benchmark publishes only the current level, 1,352.14 on 11 Dec 2026). The historical tables hold the index's premium over cash constant at today's 1.03% and ignore co-movement between Polish bonds and the two legs. With a duration of 2 the index's own volatility is small next to the legs', so tracking error should be close, but monthly and yearly alpha would shift - notably in 2021-22, when Polish front-end yields rose sharply. A daily index series would let me replace this with exact figures.
- **FX hedging is assumed** (rolling USD/PLN forwards, cost already inside the formula through the two cash rates). Unhedged, USD/PLN moves would add roughly 1.4% of tracking error for no expected return.
- **Duration.** If the 86.15% simply holds index bonds, portfolio duration is about 1.75 against 2.0, a small short-duration position. Extending the bond part slightly, or holding the legs unfunded over a full bond portfolio, removes it.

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

- **One event dominates.** The COVID crash contributes most of CIEQPU's outperformance. From 2021 CIEQPU alone has a Sharpe of 0.33 and the 35/65 pair lags the S&P 500 by about 2.7% a year; the durable benefit is risk reduction, not extra return.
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
