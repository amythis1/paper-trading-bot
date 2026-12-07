# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,474.30 | Moving average 50/200 (slow) | $27.52 (+2.75%) | +5.46% | 2026-12-07 00:49 |
| ETH | $1,436.22 | Moving average 50/200 (slow) | $10.89 (+1.09%) | +3.03% | 2026-12-07 00:49 |
| SOL | $61.17 | Moving average 50/200 (slow) | $32.58 (+3.26%) | +3.77% | 2026-12-07 00:49 |
| XRP | $0.7733 | Moving average 50/200 (slow) | $15.72 (+1.57%) | +4.04% | 2026-12-07 00:49 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,054.65 | $54.65 (+5.46%) | - | 1 | - | -3.46% |
| 2 | XRP | Buy and hold (benchmark) | $1,040.44 | $40.44 (+4.04%) | - | 1 | - | -2.90% |
| 3 | SOL | Buy and hold (benchmark) | $1,037.68 | $37.68 (+3.77%) | - | 1 | - | -3.93% |
| 4 | SOL | Moving average 50/200 (slow) | $1,032.58 | $32.58 (+3.26%) | -0.51 pts | 7 | 67% of 3 | -2.93% |
| 5 | ETH | Buy and hold (benchmark) | $1,030.27 | $30.27 (+3.03%) | - | 1 | - | -2.87% |
| 6 | BTC | Moving average 50/200 (slow) | $1,027.52 | $27.52 (+2.75%) | -2.71 pts | 7 | 33% of 3 | -4.50% |
| 7 | SOL | Breakout | $1,021.31 | $21.31 (+2.13%) | -1.64 pts | 14 | 43% of 7 | -2.51% |
| 8 | XRP | Moving average 50/200 (slow) | $1,015.72 | $15.72 (+1.57%) | -2.47 pts | 7 | 33% of 3 | -3.35% |
| 9 | ETH | Moving average 50/200 (slow) | $1,010.89 | $10.89 (+1.09%) | -1.94 pts | 8 | 75% of 4 | -2.87% |
| 10 | BTC | Breakout | $1,004.21 | $4.21 (+0.42%) | -5.04 pts | 17 | 38% of 8 | -5.31% |
| 11 | SOL | RSI buy the dip | $997.30 | $-2.70 (-0.27%) | -4.04 pts | 30 | 67% of 15 | -3.03% |
| 12 | XRP | Breakout | $991.59 | $-8.41 (-0.84%) | -4.88 pts | 18 | 22% of 9 | -4.27% |
| 13 | ETH | RSI buy the dip | $991.27 | $-8.73 (-0.87%) | -3.90 pts | 29 | 50% of 14 | -2.96% |
| 14 | BTC | RSI buy the dip | $991.03 | $-8.97 (-0.90%) | -6.36 pts | 30 | 53% of 15 | -2.80% |
| 15 | XRP | RSI buy the dip | $987.50 | $-12.50 (-1.25%) | -5.29 pts | 27 | 54% of 13 | -2.63% |
| 16 | BTC | Moving average 9/21 (fast) | $966.18 | $-33.82 (-3.38%) | -8.85 pts | 65 | 22% of 32 | -7.03% |
| 17 | ETH | Moving average 9/21 (fast) | $965.92 | $-34.08 (-3.41%) | -6.44 pts | 61 | 27% of 30 | -5.29% |
| 18 | ETH | Breakout | $964.39 | $-35.61 (-3.56%) | -6.59 pts | 23 | 27% of 11 | -4.76% |
| 19 | SOL | Moving average 9/21 (fast) | $955.73 | $-44.27 (-4.43%) | -8.19 pts | 61 | 23% of 30 | -5.77% |
| 20 | XRP | Moving average 9/21 (fast) | $952.07 | $-47.93 (-4.79%) | -8.84 pts | 63 | 16% of 31 | -5.93% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
