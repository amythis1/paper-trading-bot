# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,564.97 | Moving average 50/200 (slow) | $29.53 (+2.95%) | +5.67% | 2026-12-07 00:18 |
| ETH | $1,432.76 | Moving average 50/200 (slow) | $10.89 (+1.09%) | +2.78% | 2026-12-07 00:18 |
| SOL | $61.33 | Moving average 50/200 (slow) | $34.29 (+3.43%) | +4.04% | 2026-12-07 00:18 |
| XRP | $0.7750 | Moving average 50/200 (slow) | $19.89 (+1.99%) | +4.27% | 2026-12-07 00:18 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,056.71 | $56.71 (+5.67%) | - | 1 | - | -3.46% |
| 2 | XRP | Buy and hold (benchmark) | $1,042.73 | $42.73 (+4.27%) | - | 1 | - | -2.90% |
| 3 | SOL | Buy and hold (benchmark) | $1,040.39 | $40.39 (+4.04%) | - | 1 | - | -3.93% |
| 4 | SOL | Moving average 50/200 (slow) | $1,034.29 | $34.29 (+3.43%) | -0.61 pts | 6 | 67% of 3 | -2.93% |
| 5 | BTC | Moving average 50/200 (slow) | $1,029.53 | $29.53 (+2.95%) | -2.72 pts | 7 | 33% of 3 | -4.44% |
| 6 | ETH | Buy and hold (benchmark) | $1,027.79 | $27.79 (+2.78%) | - | 1 | - | -2.87% |
| 7 | SOL | Breakout | $1,027.53 | $27.53 (+2.75%) | -1.29 pts | 13 | 50% of 6 | -2.51% |
| 8 | XRP | Moving average 50/200 (slow) | $1,019.89 | $19.89 (+1.99%) | -2.28 pts | 6 | 33% of 3 | -3.05% |
| 9 | ETH | Moving average 50/200 (slow) | $1,010.89 | $10.89 (+1.09%) | -1.69 pts | 8 | 75% of 4 | -2.87% |
| 10 | BTC | Breakout | $1,006.17 | $6.17 (+0.62%) | -5.05 pts | 17 | 38% of 8 | -5.31% |
| 11 | SOL | RSI buy the dip | $997.30 | $-2.70 (-0.27%) | -4.31 pts | 30 | 67% of 15 | -3.03% |
| 12 | XRP | Breakout | $996.57 | $-3.43 (-0.34%) | -4.62 pts | 17 | 25% of 8 | -4.27% |
| 13 | BTC | RSI buy the dip | $991.03 | $-8.97 (-0.90%) | -6.57 pts | 30 | 53% of 15 | -2.80% |
| 14 | ETH | RSI buy the dip | $988.89 | $-11.11 (-1.11%) | -3.89 pts | 29 | 50% of 14 | -2.96% |
| 15 | XRP | RSI buy the dip | $986.70 | $-13.30 (-1.33%) | -5.60 pts | 26 | 54% of 13 | -2.63% |
| 16 | BTC | Moving average 9/21 (fast) | $972.12 | $-27.88 (-2.79%) | -8.46 pts | 63 | 23% of 31 | -6.62% |
| 17 | ETH | Moving average 9/21 (fast) | $967.77 | $-32.23 (-3.22%) | -6.00 pts | 57 | 29% of 28 | -5.00% |
| 18 | ETH | Breakout | $966.17 | $-33.83 (-3.38%) | -6.16 pts | 22 | 27% of 11 | -4.51% |
| 19 | SOL | Moving average 9/21 (fast) | $962.04 | $-37.96 (-3.80%) | -7.84 pts | 59 | 24% of 29 | -5.25% |
| 20 | XRP | Moving average 9/21 (fast) | $956.57 | $-43.43 (-4.34%) | -8.62 pts | 61 | 17% of 30 | -5.82% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
