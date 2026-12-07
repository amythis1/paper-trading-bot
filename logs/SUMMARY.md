# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $45,926.26 | Moving average 50/200 (slow) | $15.40 (+1.54%) | +4.22% | 2026-12-07 01:04 |
| ETH | $1,421.73 | Moving average 50/200 (slow) | $10.89 (+1.09%) | +1.99% | 2026-12-07 01:04 |
| SOL | $60.42 | Breakout | $21.31 (+2.13%) | +2.50% | 2026-12-07 01:04 |
| XRP | $0.7645 | Moving average 50/200 (slow) | $4.16 (+0.42%) | +2.86% | 2026-12-07 01:04 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,042.21 | $42.21 (+4.22%) | - | 1 | - | -3.46% |
| 2 | XRP | Buy and hold (benchmark) | $1,028.60 | $28.60 (+2.86%) | - | 1 | - | -2.90% |
| 3 | SOL | Buy and hold (benchmark) | $1,024.95 | $24.95 (+2.50%) | - | 1 | - | -3.97% |
| 4 | SOL | Breakout | $1,021.31 | $21.31 (+2.13%) | -0.36 pts | 14 | 43% of 7 | -2.51% |
| 5 | ETH | Buy and hold (benchmark) | $1,019.87 | $19.87 (+1.99%) | - | 1 | - | -2.95% |
| 6 | SOL | Moving average 50/200 (slow) | $1,018.90 | $18.90 (+1.89%) | -0.61 pts | 8 | 50% of 4 | -3.58% |
| 7 | BTC | Moving average 50/200 (slow) | $1,015.40 | $15.40 (+1.54%) | -2.68 pts | 7 | 33% of 3 | -5.60% |
| 8 | ETH | Moving average 50/200 (slow) | $1,010.89 | $10.89 (+1.09%) | -0.90 pts | 8 | 75% of 4 | -2.87% |
| 9 | XRP | Moving average 50/200 (slow) | $1,004.16 | $4.16 (+0.42%) | -2.44 pts | 7 | 33% of 3 | -4.28% |
| 10 | BTC | Breakout | $1,001.58 | $1.58 (+0.16%) | -4.06 pts | 18 | 33% of 9 | -5.31% |
| 11 | XRP | Breakout | $991.59 | $-8.41 (-0.84%) | -3.70 pts | 18 | 22% of 9 | -4.27% |
| 12 | ETH | RSI buy the dip | $989.12 | $-10.88 (-1.09%) | -3.08 pts | 31 | 53% of 15 | -2.96% |
| 13 | SOL | RSI buy the dip | $988.77 | $-11.23 (-1.12%) | -3.62 pts | 31 | 67% of 15 | -3.03% |
| 14 | BTC | RSI buy the dip | $982.40 | $-17.60 (-1.76%) | -5.98 pts | 31 | 53% of 15 | -3.06% |
| 15 | XRP | RSI buy the dip | $976.26 | $-23.74 (-2.37%) | -5.23 pts | 27 | 54% of 13 | -2.92% |
| 16 | BTC | Moving average 9/21 (fast) | $967.37 | $-32.63 (-3.26%) | -7.48 pts | 66 | 21% of 33 | -7.03% |
| 17 | ETH | Moving average 9/21 (fast) | $961.86 | $-38.14 (-3.81%) | -5.80 pts | 62 | 26% of 31 | -5.41% |
| 18 | ETH | Breakout | $959.48 | $-40.52 (-4.05%) | -6.04 pts | 24 | 25% of 12 | -5.17% |
| 19 | SOL | Moving average 9/21 (fast) | $950.88 | $-49.12 (-4.91%) | -7.41 pts | 62 | 23% of 31 | -6.24% |
| 20 | XRP | Moving average 9/21 (fast) | $947.30 | $-52.70 (-5.27%) | -8.13 pts | 64 | 16% of 32 | -6.40% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
