# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $47,126.74 | Moving average 50/200 (slow) | $22.38 (+2.24%) | +6.95% | 2026-12-07 02:50 |
| ETH | $1,464.35 | Moving average 50/200 (slow) | $22.39 (+2.24%) | +5.04% | 2026-12-07 02:50 |
| SOL | $61.62 | Breakout | $26.63 (+2.66%) | +4.53% | 2026-12-07 02:50 |
| XRP | $0.7793 | Moving average 50/200 (slow) | $10.24 (+1.02%) | +4.85% | 2026-12-07 02:50 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,069.45 | $69.45 (+6.95%) | - | 1 | - | -3.46% |
| 2 | ETH | Buy and hold (benchmark) | $1,050.45 | $50.45 (+5.04%) | - | 1 | - | -3.18% |
| 3 | XRP | Buy and hold (benchmark) | $1,048.51 | $48.51 (+4.85%) | - | 1 | - | -2.90% |
| 4 | SOL | Buy and hold (benchmark) | $1,045.31 | $45.31 (+4.53%) | - | 1 | - | -4.04% |
| 5 | SOL | Breakout | $1,026.63 | $26.63 (+2.66%) | -1.87 pts | 16 | 50% of 8 | -2.51% |
| 6 | ETH | Moving average 50/200 (slow) | $1,022.39 | $22.39 (+2.24%) | -2.81 pts | 9 | 75% of 4 | -2.87% |
| 7 | BTC | Moving average 50/200 (slow) | $1,022.38 | $22.38 (+2.24%) | -4.71 pts | 9 | 25% of 4 | -5.81% |
| 8 | SOL | Moving average 50/200 (slow) | $1,020.36 | $20.36 (+2.04%) | -2.49 pts | 9 | 50% of 4 | -3.80% |
| 9 | BTC | Breakout | $1,013.23 | $13.23 (+1.32%) | -5.62 pts | 19 | 33% of 9 | -5.31% |
| 10 | XRP | Moving average 50/200 (slow) | $1,010.24 | $10.24 (+1.02%) | -3.83 pts | 9 | 25% of 4 | -4.35% |
| 11 | SOL | RSI buy the dip | $1,000.37 | $0.37 (+0.04%) | -4.49 pts | 34 | 65% of 17 | -3.03% |
| 12 | ETH | RSI buy the dip | $998.64 | $-1.36 (-0.14%) | -5.18 pts | 32 | 56% of 16 | -2.96% |
| 13 | XRP | Breakout | $995.38 | $-4.62 (-0.46%) | -5.31 pts | 20 | 30% of 10 | -4.27% |
| 14 | BTC | RSI buy the dip | $991.44 | $-8.56 (-0.86%) | -7.80 pts | 32 | 56% of 16 | -3.12% |
| 15 | XRP | RSI buy the dip | $986.48 | $-13.52 (-1.35%) | -6.20 pts | 31 | 53% of 15 | -2.99% |
| 16 | ETH | Breakout | $972.05 | $-27.95 (-2.80%) | -7.84 pts | 25 | 25% of 12 | -5.27% |
| 17 | BTC | Moving average 9/21 (fast) | $969.50 | $-30.50 (-3.05%) | -10.00 pts | 75 | 22% of 37 | -8.11% |
| 18 | ETH | Moving average 9/21 (fast) | $966.71 | $-33.29 (-3.33%) | -8.37 pts | 69 | 26% of 34 | -6.32% |
| 19 | SOL | Moving average 9/21 (fast) | $944.03 | $-55.97 (-5.60%) | -10.13 pts | 68 | 24% of 34 | -7.72% |
| 20 | XRP | Moving average 9/21 (fast) | $942.95 | $-57.05 (-5.71%) | -10.56 pts | 71 | 17% of 35 | -7.54% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
