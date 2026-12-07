# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,905.51 | Moving average 50/200 (slow) | $17.58 (+1.76%) | +6.44% | 2026-12-07 02:04 |
| ETH | $1,453.69 | Moving average 50/200 (slow) | $14.94 (+1.49%) | +4.28% | 2026-12-07 02:04 |
| SOL | $61.48 | Breakout | $28.83 (+2.88%) | +4.29% | 2026-12-07 02:04 |
| XRP | $0.7774 | Moving average 50/200 (slow) | $7.36 (+0.74%) | +4.60% | 2026-12-07 02:04 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,064.43 | $64.43 (+6.44%) | - | 1 | - | -3.46% |
| 2 | XRP | Buy and hold (benchmark) | $1,045.96 | $45.96 (+4.60%) | - | 1 | - | -2.90% |
| 3 | SOL | Buy and hold (benchmark) | $1,042.94 | $42.94 (+4.29%) | - | 1 | - | -4.04% |
| 4 | ETH | Buy and hold (benchmark) | $1,042.80 | $42.80 (+4.28%) | - | 1 | - | -3.18% |
| 5 | SOL | Breakout | $1,028.83 | $28.83 (+2.88%) | -1.41 pts | 15 | 43% of 7 | -2.51% |
| 6 | SOL | Moving average 50/200 (slow) | $1,018.90 | $18.90 (+1.89%) | -2.40 pts | 8 | 50% of 4 | -3.58% |
| 7 | BTC | Moving average 50/200 (slow) | $1,017.58 | $17.58 (+1.76%) | -4.69 pts | 9 | 25% of 4 | -5.66% |
| 8 | ETH | Moving average 50/200 (slow) | $1,014.94 | $14.94 (+1.49%) | -2.79 pts | 9 | 75% of 4 | -2.87% |
| 9 | BTC | Breakout | $1,008.47 | $8.47 (+0.85%) | -5.60 pts | 19 | 33% of 9 | -5.31% |
| 10 | XRP | Moving average 50/200 (slow) | $1,007.36 | $7.36 (+0.74%) | -3.86 pts | 8 | 25% of 4 | -4.35% |
| 11 | SOL | RSI buy the dip | $1,000.37 | $0.37 (+0.04%) | -4.26 pts | 34 | 65% of 17 | -3.03% |
| 12 | ETH | RSI buy the dip | $998.64 | $-1.36 (-0.14%) | -4.42 pts | 32 | 56% of 16 | -2.96% |
| 13 | XRP | Breakout | $998.43 | $-1.57 (-0.16%) | -4.75 pts | 19 | 22% of 9 | -4.27% |
| 14 | BTC | RSI buy the dip | $991.44 | $-8.56 (-0.86%) | -7.30 pts | 32 | 56% of 16 | -3.12% |
| 15 | XRP | RSI buy the dip | $984.30 | $-15.70 (-1.57%) | -6.17 pts | 30 | 53% of 15 | -2.99% |
| 16 | BTC | Moving average 9/21 (fast) | $967.16 | $-32.84 (-3.28%) | -9.73 pts | 71 | 20% of 35 | -8.11% |
| 17 | ETH | Breakout | $964.97 | $-35.03 (-3.50%) | -7.78 pts | 25 | 25% of 12 | -5.27% |
| 18 | ETH | Moving average 9/21 (fast) | $963.43 | $-36.57 (-3.66%) | -7.94 pts | 67 | 24% of 33 | -6.32% |
| 19 | XRP | Moving average 9/21 (fast) | $944.35 | $-55.65 (-5.56%) | -10.16 pts | 69 | 15% of 34 | -7.54% |
| 20 | SOL | Moving average 9/21 (fast) | $944.05 | $-55.95 (-5.59%) | -9.89 pts | 67 | 21% of 33 | -7.72% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
