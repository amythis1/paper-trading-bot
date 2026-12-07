# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,612.97 | Moving average 50/200 (slow) | $30.59 (+3.06%) | +5.78% | 2026-12-07 00:34 |
| ETH | $1,434.64 | Moving average 50/200 (slow) | $10.89 (+1.09%) | +2.91% | 2026-12-07 00:34 |
| SOL | $61.18 | Moving average 50/200 (slow) | $34.29 (+3.43%) | +3.78% | 2026-12-07 00:34 |
| XRP | $0.7739 | Moving average 50/200 (slow) | $16.51 (+1.65%) | +4.12% | 2026-12-07 00:34 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,057.79 | $57.79 (+5.78%) | - | 1 | - | -3.46% |
| 2 | XRP | Buy and hold (benchmark) | $1,041.25 | $41.25 (+4.12%) | - | 1 | - | -2.90% |
| 3 | SOL | Buy and hold (benchmark) | $1,037.85 | $37.85 (+3.78%) | - | 1 | - | -3.93% |
| 4 | SOL | Moving average 50/200 (slow) | $1,034.29 | $34.29 (+3.43%) | -0.36 pts | 6 | 67% of 3 | -2.93% |
| 5 | BTC | Moving average 50/200 (slow) | $1,030.59 | $30.59 (+3.06%) | -2.72 pts | 7 | 33% of 3 | -4.50% |
| 6 | ETH | Buy and hold (benchmark) | $1,029.14 | $29.14 (+2.91%) | - | 1 | - | -2.87% |
| 7 | SOL | Breakout | $1,021.31 | $21.31 (+2.13%) | -1.65 pts | 14 | 43% of 7 | -2.51% |
| 8 | XRP | Moving average 50/200 (slow) | $1,016.51 | $16.51 (+1.65%) | -2.47 pts | 7 | 33% of 3 | -3.32% |
| 9 | ETH | Moving average 50/200 (slow) | $1,010.89 | $10.89 (+1.09%) | -1.82 pts | 8 | 75% of 4 | -2.87% |
| 10 | BTC | Breakout | $1,007.21 | $7.21 (+0.72%) | -5.06 pts | 17 | 38% of 8 | -5.31% |
| 11 | SOL | RSI buy the dip | $997.30 | $-2.70 (-0.27%) | -4.06 pts | 30 | 67% of 15 | -3.03% |
| 12 | XRP | Breakout | $995.15 | $-4.85 (-0.48%) | -4.61 pts | 17 | 25% of 8 | -4.27% |
| 13 | BTC | RSI buy the dip | $991.03 | $-8.97 (-0.90%) | -6.68 pts | 30 | 53% of 15 | -2.80% |
| 14 | ETH | RSI buy the dip | $990.18 | $-9.82 (-0.98%) | -3.90 pts | 29 | 50% of 14 | -2.96% |
| 15 | XRP | RSI buy the dip | $986.70 | $-13.30 (-1.33%) | -5.46 pts | 26 | 54% of 13 | -2.63% |
| 16 | BTC | Moving average 9/21 (fast) | $969.94 | $-30.06 (-3.01%) | -8.79 pts | 64 | 22% of 32 | -6.67% |
| 17 | ETH | Breakout | $966.17 | $-33.83 (-3.38%) | -6.30 pts | 22 | 27% of 11 | -4.51% |
| 18 | ETH | Moving average 9/21 (fast) | $964.12 | $-35.88 (-3.59%) | -6.50 pts | 60 | 27% of 30 | -5.19% |
| 19 | SOL | Moving average 9/21 (fast) | $959.82 | $-40.18 (-4.02%) | -7.80 pts | 60 | 23% of 30 | -5.36% |
| 20 | XRP | Moving average 9/21 (fast) | $953.02 | $-46.98 (-4.70%) | -8.82 pts | 62 | 16% of 31 | -5.84% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
