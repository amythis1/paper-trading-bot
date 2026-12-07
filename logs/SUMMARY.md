# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,228.83 | Moving average 50/200 (slow) | $18.60 (+1.86%) | +4.91% | 2026-12-07 01:34 |
| ETH | $1,434.50 | Moving average 50/200 (slow) | $10.89 (+1.09%) | +2.90% | 2026-12-07 01:34 |
| SOL | $60.75 | Breakout | $21.31 (+2.13%) | +3.06% | 2026-12-07 01:34 |
| XRP | $0.7686 | Moving average 50/200 (slow) | $7.36 (+0.74%) | +3.41% | 2026-12-07 01:34 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,049.08 | $49.08 (+4.91%) | - | 1 | - | -3.46% |
| 2 | XRP | Buy and hold (benchmark) | $1,034.12 | $34.12 (+3.41%) | - | 1 | - | -2.90% |
| 3 | SOL | Buy and hold (benchmark) | $1,030.55 | $30.55 (+3.06%) | - | 1 | - | -4.04% |
| 4 | ETH | Buy and hold (benchmark) | $1,029.04 | $29.04 (+2.90%) | - | 1 | - | -3.18% |
| 5 | SOL | Breakout | $1,021.31 | $21.31 (+2.13%) | -0.92 pts | 14 | 43% of 7 | -2.51% |
| 6 | SOL | Moving average 50/200 (slow) | $1,018.90 | $18.90 (+1.89%) | -1.17 pts | 8 | 50% of 4 | -3.58% |
| 7 | BTC | Moving average 50/200 (slow) | $1,018.60 | $18.60 (+1.86%) | -3.05 pts | 8 | 25% of 4 | -5.66% |
| 8 | ETH | Moving average 50/200 (slow) | $1,010.89 | $10.89 (+1.09%) | -1.81 pts | 8 | 75% of 4 | -2.87% |
| 9 | XRP | Moving average 50/200 (slow) | $1,007.36 | $7.36 (+0.74%) | -2.68 pts | 8 | 25% of 4 | -4.35% |
| 10 | BTC | Breakout | $1,001.58 | $1.58 (+0.16%) | -4.75 pts | 18 | 33% of 9 | -5.31% |
| 11 | ETH | RSI buy the dip | $998.64 | $-1.36 (-0.14%) | -3.04 pts | 32 | 56% of 16 | -2.96% |
| 12 | SOL | RSI buy the dip | $998.41 | $-1.59 (-0.16%) | -3.21 pts | 33 | 62% of 16 | -3.03% |
| 13 | XRP | Breakout | $991.59 | $-8.41 (-0.84%) | -4.25 pts | 18 | 22% of 9 | -4.27% |
| 14 | BTC | RSI buy the dip | $991.44 | $-8.56 (-0.86%) | -5.76 pts | 32 | 56% of 16 | -3.12% |
| 15 | XRP | RSI buy the dip | $981.92 | $-18.08 (-1.81%) | -5.22 pts | 28 | 50% of 14 | -2.99% |
| 16 | BTC | Moving average 9/21 (fast) | $959.64 | $-40.36 (-4.04%) | -8.94 pts | 68 | 21% of 34 | -7.80% |
| 17 | ETH | Breakout | $959.48 | $-40.52 (-4.05%) | -6.96 pts | 24 | 25% of 12 | -5.17% |
| 18 | ETH | Moving average 9/21 (fast) | $955.11 | $-44.89 (-4.49%) | -7.39 pts | 65 | 25% of 32 | -6.18% |
| 19 | SOL | Moving average 9/21 (fast) | $944.46 | $-55.54 (-5.55%) | -8.61 pts | 64 | 22% of 32 | -6.98% |
| 20 | XRP | Moving average 9/21 (fast) | $942.95 | $-57.05 (-5.70%) | -9.12 pts | 66 | 15% of 33 | -7.00% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
