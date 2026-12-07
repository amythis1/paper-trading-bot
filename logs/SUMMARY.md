# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $47,040.46 | Moving average 50/200 (slow) | $20.51 (+2.05%) | +6.75% | 2026-12-07 03:16 |
| ETH | $1,467.70 | Moving average 50/200 (slow) | $24.72 (+2.47%) | +5.29% | 2026-12-07 03:16 |
| SOL | $61.52 | Moving average 50/200 (slow) | $18.71 (+1.87%) | +4.36% | 2026-12-07 03:16 |
| XRP | $0.7784 | Moving average 50/200 (slow) | $9.07 (+0.91%) | +4.73% | 2026-12-07 03:16 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,067.50 | $67.50 (+6.75%) | - | 1 | - | -3.46% |
| 2 | ETH | Buy and hold (benchmark) | $1,052.85 | $52.85 (+5.29%) | - | 1 | - | -3.18% |
| 3 | XRP | Buy and hold (benchmark) | $1,047.30 | $47.30 (+4.73%) | - | 1 | - | -2.90% |
| 4 | SOL | Buy and hold (benchmark) | $1,043.61 | $43.61 (+4.36%) | - | 1 | - | -4.04% |
| 5 | ETH | Moving average 50/200 (slow) | $1,024.72 | $24.72 (+2.47%) | -2.81 pts | 9 | 75% of 4 | -2.87% |
| 6 | BTC | Moving average 50/200 (slow) | $1,020.51 | $20.51 (+2.05%) | -4.70 pts | 9 | 25% of 4 | -5.81% |
| 7 | SOL | Moving average 50/200 (slow) | $1,018.71 | $18.71 (+1.87%) | -2.49 pts | 9 | 50% of 4 | -3.80% |
| 8 | SOL | Breakout | $1,017.17 | $17.17 (+1.72%) | -2.64 pts | 17 | 50% of 8 | -2.51% |
| 9 | BTC | Breakout | $1,011.37 | $11.37 (+1.14%) | -5.61 pts | 19 | 33% of 9 | -5.31% |
| 10 | XRP | Moving average 50/200 (slow) | $1,009.07 | $9.07 (+0.91%) | -3.82 pts | 9 | 25% of 4 | -4.35% |
| 11 | SOL | RSI buy the dip | $1,000.51 | $0.51 (+0.05%) | -4.31 pts | 35 | 65% of 17 | -3.03% |
| 12 | ETH | RSI buy the dip | $999.41 | $-0.59 (-0.06%) | -5.34 pts | 33 | 56% of 16 | -2.96% |
| 13 | BTC | RSI buy the dip | $991.42 | $-8.58 (-0.86%) | -7.61 pts | 33 | 56% of 16 | -3.12% |
| 14 | XRP | RSI buy the dip | $989.44 | $-10.56 (-1.06%) | -5.79 pts | 33 | 56% of 16 | -2.99% |
| 15 | XRP | Breakout | $987.03 | $-12.97 (-1.30%) | -6.03 pts | 21 | 30% of 10 | -4.32% |
| 16 | ETH | Breakout | $974.27 | $-25.73 (-2.57%) | -7.86 pts | 25 | 25% of 12 | -5.27% |
| 17 | BTC | Moving average 9/21 (fast) | $965.93 | $-34.07 (-3.41%) | -10.16 pts | 76 | 21% of 38 | -8.11% |
| 18 | ETH | Moving average 9/21 (fast) | $964.90 | $-35.10 (-3.51%) | -8.79 pts | 70 | 29% of 35 | -6.32% |
| 19 | SOL | Moving average 9/21 (fast) | $941.53 | $-58.47 (-5.85%) | -10.21 pts | 70 | 23% of 35 | -7.72% |
| 20 | XRP | Moving average 9/21 (fast) | $939.47 | $-60.53 (-6.05%) | -10.78 pts | 72 | 17% of 36 | -7.54% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
