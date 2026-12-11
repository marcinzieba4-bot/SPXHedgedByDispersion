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

## 8% S&P 500 + 8% CIEQPU inside a Polish 1-3Y bond portfolio (benchmark GPWB 1-3Y)

Here the hedged-equity pair is a 16% sleeve inside a portfolio whose other 84% sits in front-end Polish government bonds, measured against the GPWB 1-3Y index (`GPWB-B1Y3Y`). The 84% is assumed to track the benchmark, so all active return comes from the sleeve. Run `python alpha_overlay.py` to reproduce (`results/alpha.md`).

**How alpha is measured.** The sleeve is FX-hedged into PLN, so it earns PLN cash plus its USD return over USD cash. The 16% of bonds it replaces would have earned PLN cash plus the benchmark's premium over cash. So:

```
alpha = 16% x [ (sleeve return - USD cash) - (benchmark yield - PLN cash) ]
```

Inputs: benchmark yield 4.92% and modified duration 2.02 (GPW Benchmark statistics, 28 Oct 2026); PLN 3M WIBOR 3.89% (6 Nov 2026), so the hurdle the sleeve must beat is 1.03% a year over cash. The sleeve is the 50/50 monthly-rebalanced pair, net of costs, from the sections above.

### Expected alpha

| Scenario | Sleeve return over cash | Expected alpha | Benchmark yield | Expected portfolio return |
|---|---:|---:|---:|---:|
| History repeats (2020-26) | 12.9% | +1.91% | 4.92% | 6.83% |
| **Ex-COVID history (2021-26)** | **7.1%** | **+0.98%** | **4.92%** | **5.90%** |
| Conservative: equities +4% over cash, CIEQPU earns cash | 2.0% | +0.16% | 4.92% | 5.08% |
| Bad: equities earn cash, CIEQPU bleeds as in 2023-24 | -6.9% | -1.26% | 4.92% | 3.66% |

A reasonable planning range is **+0.2% to +1.0% a year over the benchmark, with about 1.3% tracking error**. The full-sample figure (+1.9%) leans on the COVID crash and should not be budgeted. Break-even is a sleeve return of about 1% a year over cash.

### What it would have looked like

![Cumulative alpha](results/alpha_cumulative.png)

| | 2020-2026 (full) | 2021-2026 (ex-COVID) |
|---|---:|---:|
| Alpha per year | 1.89% | 0.99% |
| Tracking error | 1.86% | 1.28% |
| Information ratio | 1.02 | 0.77 |
| Months ahead of benchmark | 64% | 62% |
| Rolling 12-month periods ahead | 90% | 89% |
| Worst month vs benchmark | -0.84% | -0.84% |
| Best month vs benchmark | +3.53% | +1.24% |
| Worst 12 months vs benchmark | -0.70% | -0.70% |
| Deepest shortfall vs benchmark | -1.44% | -1.44% |

| Year | Alpha vs benchmark | from S&P 500 (8%) | from CIEQPU (8%) |
|---|---:|---:|---:|
| 2020 | +7.49% | +1.27% | +6.72% |
| 2021 | +2.35% | +2.20% | +0.33% |
| 2022 | +0.56% | -1.66% | +2.43% |
| 2023 | +0.03% | +1.52% | -1.37% |
| 2024 | +0.33% | +1.43% | -0.98% |
| 2025 | +1.62% | +0.97% | +0.58% |
| 2026 YTD | +1.05% | -0.05% | +0.98% |

![Alpha by year](results/alpha_by_year.png)

The sleeve was ahead of the benchmark in every calendar year, because the two halves take turns: CIEQPU carried 2020 and 2022, the S&P 500 carried 2021, 2023 and 2024. Holding 8% in the S&P 500 alone would have cost 1.66% against the benchmark in 2022; the pair made 0.56%.

### Sleeve size

| S&P 500 + CIEQPU | Alpha, ex-COVID history | Alpha, conservative | Tracking error | Worst month vs benchmark |
|---|---:|---:|---:|---:|
| 4% + 4% | +0.49% | +0.08% | 0.64% | -0.42% |
| **8% + 8%** | **+0.99%** | **+0.16%** | **1.28%** | **-0.84%** |
| 12% + 12% | +1.48% | +0.23% | 1.93% | -1.26% |
| 16% + 16% | +1.97% | +0.31% | 2.57% | -1.68% |

Alpha and tracking error both scale in proportion to sleeve size, so the information ratio does not change; size it from the tracking-error budget.

### Limits of this estimate

- **No GPWB 1-3Y price history was available** (GPW Benchmark publishes only the current level, 1,352.14 on 11 Dec 2026). The historical table therefore holds the benchmark's premium over cash constant at today's 1.03% and ignores co-movement between Polish bonds and the sleeve. With a duration of 2 the benchmark's own volatility is small next to the sleeve's, so tracking error should be close, but year-by-year alpha would shift - notably in 2021-22, when Polish front-end yields rose sharply. A daily index series would let me replace this with the exact figure.
- **FX hedging is assumed** (rolling USD/PLN forwards, cost already inside the formula through the two cash rates). Unhedged, USD/PLN moves would add roughly 1.5% of tracking error for no expected return.
- **Duration.** If the 84% simply holds benchmark bonds, portfolio duration is about 1.7 against 2.0, a small short-duration position. Extending the bond part slightly, or holding the sleeve unfunded (S&P futures plus CIEQPU on swap) over a full bond portfolio, removes it.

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
