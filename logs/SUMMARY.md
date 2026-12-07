# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $47,105.34 | Moving average 50/200 (slow) | $21.92 (+2.19%) | +6.90% | 2026-12-07 02:19 |
| ETH | $1,460.91 | Moving average 50/200 (slow) | $19.98 (+2.00%) | +4.80% | 2026-12-07 02:19 |
| SOL | $61.87 | Breakout | $35.35 (+3.54%) | +4.96% | 2026-12-07 02:19 |
| XRP | $0.7823 | Moving average 50/200 (slow) | $14.13 (+1.41%) | +5.25% | 2026-12-07 02:19 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,068.97 | $68.97 (+6.90%) | - | 1 | - | -3.46% |
| 2 | XRP | Buy and hold (benchmark) | $1,052.55 | $52.55 (+5.25%) | - | 1 | - | -2.90% |
| 3 | SOL | Buy and hold (benchmark) | $1,049.55 | $49.55 (+4.96%) | - | 1 | - | -4.04% |
| 4 | ETH | Buy and hold (benchmark) | $1,047.98 | $47.98 (+4.80%) | - | 1 | - | -3.18% |
| 5 | SOL | Breakout | $1,035.35 | $35.35 (+3.54%) | -1.42 pts | 15 | 43% of 7 | -2.51% |
| 6 | SOL | Moving average 50/200 (slow) | $1,024.50 | $24.50 (+2.45%) | -2.50 pts | 9 | 50% of 4 | -3.67% |
| 7 | BTC | Moving average 50/200 (slow) | $1,021.92 | $21.92 (+2.19%) | -4.70 pts | 9 | 25% of 4 | -5.81% |
| 8 | ETH | Moving average 50/200 (slow) | $1,019.98 | $19.98 (+2.00%) | -2.80 pts | 9 | 75% of 4 | -2.87% |
| 9 | XRP | Moving average 50/200 (slow) | $1,014.13 | $14.13 (+1.41%) | -3.84 pts | 9 | 25% of 4 | -4.35% |
| 10 | BTC | Breakout | $1,012.77 | $12.77 (+1.28%) | -5.62 pts | 19 | 33% of 9 | -5.31% |
| 11 | XRP | Breakout | $1,004.73 | $4.73 (+0.47%) | -4.78 pts | 19 | 22% of 9 | -4.27% |
| 12 | SOL | RSI buy the dip | $1,000.37 | $0.37 (+0.04%) | -4.92 pts | 34 | 65% of 17 | -3.03% |
| 13 | ETH | RSI buy the dip | $998.64 | $-1.36 (-0.14%) | -4.93 pts | 32 | 56% of 16 | -2.96% |
| 14 | BTC | RSI buy the dip | $991.44 | $-8.56 (-0.86%) | -7.75 pts | 32 | 56% of 16 | -3.12% |
| 15 | XRP | RSI buy the dip | $984.30 | $-15.70 (-1.57%) | -6.83 pts | 30 | 53% of 15 | -2.99% |
| 16 | BTC | Moving average 9/21 (fast) | $971.28 | $-28.72 (-2.87%) | -9.77 pts | 71 | 20% of 35 | -8.11% |
| 17 | ETH | Breakout | $969.76 | $-30.24 (-3.02%) | -7.82 pts | 25 | 25% of 12 | -5.27% |
| 18 | ETH | Moving average 9/21 (fast) | $968.22 | $-31.78 (-3.18%) | -7.98 pts | 67 | 24% of 33 | -6.32% |
| 19 | XRP | Moving average 9/21 (fast) | $950.30 | $-49.70 (-4.97%) | -10.22 pts | 69 | 15% of 34 | -7.54% |
| 20 | SOL | Moving average 9/21 (fast) | $950.04 | $-49.96 (-5.00%) | -9.95 pts | 67 | 21% of 33 | -7.72% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
