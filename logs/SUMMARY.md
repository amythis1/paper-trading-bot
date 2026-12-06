# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,339.22 | Moving average 50/200 (slow) | $29.79 (+2.98%) | +5.16% | 2026-12-06 23:18 |
| ETH | $1,436.94 | Moving average 50/200 (slow) | $10.89 (+1.09%) | +3.08% | 2026-12-06 23:18 |
| SOL | $61.03 | Moving average 50/200 (slow) | $34.29 (+3.43%) | +3.53% | 2026-12-06 23:18 |
| XRP | $0.7690 | Moving average 50/200 (slow) | $19.89 (+1.99%) | +3.47% | 2026-12-06 23:18 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,051.58 | $51.58 (+5.16%) | - | 1 | - | -3.46% |
| 2 | SOL | Buy and hold (benchmark) | $1,035.30 | $35.30 (+3.53%) | - | 1 | - | -3.93% |
| 3 | XRP | Buy and hold (benchmark) | $1,034.65 | $34.65 (+3.47%) | - | 1 | - | -2.90% |
| 4 | SOL | Moving average 50/200 (slow) | $1,034.29 | $34.29 (+3.43%) | -0.10 pts | 6 | 67% of 3 | -2.93% |
| 5 | ETH | Buy and hold (benchmark) | $1,030.79 | $30.79 (+3.08%) | - | 1 | - | -2.87% |
| 6 | BTC | Moving average 50/200 (slow) | $1,029.79 | $29.79 (+2.98%) | -2.18 pts | 6 | 33% of 3 | -4.26% |
| 7 | SOL | Breakout | $1,026.38 | $26.38 (+2.64%) | -0.89 pts | 12 | 50% of 6 | -2.51% |
| 8 | XRP | Moving average 50/200 (slow) | $1,019.89 | $19.89 (+1.99%) | -1.48 pts | 6 | 33% of 3 | -3.05% |
| 9 | ETH | Moving average 50/200 (slow) | $1,010.89 | $10.89 (+1.09%) | -1.99 pts | 8 | 75% of 4 | -2.87% |
| 10 | BTC | Breakout | $1,001.30 | $1.30 (+0.13%) | -5.03 pts | 17 | 38% of 8 | -5.31% |
| 11 | SOL | RSI buy the dip | $997.30 | $-2.70 (-0.27%) | -3.80 pts | 30 | 67% of 15 | -3.03% |
| 12 | XRP | Breakout | $991.90 | $-8.10 (-0.81%) | -4.28 pts | 16 | 25% of 8 | -4.27% |
| 13 | BTC | RSI buy the dip | $991.03 | $-8.97 (-0.90%) | -6.06 pts | 30 | 53% of 15 | -2.80% |
| 14 | ETH | RSI buy the dip | $988.43 | $-11.57 (-1.16%) | -4.24 pts | 28 | 50% of 14 | -2.96% |
| 15 | XRP | RSI buy the dip | $986.70 | $-13.30 (-1.33%) | -4.80 pts | 26 | 54% of 13 | -2.63% |
| 16 | ETH | Moving average 9/21 (fast) | $985.54 | $-14.46 (-1.45%) | -4.52 pts | 51 | 32% of 25 | -3.32% |
| 17 | BTC | Moving average 9/21 (fast) | $983.26 | $-16.74 (-1.67%) | -6.83 pts | 57 | 21% of 28 | -6.17% |
| 18 | SOL | Moving average 9/21 (fast) | $972.60 | $-27.40 (-2.74%) | -6.27 pts | 53 | 27% of 26 | -4.42% |
| 19 | ETH | Breakout | $972.50 | $-27.50 (-2.75%) | -5.83 pts | 20 | 30% of 10 | -4.01% |
| 20 | XRP | Moving average 9/21 (fast) | $961.97 | $-38.03 (-3.80%) | -7.27 pts | 55 | 19% of 27 | -5.45% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
