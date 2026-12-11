# S&P 500 hedged by dispersion inside a Polish 1-3Y bond portfolio

**Portfolio: 80% Polish government bonds 1-3Y + 12% S&P 500 + 8% Citi CIEQPU, measured against 100% GPWB 1-3Y.**

CIEQPU is held at its 8% maximum and the equity leg is sized from the split between the two. Two splits were checked, 70/30 and 60/40 (S&P 500 / CIEQPU), and **60/40 was chosen because it is the more market-neutral of the two**. At 60/40, 8% in CIEQPU goes with 12% in the S&P 500.

- Sample: 2020-01-02 to 2026-12-10, daily closes (1,745 days). Weights are reset on the first trading day of each month.
- Costs: Citi's costs are already embedded in the CIEQPU index level, so nothing further is charged on that leg. The S&P 500 leg carries 0.07% a year running cost and 2 bp per trade. All figures are net.
- S&P 500 is the total-return index (`^SP500TR`). Sharpe ratios are measured against the 13-week T-bill.
- Alpha is the portfolio's return minus the return of 100% GPWB 1-3Y (`GPWB-B1Y3Y`).

Run `python backtest.py`, then `python alpha_overlay.py` and `python make_pdf.py`. Outputs land in `results/`.

## Summary

- **60/40 is the more market-neutral split.** Its pair beta to the S&P 500 is 0.41 against 0.55 for 70/30, and it puts 12% of the portfolio in equities instead of 18.7%.
- **Expected alpha is about +0.3% to +1.2% a year over the index, at about 1.7% tracking error.** That puts the portfolio at roughly 5.2-6.1% a year against the index yield of 4.92%. Over the full 2020-26 history alpha averaged +2.3% a year, helped by the COVID crash.
- **Both legs contribute.** In normal conditions the 12% equity leg brings about +0.4% to +1.0% a year and the 8% CIEQPU leg about -0.1% to +0.2%; in sell-offs the roles reverse.
- **It is still a net long equity position, not a neutral one.** Alpha's correlation with the S&P 500 is +0.5 over the full sample and +0.8 since 2021. It averaged +0.41% in months when the S&P rose and -0.15% when it fell.
- **2022 was close to flat against the index (-0.24%)**, with CIEQPU recovering 2.2 of the 2.5 points the equity leg lost. Every other year was ahead.
- **2020 is still the largest year (+8.0%)**, and 5.9 points of it came from CIEQPU in the sell-off. That follows from holding CIEQPU at 8%.
- **The alpha can be scaled down, and stock selection in the equity leg adds to it** (notes below).

# Part 1: choosing the split (CIEQPU at 8%)

|  | 70/30: 18.7% S&P 500 + 8% CIEQPU | 60/40: 12.0% S&P 500 + 8% CIEQPU |
|---|---:|---:|
| Bonds | 73.3% | 80.0% |
| Pair beta to S&P 500, 2020-26 | +0.55 | +0.41 |
| Pair beta to S&P 500, 2021-26 | +0.60 | +0.47 |
| Portfolio equity beta (sleeve x pair beta) | 0.147 | 0.082 |
| Alpha correlation with S&P 500, 2020-26 | +0.77 | +0.51 |
| Alpha correlation with S&P 500, 2021-26 | +0.92 | +0.80 |
| Avg monthly alpha, S&P 500 up | +0.67% | +0.41% |
| Avg monthly alpha, S&P 500 down | -0.41% | -0.15% |
| Alpha per year, 2020-26 | +2.96% | +2.29% |
| Alpha per year, 2021-26 | +1.90% | +1.33% |
| Alpha, conservative case | +0.47% | +0.27% |
| Tracking error, 2021-26 | 2.59% | 1.72% |
| Information ratio, 2021-26 | 0.74 | 0.78 |
| Alpha in 2020 | +9.20% | +8.01% |
| Alpha in 2022 | -1.60% | -0.24% |
| Alpha in March 2020 | +2.20% | +3.04% |
| Worst month vs index | -1.81% | -1.18% |
| Worst 12M vs index | -1.68% | -0.46% |


- **Market exposure.** 60/40 has the lower pair beta, the lower portfolio equity beta (0.08 against 0.15), and the smaller gap between alpha in rising and falling months.
- **Risk.** Tracking error is 1.7% against 2.6%, the worst month is -1.2% against -1.8%, and 2022 is -0.24% against -1.60%.
- **Return.** 70/30 has the higher alpha (+1.9% against +1.3% a year since 2021) only because it holds more equity; per unit of tracking error 60/40 is slightly better (information ratio 0.78 against 0.74).

The rest of this report uses 60/40.

# Part 2: the 60/40 pair

After costs, the pair returned **16.1% a year at 11.9% volatility (Sharpe 1.07) with a maximum drawdown of -10.2%**, against 13.4%, 20.3% (Sharpe 0.58) and -33.8% for the S&P 500 alone. Excluding 2020, the pair returned 11.3% a year against 12.7% for the S&P 500, with a Sharpe of 0.80 against 0.60 and a maximum drawdown of -9.8% against -24.5%.

![PnL](results/pnl.png)

## Risk statistics

|  | SPX TR | CIEQPU | 60/40 |
|---|---:|---:|---:|
| Total return | 138.5% | 184.6% | 180.3% |
| CAGR | 13.4% | 16.3% | 16.1% |
| Volatility | 20.3% | 20.4% | 11.9% |
| Sharpe (vs T-bill) | 0.58 | 0.70 | 1.07 |
| Sortino | 0.81 | 1.30 | 1.64 |
| Max drawdown | -33.8% | -22.4% | -10.2% |
| Calmar | 0.40 | 0.73 | 1.58 |
| Worst day | -12.0% | -9.9% | -4.6% |
| Worst month | -12.4% | -7.4% | -5.7% |
| % positive months | 60.7% | 53.6% | 70.2% |
| Daily VaR 95% | -1.8% | -1.4% | -1.0% |
| Daily CVaR 95% | -3.0% | -2.3% | -1.6% |
| Skew (daily) | -0.31 | 4.15 | 0.94 |
| Beta to SPX | 1.00 | -0.36 | 0.41 |
| Corr to SPX | 1.00 | -0.36 | 0.70 |
| Up capture | 1.00 | -0.14 | 0.53 |
| Down capture | 1.00 | -0.33 | 0.45 |

**From 2021 (excludes the COVID crash)**

|  | SPX TR | CIEQPU | 60/40 |
|---|---:|---:|---:|
| CAGR | 12.7% | 7.5% | 11.3% |
| Volatility | 16.8% | 15.3% | 9.9% |
| Sharpe (vs T-bill) | 0.60 | 0.33 | 0.80 |
| Max drawdown | -24.5% | -22.4% | -9.8% |
| Worst month | -9.2% | -7.4% | -5.7% |
| Beta to SPX | 1.00 | -0.29 | 0.47 |
| Corr to SPX | 1.00 | -0.32 | 0.80 |

![Drawdown](results/drawdown.png)

## Calendar years

| Year | SPX TR | CIEQPU | 60/40 |
|---|---:|---:|---:|
| 2020 | 17.3% | 85.6% | 48.5% |
| 2021 | 28.6% | 5.2% | 19.0% |
| 2022 | -18.2% | 34.1% | 0.8% |
| 2023 | 26.2% | -11.8% | 10.2% |
| 2024 | 24.9% | -6.8% | 11.5% |
| 2025 | 17.8% | 12.7% | 16.4% |
| 2026 YTD | 4.0% | 17.3% | 10.1% |

![Annual returns](results/annual_returns.png)

The pair had no losing calendar year: it was flat in 2022 (+0.8%) when the S&P 500 lost 18%, and made 10-12% in 2023 and 2024 when the S&P 500 made about 25%.

## Monthly returns

Net of costs. January 2020 starts on the 3rd and December 2026 runs to the 10th.

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.8% | 0.7% | 15.3% | 6.3% | 2.8% | 2.7% | 3.8% | 6.0% | -3.3% | -1.0% | 6.5% | 2.4% | 48.5% |
| 2021 | -0.2% | 2.4% | 2.2% | 2.3% | 0.6% | 2.4% | 1.0% | 2.4% | -2.2% | 3.7% | 0.5% | 2.5% | 19.0% |
| 2022 | -3.9% | 1.4% | 3.6% | -0.6% | 1.5% | -5.7% | 4.2% | -1.8% | -5.5% | 6.1% | 6.3% | -3.6% | 0.8% |
| 2023 | 1.3% | -1.0% | 1.6% | 2.3% | 0.5% | 2.6% | 1.8% | -0.2% | -3.4% | -0.6% | 2.9% | 2.2% | 10.2% |
| 2024 | 0.2% | 2.6% | 1.7% | -2.0% | 2.5% | 2.4% | 1.2% | 0.2% | 0.7% | -0.6% | 2.7% | -0.6% | 11.5% |
| 2025 | 2.2% | -0.4% | -3.7% | 6.4% | 3.7% | 1.6% | 0.1% | 1.7% | 2.5% | 2.0% | -0.5% | 0.1% | 16.4% |
| 2026 | 1.7% | 1.6% | -4.6% | 4.4% | 2.7% | 0.4% | 2.3% | -1.3% | -0.3% | 1.5% | 1.8% | -0.3% | 10.1% |

## S&P 500 sell-offs deeper than 8% (peak to trough)

| Window | SPX TR | CIEQPU | 60/40 |
|---|---:|---:|---:|
| 2020-02-19 to 2020-03-23 | -33.8% | 81.8% | 6.8% |
| 2020-09-02 to 2020-09-23 | -9.5% | -1.5% | -6.3% |
| 2022-01-03 to 2022-10-12 | -24.5% | 21.0% | -7.9% |
| 2024-07-16 to 2024-08-05 | -8.5% | 2.0% | -4.4% |
| 2025-02-19 to 2025-04-08 | -18.8% | 18.5% | -4.6% |
| 2026-01-27 to 2026-03-30 | -8.9% | 2.0% | -4.6% |
| 2026-10-06 to 2026-11-20 | -11.5% | 16.4% | -0.9% |

The pair gained in the COVID crash and lost between 1% and 8% in the other sell-offs, against 8% to 25% for the S&P 500.

## Behaviour by size of S&P 500 daily move

| S&P 500 daily move | SPX TR | CIEQPU | 60/40 | days |
|---|---:|---:|---:|---:|
| < -3% | -4.58% | 4.09% | -0.82% | 29 |
| -3..-2% | -2.45% | 0.41% | -1.30% | 42 |
| -2..-1% | -1.39% | 0.18% | -0.76% | 163 |
| -1..0% | -0.39% | 0.11% | -0.19% | 565 |
| 0..1% | 0.43% | -0.02% | 0.25% | 664 |
| 1..2% | 1.37% | -0.25% | 0.72% | 223 |
| > 2% | 3.29% | -0.61% | 1.60% | 58 |

On ordinary days the pair moves 50-60% as much as the S&P 500. On the worst days (below -3%) it moves under a fifth as much, because that is where CIEQPU pays.

![Convexity](results/convexity.png)

## Trading costs

|  | none | low | average | high |
|---|---:|---:|---:|---:|
| CAGR | 16.1% | 16.1% | 16.1% | 16.0% |
| Volatility | 11.9% | 11.9% | 11.9% | 11.9% |
| Sharpe (vs T-bill) | 1.08 | 1.07 | 1.07 | 1.07 |
| Max drawdown | -10.2% | -10.2% | -10.2% | -10.2% |
| Turnover / yr (two-way) | 34% | 34% | 34% | 34% |
| Running fees / yr | 0.00% | 0.02% | 0.04% | 0.09% |
| Trading cost / yr | 0.000% | 0.003% | 0.005% | 0.013% |

Cost drag is about 0.05% a year in the average case. Monthly rebalancing trades about 34% of the pair a year.

# Part 3: alpha vs 100% GPWB 1-3Y

The 80% in bonds is assumed to track the index, so alpha comes from the two legs, each replacing index bonds of the same weight.

```
alpha = 12% x [ (S&P 500 - USD cash) - (index yield - PLN cash) ]     <- equity leg
      +  8% x [ (CIEQPU  - USD cash) - (index yield - PLN cash) ]     <- dispersion leg
```

Both legs are FX-hedged into PLN, so each earns PLN cash plus its USD return over USD cash; the bonds it replaces would have earned PLN cash plus the index's premium over cash. Inputs: index yield 4.92% and modified duration 2.02 (GPW Benchmark statistics, 28 Oct 2026); PLN 3M WIBOR 3.89% (6 Nov 2026). Each leg has to beat cash by 1.03% a year to add alpha.

## Expected alpha: what each leg brings

| Scenario | S&P 500 over cash | CIEQPU over cash | Alpha from S&P 500 (12%) | Alpha from CIEQPU (8%) | Total alpha | Portfolio return |
|---|---:|---:|---:|---:|---:|---:|
| History repeats (2020-26) | 10.1% | 12.9% | +1.08% | +0.95% | +2.03% | 6.95% |
| Ex-COVID history (2021-26) | 9.0% | 3.9% | +0.95% | +0.23% | +1.18% | 6.10% |
| Conservative: equities +4% over cash, CIEQPU = cash | 4.0% | 0.0% | +0.36% | -0.08% | +0.27% | 5.19% |
| Bad: equities = cash, CIEQPU bleeds as in 2023-24 | 0.0% | -13.7% | -0.12% | -1.18% | -1.30% | 3.62% |

Portfolio return = index yield of 4.92% + total alpha.

## Alpha by year

Yearly figures are the sum of the monthly alphas, so the two legs add up to the total.

| Year | S&P 500 (12%) | CIEQPU (8%) | Total alpha |
|---|---:|---:|---:|
| 2020 | +2.14% | +5.87% | +8.01% |
| 2021 | +2.99% | +0.33% | +3.32% |
| 2022 | -2.46% | +2.22% | -0.24% |
| 2023 | +2.20% | -1.43% | +0.77% |
| 2024 | +2.03% | -1.02% | +1.01% |
| 2025 | +1.43% | +0.67% | +2.10% |
| 2026 YTD | +0.04% | +1.03% | +1.07% |
| **Average per year** | +1.20% | +1.09% | +2.29% |

![Alpha by year](results/alpha_by_year.png)

![Cumulative alpha](results/alpha_cumulative.png)

## Monthly alpha

In % of the whole portfolio, versus 100% index. The Year column is the sum of the months.

**Total alpha**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.21 | +0.10 | +3.04 | +1.24 | +0.54 | +0.53 | +0.75 | +1.18 | -0.67 | -0.22 | +1.29 | +0.46 | +8.01 |
| 2021 | -0.06 | +0.46 | +0.41 | +0.45 | +0.11 | +0.47 | +0.18 | +0.47 | -0.46 | +0.73 | +0.09 | +0.48 | +3.32 |
| 2022 | -0.79 | +0.25 | +0.69 | -0.16 | +0.26 | -1.18 | +0.80 | -0.42 | -1.17 | +1.13 | +1.17 | -0.81 | -0.24 |
| 2023 | +0.17 | -0.29 | +0.21 | +0.37 | -0.01 | +0.41 | +0.25 | -0.15 | -0.79 | -0.24 | +0.48 | +0.33 | +0.77 |
| 2024 | -0.06 | +0.42 | +0.24 | -0.51 | +0.38 | +0.38 | +0.13 | -0.06 | +0.05 | -0.21 | +0.44 | -0.20 | +1.01 |
| 2025 | +0.35 | -0.16 | -0.83 | +1.20 | +0.64 | +0.24 | -0.07 | +0.26 | +0.41 | +0.30 | -0.18 | -0.06 | +2.10 |
| 2026 | +0.27 | +0.26 | -0.99 | +0.79 | +0.47 | 0.00 | +0.38 | -0.34 | -0.15 | +0.21 | +0.28 | -0.10 | +1.07 |

**From the 12% S&P 500 leg**

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | -0.13 | -1.01 | -1.50 | +1.53 | +0.56 | +0.23 | +0.66 | +0.85 | -0.47 | -0.33 | +1.30 | +0.45 | +2.14 |
| 2021 | -0.13 | +0.32 | +0.51 | +0.63 | +0.07 | +0.27 | +0.27 | +0.35 | -0.57 | +0.83 | -0.09 | +0.53 | +2.99 |
| 2022 | -0.63 | -0.37 | +0.43 | -1.06 | 0.00 | -1.01 | +1.07 | -0.53 | -1.14 | +0.92 | +0.62 | -0.74 | -2.46 |
| 2023 | +0.70 | -0.34 | +0.38 | +0.13 | -0.01 | +0.73 | +0.32 | -0.26 | -0.63 | -0.32 | +1.03 | +0.48 | +2.20 |
| 2024 | +0.14 | +0.58 | +0.32 | -0.55 | +0.53 | +0.37 | +0.08 | +0.23 | +0.20 | -0.17 | +0.65 | -0.34 | +2.03 |
| 2025 | +0.28 | -0.21 | -0.73 | -0.13 | +0.70 | +0.56 | +0.21 | +0.19 | +0.39 | +0.23 | -0.02 | -0.04 | +1.43 |
| 2026 | +0.13 | -0.13 | -0.64 | +1.21 | +0.58 | -0.16 | -0.06 | +0.28 | -0.09 | -0.16 | -0.41 | -0.51 | +0.04 |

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

|  | Total | S&P 500 (12%) | CIEQPU (8%) |
|---|---:|---:|---:|
| Alpha per year | +2.29% | +1.18% | +1.08% |
| Tracking error | 2.12% | 2.01% | 2.03% |
| Information ratio | 1.08 | 0.60 | 0.54 |
| Months ahead of benchmark | 63% | 57% | 51% |
| Rolling 12M periods ahead | 90% | 85% | 62% |
| Worst month vs benchmark | -1.18% | -1.50% | -0.62% |
| Best month vs benchmark | +3.04% | +1.53% | +4.53% |
| Worst 12M vs benchmark | -0.46% | -2.46% | -1.64% |
| Deepest shortfall vs benchmark | -1.97% | -3.23% | -2.63% |

**2021-2026 (excludes the COVID crash)**

|  | Total | S&P 500 (12%) | CIEQPU (8%) |
|---|---:|---:|---:|
| Alpha per year | +1.33% | +1.03% | +0.29% |
| Tracking error | 1.72% | 1.79% | 1.08% |
| Information ratio | 0.78 | 0.58 | 0.27 |
| Months ahead of benchmark | 61% | 57% | 50% |
| Rolling 12M periods ahead | 89% | 82% | 54% |
| Worst month vs benchmark | -1.18% | -1.14% | -0.62% |
| Best month vs benchmark | +1.20% | +1.21% | +1.33% |
| Worst 12M vs benchmark | -0.46% | -2.46% | -1.64% |
| Deepest shortfall vs benchmark | -1.97% | -3.23% | -2.63% |

Each leg alone has had a 12-month stretch 1.6% to 2.5% behind the index; together the worst was 0.5%.

## Link between alpha and the equity market

|  | Total alpha |
|---|---:|
| Correlation with S&P 500 monthly return, 2020-26 | +0.51 |
| Correlation with S&P 500 monthly return, 2021-26 | +0.80 |
| Average monthly alpha when S&P 500 rises | +0.41% |
| Average monthly alpha when S&P 500 falls | -0.15% |

## Note: the alpha can be scaled

Alpha and tracking error are both proportional to the size of the legs, so the information ratio is unchanged and the size can be set from the tracking-error budget. With CIEQPU capped at 8%, the version shown is the largest; smaller versions keep the same 60/40 proportion.

| S&P 500 + CIEQPU | Scale | Alpha, ex-COVID history | Alpha, conservative | Tracking error | Worst month vs index |
|---|---:|---:|---:|---:|---:|
| 3.0% + 2.0% | 0.25x | +0.33% | +0.07% | 0.43% | -0.29% |
| 6.0% + 4.0% | 0.5x | +0.67% | +0.14% | 0.86% | -0.59% |
| 9.0% + 6.0% | 0.75x | +1.00% | +0.21% | 1.29% | -0.88% |
| **12.0% + 8.0% (CIEQPU at maximum)** | 1x | +1.33% | +0.27% | 1.72% | -1.18% |

## Note: stock selection in the equity leg can boost the return

The equity leg here is the plain S&P 500 index. If the 12% is run as a selection of S&P 500 stocks that beats the index, the outperformance adds straight to alpha: every 1% a year of outperformance is worth +0.12% a year.

| Equity leg beats the S&P 500 by | Extra alpha per year |
|---|---:|
| 1% | +0.12% |
| 2% | +0.24% |
| 3% | +0.36% |
| 5% | +0.60% |

Two cautions: selection can also subtract, and CIEQPU is built on S&P 500 index and constituent options, so a concentrated stock portfolio that drifts far from the index will be less well matched by the hedge. Keeping the selection diversified and close to index beta preserves the offset.

## Limits of this estimate

- **No GPWB 1-3Y price history was available** (GPW Benchmark publishes only the current level, 1,352.14 on 11 Dec 2026). The historical tables hold the index's premium over cash constant at today's 1.03% and ignore co-movement between Polish bonds and the two legs. With a duration of 2 the index's own volatility is small next to the legs', so tracking error should be close, but monthly and yearly alpha would shift - notably in 2021-22, when Polish front-end yields rose sharply. A daily index series would let me replace this with exact figures.
- **FX hedging is assumed** (rolling USD/PLN forwards, cost already inside the formula through the two cash rates). Unhedged, USD/PLN moves would add roughly 2% of tracking error for no expected return.
- **Duration.** If the 80% simply holds index bonds, portfolio duration is about 1.6 against 2.0, a short-duration position of 0.4 years. Extending the bond part, or holding the legs unfunded (S&P 500 futures, CIEQPU on swap) over a full bond portfolio, removes it.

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

- **One event dominates.** The COVID crash contributes most of CIEQPU's outperformance. From 2021 CIEQPU alone has a Sharpe of 0.33 and the 60/40 pair lags the S&P 500 by about 1.4% a year; the durable benefit is risk reduction, not extra return.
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
