# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $47,006.16 | Moving average 50/200 (slow) | $19.77 (+1.98%) | +6.67% | 2026-12-07 02:35 |
| ETH | $1,457.09 | Moving average 50/200 (slow) | $17.32 (+1.73%) | +4.52% | 2026-12-07 02:35 |
| SOL | $61.61 | Breakout | $31.00 (+3.10%) | +4.51% | 2026-12-07 02:35 |
| XRP | $0.7781 | Moving average 50/200 (slow) | $8.68 (+0.87%) | +4.69% | 2026-12-07 02:35 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,066.72 | $66.72 (+6.67%) | - | 1 | - | -3.46% |
| 2 | XRP | Buy and hold (benchmark) | $1,046.90 | $46.90 (+4.69%) | - | 1 | - | -2.90% |
| 3 | ETH | Buy and hold (benchmark) | $1,045.24 | $45.24 (+4.52%) | - | 1 | - | -3.18% |
| 4 | SOL | Buy and hold (benchmark) | $1,045.14 | $45.14 (+4.51%) | - | 1 | - | -4.04% |
| 5 | SOL | Breakout | $1,031.00 | $31.00 (+3.10%) | -1.41 pts | 15 | 43% of 7 | -2.51% |
| 6 | SOL | Moving average 50/200 (slow) | $1,020.20 | $20.20 (+2.02%) | -2.49 pts | 9 | 50% of 4 | -3.67% |
| 7 | BTC | Moving average 50/200 (slow) | $1,019.77 | $19.77 (+1.98%) | -4.70 pts | 9 | 25% of 4 | -5.81% |
| 8 | ETH | Moving average 50/200 (slow) | $1,017.32 | $17.32 (+1.73%) | -2.79 pts | 9 | 75% of 4 | -2.87% |
| 9 | BTC | Breakout | $1,010.64 | $10.64 (+1.06%) | -5.61 pts | 19 | 33% of 9 | -5.31% |
| 10 | XRP | Moving average 50/200 (slow) | $1,008.68 | $8.68 (+0.87%) | -3.82 pts | 9 | 25% of 4 | -4.35% |
| 11 | SOL | RSI buy the dip | $1,000.37 | $0.37 (+0.04%) | -4.48 pts | 34 | 65% of 17 | -3.03% |
| 12 | XRP | Breakout | $999.33 | $-0.67 (-0.07%) | -4.76 pts | 19 | 22% of 9 | -4.27% |
| 13 | ETH | RSI buy the dip | $998.64 | $-1.36 (-0.14%) | -4.66 pts | 32 | 56% of 16 | -2.96% |
| 14 | BTC | RSI buy the dip | $991.44 | $-8.56 (-0.86%) | -7.53 pts | 32 | 56% of 16 | -3.12% |
| 15 | XRP | RSI buy the dip | $984.96 | $-15.04 (-1.50%) | -6.19 pts | 31 | 53% of 15 | -2.99% |
| 16 | BTC | Moving average 9/21 (fast) | $968.26 | $-31.74 (-3.17%) | -9.85 pts | 72 | 22% of 36 | -8.11% |
| 17 | ETH | Breakout | $967.23 | $-32.77 (-3.28%) | -7.80 pts | 25 | 25% of 12 | -5.27% |
| 18 | ETH | Moving average 9/21 (fast) | $962.31 | $-37.69 (-3.77%) | -8.29 pts | 68 | 26% of 34 | -6.32% |
| 19 | SOL | Moving average 9/21 (fast) | $944.03 | $-55.97 (-5.60%) | -10.11 pts | 68 | 24% of 34 | -7.72% |
| 20 | XRP | Moving average 9/21 (fast) | $943.89 | $-56.11 (-5.61%) | -10.30 pts | 70 | 17% of 35 | -7.54% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
