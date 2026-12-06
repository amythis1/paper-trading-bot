# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $43,970.38 | Moving average 50/200 (slow) | $0.60 (+0.06%) | -0.22% | 2026-12-06 08:27 |
| ETH | $1,398.59 | RSI buy the dip | $4.40 (+0.44%) | +0.33% | 2026-12-06 08:27 |
| SOL | $59.13 | RSI buy the dip | $4.71 (+0.47%) | +0.31% | 2026-12-06 08:27 |
| XRP | $0.7455 | RSI buy the dip | $2.97 (+0.30%) | +0.30% | 2026-12-06 08:27 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | SOL | RSI buy the dip | $1,004.71 | $4.71 (+0.47%) | +0.16 pts | 5 | 100% of 2 | -0.54% |
| 2 | ETH | RSI buy the dip | $1,004.40 | $4.40 (+0.44%) | +0.11 pts | 3 | 100% of 1 | -0.65% |
| 3 | ETH | Buy and hold (benchmark) | $1,003.28 | $3.28 (+0.33%) | - | 1 | - | -0.94% |
| 4 | SOL | Buy and hold (benchmark) | $1,003.07 | $3.07 (+0.31%) | - | 1 | - | -1.03% |
| 5 | XRP | Buy and hold (benchmark) | $1,003.04 | $3.04 (+0.30%) | - | 1 | - | -0.73% |
| 6 | XRP | RSI buy the dip | $1,002.97 | $2.97 (+0.30%) | -0.01 pts | 5 | 100% of 2 | -0.32% |
| 7 | SOL | Breakout | $1,002.90 | $2.90 (+0.29%) | -0.02 pts | 1 | - | -0.96% |
| 8 | XRP | Moving average 50/200 (slow) | $1,002.77 | $2.77 (+0.28%) | -0.03 pts | 1 | - | -0.71% |
| 9 | ETH | Moving average 50/200 (slow) | $1,001.58 | $1.58 (+0.16%) | -0.17 pts | 1 | - | -0.94% |
| 10 | BTC | Moving average 50/200 (slow) | $1,000.60 | $0.60 (+0.06%) | +0.28 pts | 1 | - | -0.19% |
| 11 | BTC | RSI buy the dip | $998.99 | $-1.01 (-0.10%) | +0.12 pts | 5 | 50% of 2 | -1.17% |
| 12 | SOL | Moving average 50/200 (slow) | $998.32 | $-1.68 (-0.17%) | -0.47 pts | 1 | - | -0.96% |
| 13 | BTC | Buy and hold (benchmark) | $997.83 | $-2.17 (-0.22%) | - | 1 | - | -1.47% |
| 14 | SOL | Moving average 9/21 (fast) | $993.98 | $-6.02 (-0.60%) | -0.91 pts | 6 | 33% of 3 | -1.31% |
| 15 | XRP | Moving average 9/21 (fast) | $993.75 | $-6.25 (-0.63%) | -0.93 pts | 8 | 25% of 4 | -1.15% |
| 16 | ETH | Breakout | $992.61 | $-7.39 (-0.74%) | -1.07 pts | 4 | 0% of 2 | -1.02% |
| 17 | XRP | Breakout | $991.05 | $-8.95 (-0.90%) | -1.20 pts | 4 | 0% of 2 | -0.92% |
| 18 | BTC | Breakout | $990.60 | $-9.40 (-0.94%) | -0.72 pts | 4 | 0% of 2 | -0.98% |
| 19 | BTC | Moving average 9/21 (fast) | $989.21 | $-10.79 (-1.08%) | -0.86 pts | 6 | 0% of 3 | -1.17% |
| 20 | ETH | Moving average 9/21 (fast) | $984.31 | $-15.69 (-1.57%) | -1.90 pts | 8 | 25% of 4 | -1.78% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
