# SPX hedged by dispersion (50% S&P 500 TR + 50% Citi CIEQPU)

Backtest of a portfolio that holds the S&P 500 and hedges it with Citi's put-spread dispersion index CIEQPU.

- Sample: 2020-01-02 to 2026-12-10, daily closes (1,745 days).
- 50/50 portfolio, **rebalanced monthly** to target on the first trading day of each month.
- **All figures are net of average trading costs and running fees** (assumptions below). The single-asset columns are buy-and-hold positions carrying the same running fees.
- S&P 500 leg is the total-return index (`^SP500TR`). Sharpe/Sortino are measured against the 13-week T-bill.

Run `python backtest.py` (add `--download` to refresh market data, `--cost none|low|average|high` to change the cost scenario). Outputs land in `results/`: charts, `stats.md` (all tables), `history.csv` (daily NAVs and returns).

## Result in one paragraph

After costs, the 50/50 mix returned **15.9% a year at 11.7% volatility (Sharpe 1.07) with a maximum drawdown of -10.7%**, against 13.4% a year, 20.3% volatility (Sharpe 0.58) and -33.8% for the S&P 500 alone. Costs take about 0.45% a year off the mix (16.4% before costs), almost all of it the running fee on the CIEQPU leg; monthly rebalancing itself costs only about 0.04% a year. The gain comes from CIEQPU behaving like a tail hedge that pays for itself over the cycle: it is negatively correlated with the S&P 500 (-0.36 daily, -0.65 on days the S&P falls more than 1%) and gained 82% during the COVID crash. That one episode matters a lot: starting from 2021 the mix earns less than the S&P 500 (10.4% vs 12.7% a year) but still with roughly half the volatility and a third of the drawdown (-9.0% vs -24.5%), so Sharpe stays ahead at 0.75 vs 0.60.

![PnL](results/pnl.png)

## Trading costs

CIEQPU's actual fee schedule is not public, so these are typical market levels, not Citi's terms. The "average" column is what every number in this report uses.

| | Low | **Average** | High |
|---|---:|---:|---:|
| S&P 500 leg: running cost per year (ETF fee / futures carry) | 0.03% | **0.07%** | 0.15% |
| CIEQPU leg: running cost per year (swap / index access fee) | 0.40% | **0.75%** | 1.25% |
| S&P 500 leg: cost per trade (of notional traded) | 1 bp | **2 bp** | 5 bp |
| CIEQPU leg: cost per trade (of notional traded) | 5 bp | **15 bp** | 30 bp |

Trading cost is charged on the notional bought or sold at inception and at each monthly rebalance; running fees accrue daily on each leg.

### Effect on the 50/50 monthly-rebalanced portfolio

| | No costs | Low | **Average** | High |
|---|---:|---:|---:|---:|
| CAGR | 16.4% | 16.2% | **15.9%** | 15.5% |
| Volatility | 11.7% | 11.7% | **11.7%** | 11.7% |
| Sharpe (vs T-bill) | 1.11 | 1.09 | **1.07** | 1.04 |
| Max drawdown | -10.7% | -10.7% | **-10.7%** | -10.7% |
| Turnover per year (buys + sells) | 35% | 35% | **35%** | 36% |
| Running fees per year | 0.00% | 0.21% | **0.41%** | 0.70% |
| Rebalancing cost per year | 0.00% | 0.01% | **0.04%** | 0.09% |

Monthly rebalancing trades only about 35% of the portfolio a year, so the result is not sensitive to dealing costs. What matters is the annual fee on the dispersion leg: each extra 0.5% a year of CIEQPU fee costs the mix about 0.25% a year. Even in the high scenario the mix keeps a Sharpe above 1.0.

## Risk statistics (net of average costs)

| | SPX TR | CIEQPU | 50/50 |
|---|---:|---:|---:|
| Total return | 138.5% | 169.8% | 177.8% |
| CAGR | 13.4% | 15.4% | 15.9% |
| Volatility | 20.3% | 20.4% | 11.7% |
| Sharpe (vs T-bill) | 0.58 | 0.66 | 1.07 |
| Sortino | 0.81 | 1.23 | 1.71 |
| Max drawdown | -33.8% | -23.7% | -10.7% |
| Calmar | 0.40 | 0.65 | 1.48 |
| Worst day | -12.0% | -9.9% | -4.6% |
| Worst month | -12.4% | -7.4% | -5.1% |
| % positive months | 60.7% | 52.4% | 70.2% |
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
| 2020 | 17.3% | 83.9% | 54.8% |
| 2021 | 28.6% | 4.4% | 16.2% |
| 2022 | -18.2% | 33.1% | 5.5% |
| 2023 | 26.2% | -12.4% | 5.9% |
| 2024 | 24.9% | -7.5% | 7.9% |
| 2025 | 17.8% | 11.8% | 15.4% |
| 2026 YTD | 4.0% | 16.5% | 11.0% |

![Annual returns](results/annual_returns.png)

The 50/50 mix had no losing calendar year, also after costs. The price is 2023-24: CIEQPU lost about 19% over two years of calm, rising markets, so the mix made 6-8% a year while the S&P made 25%.

### S&P 500 sell-offs deeper than 8% (peak to trough)

| Window | SPX TR | CIEQPU | 50/50 |
|---|---:|---:|---:|
| 2020-02-19 to 2020-03-23 | -33.8% | 81.7% | 18.0% |
| 2020-09-02 to 2020-09-23 | -9.5% | -1.6% | -5.6% |
| 2022-01-03 to 2022-10-12 | -24.5% | 20.3% | -3.7% |
| 2024-07-16 to 2024-08-05 | -8.5% | 2.0% | -3.3% |
| 2025-02-19 to 2025-04-08 | -18.8% | 18.4% | -1.0% |
| 2026-01-27 to 2026-03-30 | -8.9% | 1.9% | -3.6% |
| 2026-10-06 to 2026-11-20 | -11.5% | 16.2% | 1.8% |

CIEQPU was up in six of seven sell-offs. The hedge is strong in sharp, large moves and weak in shallow or short ones (roughly flat in the three 8-9% corrections).

### The hedge is convex

| S&P 500 daily move | days | CIEQPU avg | 50/50 avg |
|---|---:|---:|---:|
| below -3% | 29 | +4.08% | +0.05% |
| -3% to -2% | 42 | +0.40% | -1.01% |
| -2% to -1% | 163 | +0.18% | -0.60% |
| -1% to 0% | 565 | +0.10% | -0.14% |
| 0% to 1% | 664 | -0.03% | +0.20% |
| 1% to 2% | 223 | -0.26% | +0.55% |
| above 2% | 58 | -0.62% | +1.21% |

On the 29 worst S&P days CIEQPU fully offset the equity loss; on ordinary down days it offsets only a small part. It costs about 0.6% on the best S&P days.

![Convexity](results/convexity.png)

### How much hedge?

| CIEQPU weight | CAGR | Vol | Sharpe | Max DD | Beta to SPX |
|---|---:|---:|---:|---:|---:|
| 0% | 13.4% | 20.3% | 0.58 | -33.8% | 1.00 |
| 20% | 14.8% | 14.8% | 0.81 | -16.6% | 0.69 |
| 30% | 15.3% | 12.9% | 0.94 | -12.7% | 0.55 |
| 40% | 15.7% | 11.9% | 1.04 | -10.2% | 0.41 |
| **50%** | **15.9%** | **11.7%** | **1.07** | **-10.7%** | **0.27** |
| 60% | 16.0% | 12.5% | 1.02 | -11.2% | 0.14 |
| 70% | 16.0% | 13.9% | 0.93 | -12.2% | 0.01 |

50/50 is close to the in-sample minimum-variance and maximum-Sharpe point; 40-50% is a flat optimum. Rebalancing frequency barely matters after costs (daily, monthly and quarterly all give Sharpe 1.07-1.09), but never rebalancing lowers Sharpe to 0.95: part of the return is the rebalancing gain from selling CIEQPU after a spike and buying equities low.

If CIEQPU is an excess-return index traded on swap (see caveats), it can be run as an overlay instead: 100% S&P 500 + 50% CIEQPU notional gave 23.3% a year after running fees, 19.1% volatility, Sharpe 1.04, max drawdown -17.1% - S&P-like volatility with roughly half the drawdown.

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

- **Calm, rising markets with low volatility** (2023-24: -19% over two years). Little stock-specific movement to harvest, time decay on the long leg, and a negative beta in a bull market.
- **Slow grinding declines and shallow corrections.** Protection was close to nil in the three 8-9% S&P corrections; capped spreads and steady hedging do not pay much without a volatility shock.
- **A correlated crash with little dispersion,** where stocks fall together by similar amounts and single-stock volatility lags index volatility. Not seen in this sample, but it is the scenario the structure is short.
- **Crowding.** Dispersion has attracted large inflows; if the correlation premium is compressed, carry is lower and unwinds can be sharp.

## Caveats

- **One event dominates.** The COVID crash contributes most of CIEQPU's outperformance. From 2021 CIEQPU alone has a Sharpe of 0.28 and the mix lags the S&P by about 2.3% a year; the durable benefit is risk reduction, not extra return.
- **Index history may include a back-tested period.** I do not know the live date of CIEQPU; anything before launch is simulated by the sponsor.
- **Return type is unknown.** If CIEQPU is an excess-return index, a funded 50% allocation would also earn cash on collateral (not included, so results are understated). Access is normally by swap or note, with Citi counterparty exposure.
- **Costs are assumptions.** The fee and dealing-cost levels are typical market figures, not quoted terms; ask Citi for the actual swap fee and any costs already embedded in the index level (if option trading costs are already inside the index, the average scenario double-counts some of them). Tax is not modelled.
- Market data comes from Yahoo Finance; CIEQPU prices are from the file supplied (`data/cieqpu.csv`).

## Sources

- [Citi's systematic approach to equity dispersion - The Hedge Fund Journal](https://thehedgefundjournal.com/citi-systematic-dispersion-fund-x-ucits-equity/)
- [Variance dispersion and correlation swaps - Jacquier & Slaoui](https://arxiv.org/pdf/1004.0125)
- [Dispersion trading - Quantpedia](https://quantpedia.com/strategies/dispersion-trading)
- [Cboe S&P 500 Dispersion Index methodology](https://cdn.cboe.com/resources/indices/documents/methodology-the-dispersion-index.pdf)
