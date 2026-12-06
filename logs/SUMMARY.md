# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,500.86 | Moving average 50/200 (slow) | $29.79 (+2.98%) | +5.53% | 2026-12-06 23:48 |
| ETH | $1,435.40 | Moving average 50/200 (slow) | $10.89 (+1.09%) | +2.97% | 2026-12-06 23:48 |
| SOL | $61.22 | Moving average 50/200 (slow) | $34.29 (+3.43%) | +3.85% | 2026-12-06 23:48 |
| XRP | $0.7695 | Moving average 50/200 (slow) | $19.89 (+1.99%) | +3.53% | 2026-12-06 23:48 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,055.25 | $55.25 (+5.53%) | - | 1 | - | -3.46% |
| 2 | SOL | Buy and hold (benchmark) | $1,038.53 | $38.53 (+3.85%) | - | 1 | - | -3.93% |
| 3 | XRP | Buy and hold (benchmark) | $1,035.33 | $35.33 (+3.53%) | - | 1 | - | -2.90% |
| 4 | SOL | Moving average 50/200 (slow) | $1,034.29 | $34.29 (+3.43%) | -0.42 pts | 6 | 67% of 3 | -2.93% |
| 5 | BTC | Moving average 50/200 (slow) | $1,029.79 | $29.79 (+2.98%) | -2.55 pts | 6 | 33% of 3 | -4.26% |
| 6 | ETH | Buy and hold (benchmark) | $1,029.68 | $29.68 (+2.97%) | - | 1 | - | -2.87% |
| 7 | SOL | Breakout | $1,025.69 | $25.69 (+2.57%) | -1.28 pts | 13 | 50% of 6 | -2.51% |
| 8 | XRP | Moving average 50/200 (slow) | $1,019.89 | $19.89 (+1.99%) | -1.54 pts | 6 | 33% of 3 | -3.05% |
| 9 | ETH | Moving average 50/200 (slow) | $1,010.89 | $10.89 (+1.09%) | -1.88 pts | 8 | 75% of 4 | -2.87% |
| 10 | BTC | Breakout | $1,004.79 | $4.79 (+0.48%) | -5.05 pts | 17 | 38% of 8 | -5.31% |
| 11 | SOL | RSI buy the dip | $997.30 | $-2.70 (-0.27%) | -4.12 pts | 30 | 67% of 15 | -3.03% |
| 12 | XRP | Breakout | $991.90 | $-8.10 (-0.81%) | -4.34 pts | 16 | 25% of 8 | -4.27% |
| 13 | BTC | RSI buy the dip | $991.03 | $-8.97 (-0.90%) | -6.42 pts | 30 | 53% of 15 | -2.80% |
| 14 | ETH | RSI buy the dip | $990.71 | $-9.29 (-0.93%) | -3.90 pts | 29 | 50% of 14 | -2.96% |
| 15 | XRP | RSI buy the dip | $986.70 | $-13.30 (-1.33%) | -4.86 pts | 26 | 54% of 13 | -2.63% |
| 16 | BTC | Moving average 9/21 (fast) | $976.02 | $-23.98 (-2.40%) | -7.92 pts | 61 | 23% of 30 | -6.17% |
| 17 | ETH | Moving average 9/21 (fast) | $975.59 | $-24.41 (-2.44%) | -5.41 pts | 54 | 30% of 27 | -4.06% |
| 18 | ETH | Breakout | $966.17 | $-33.83 (-3.38%) | -6.35 pts | 22 | 27% of 11 | -4.51% |
| 19 | SOL | Moving average 9/21 (fast) | $964.43 | $-35.57 (-3.56%) | -7.41 pts | 57 | 25% of 28 | -4.91% |
| 20 | XRP | Moving average 9/21 (fast) | $955.14 | $-44.86 (-4.49%) | -8.02 pts | 59 | 17% of 29 | -5.63% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
