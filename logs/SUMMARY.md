# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $45,956.90 | Moving average 50/200 (slow) | $29.79 (+2.98%) | +4.29% | 2026-12-06 23:03 |
| ETH | $1,428.60 | Moving average 50/200 (slow) | $10.89 (+1.09%) | +2.48% | 2026-12-06 23:03 |
| SOL | $60.62 | Moving average 50/200 (slow) | $34.29 (+3.43%) | +2.83% | 2026-12-06 23:03 |
| XRP | $0.7648 | Moving average 50/200 (slow) | $19.89 (+1.99%) | +2.90% | 2026-12-06 23:03 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,042.91 | $42.91 (+4.29%) | - | 1 | - | -3.46% |
| 2 | SOL | Moving average 50/200 (slow) | $1,034.29 | $34.29 (+3.43%) | +0.59 pts | 6 | 67% of 3 | -2.93% |
| 3 | BTC | Moving average 50/200 (slow) | $1,029.79 | $29.79 (+2.98%) | -1.31 pts | 6 | 33% of 3 | -4.26% |
| 4 | XRP | Buy and hold (benchmark) | $1,029.00 | $29.00 (+2.90%) | - | 1 | - | -2.90% |
| 5 | SOL | Buy and hold (benchmark) | $1,028.35 | $28.35 (+2.83%) | - | 1 | - | -3.93% |
| 6 | SOL | Breakout | $1,026.38 | $26.38 (+2.64%) | -0.20 pts | 12 | 50% of 6 | -2.51% |
| 7 | ETH | Buy and hold (benchmark) | $1,024.80 | $24.80 (+2.48%) | - | 1 | - | -2.87% |
| 8 | XRP | Moving average 50/200 (slow) | $1,019.89 | $19.89 (+1.99%) | -0.91 pts | 6 | 33% of 3 | -3.05% |
| 9 | ETH | Moving average 50/200 (slow) | $1,010.89 | $10.89 (+1.09%) | -1.39 pts | 8 | 75% of 4 | -2.87% |
| 10 | BTC | Breakout | $1,002.02 | $2.02 (+0.20%) | -4.09 pts | 16 | 38% of 8 | -5.31% |
| 11 | XRP | Breakout | $991.90 | $-8.10 (-0.81%) | -3.71 pts | 16 | 25% of 8 | -4.27% |
| 12 | BTC | RSI buy the dip | $991.03 | $-8.97 (-0.90%) | -5.19 pts | 30 | 53% of 15 | -2.80% |
| 13 | SOL | RSI buy the dip | $990.61 | $-9.39 (-0.94%) | -3.77 pts | 29 | 71% of 14 | -3.03% |
| 14 | ETH | RSI buy the dip | $986.05 | $-13.95 (-1.39%) | -3.87 pts | 27 | 54% of 13 | -2.96% |
| 15 | ETH | Moving average 9/21 (fast) | $984.15 | $-15.85 (-1.58%) | -4.07 pts | 50 | 32% of 25 | -3.22% |
| 16 | XRP | RSI buy the dip | $981.14 | $-18.86 (-1.89%) | -4.79 pts | 25 | 58% of 12 | -2.63% |
| 17 | BTC | Moving average 9/21 (fast) | $975.15 | $-24.85 (-2.49%) | -6.78 pts | 57 | 21% of 28 | -6.17% |
| 18 | ETH | Breakout | $972.50 | $-27.50 (-2.75%) | -5.23 pts | 20 | 30% of 10 | -4.01% |
| 19 | SOL | Moving average 9/21 (fast) | $970.38 | $-29.62 (-2.96%) | -5.80 pts | 52 | 27% of 26 | -4.32% |
| 20 | XRP | Moving average 9/21 (fast) | $960.93 | $-39.07 (-3.91%) | -6.81 pts | 54 | 19% of 27 | -5.45% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
