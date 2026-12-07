# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,430.94 | Moving average 50/200 (slow) | $29.79 (+2.98%) | +5.37% | 2026-12-07 00:03 |
| ETH | $1,429.99 | Moving average 50/200 (slow) | $10.89 (+1.09%) | +2.58% | 2026-12-07 00:03 |
| SOL | $61.15 | Moving average 50/200 (slow) | $34.29 (+3.43%) | +3.73% | 2026-12-07 00:03 |
| XRP | $0.7692 | Moving average 50/200 (slow) | $19.89 (+1.99%) | +3.49% | 2026-12-07 00:03 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,053.66 | $53.66 (+5.37%) | - | 1 | - | -3.46% |
| 2 | SOL | Buy and hold (benchmark) | $1,037.34 | $37.34 (+3.73%) | - | 1 | - | -3.93% |
| 3 | XRP | Buy and hold (benchmark) | $1,034.92 | $34.92 (+3.49%) | - | 1 | - | -2.90% |
| 4 | SOL | Moving average 50/200 (slow) | $1,034.29 | $34.29 (+3.43%) | -0.30 pts | 6 | 67% of 3 | -2.93% |
| 5 | BTC | Moving average 50/200 (slow) | $1,029.79 | $29.79 (+2.98%) | -2.39 pts | 6 | 33% of 3 | -4.26% |
| 6 | ETH | Buy and hold (benchmark) | $1,025.80 | $25.80 (+2.58%) | - | 1 | - | -2.87% |
| 7 | SOL | Breakout | $1,024.51 | $24.51 (+2.45%) | -1.28 pts | 13 | 50% of 6 | -2.51% |
| 8 | XRP | Moving average 50/200 (slow) | $1,019.89 | $19.89 (+1.99%) | -1.50 pts | 6 | 33% of 3 | -3.05% |
| 9 | ETH | Moving average 50/200 (slow) | $1,010.89 | $10.89 (+1.09%) | -1.49 pts | 8 | 75% of 4 | -2.87% |
| 10 | BTC | Breakout | $1,003.28 | $3.28 (+0.33%) | -5.04 pts | 17 | 38% of 8 | -5.31% |
| 11 | SOL | RSI buy the dip | $997.30 | $-2.70 (-0.27%) | -4.00 pts | 30 | 67% of 15 | -3.03% |
| 12 | BTC | RSI buy the dip | $991.03 | $-8.97 (-0.90%) | -6.26 pts | 30 | 53% of 15 | -2.80% |
| 13 | XRP | Breakout | $989.11 | $-10.89 (-1.09%) | -4.58 pts | 17 | 25% of 8 | -4.27% |
| 14 | ETH | RSI buy the dip | $986.97 | $-13.03 (-1.30%) | -3.88 pts | 29 | 50% of 14 | -2.96% |
| 15 | XRP | RSI buy the dip | $986.70 | $-13.30 (-1.33%) | -4.82 pts | 26 | 54% of 13 | -2.63% |
| 16 | BTC | Moving average 9/21 (fast) | $974.55 | $-25.45 (-2.54%) | -7.91 pts | 61 | 23% of 30 | -6.29% |
| 17 | ETH | Moving average 9/21 (fast) | $969.94 | $-30.06 (-3.01%) | -5.59 pts | 56 | 29% of 28 | -4.62% |
| 18 | ETH | Breakout | $966.17 | $-33.83 (-3.38%) | -5.96 pts | 22 | 27% of 11 | -4.51% |
| 19 | SOL | Moving average 9/21 (fast) | $963.33 | $-36.67 (-3.67%) | -7.40 pts | 57 | 25% of 28 | -5.09% |
| 20 | XRP | Moving average 9/21 (fast) | $954.77 | $-45.23 (-4.52%) | -8.02 pts | 59 | 17% of 29 | -5.73% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
