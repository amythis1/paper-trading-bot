# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,079.23 | Moving average 50/200 (slow) | $42.94 (+4.29%) | +4.57% | 2026-12-06 19:17 |
| ETH | $1,442.71 | Moving average 50/200 (slow) | $19.83 (+1.98%) | +3.49% | 2026-12-06 19:17 |
| SOL | $61.61 | Moving average 50/200 (slow) | $41.05 (+4.11%) | +4.51% | 2026-12-06 19:17 |
| XRP | $0.7684 | Moving average 50/200 (slow) | $30.14 (+3.01%) | +3.38% | 2026-12-06 19:17 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,045.68 | $45.68 (+4.57%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,045.14 | $45.14 (+4.51%) | - | 1 | - | -2.93% |
| 3 | BTC | Moving average 50/200 (slow) | $1,042.94 | $42.94 (+4.29%) | -0.27 pts | 4 | 50% of 2 | -3.31% |
| 4 | SOL | Moving average 50/200 (slow) | $1,041.05 | $41.05 (+4.11%) | -0.41 pts | 4 | 100% of 2 | -2.93% |
| 5 | ETH | Buy and hold (benchmark) | $1,034.92 | $34.92 (+3.49%) | - | 1 | - | -2.87% |
| 6 | XRP | Buy and hold (benchmark) | $1,033.85 | $33.85 (+3.38%) | - | 1 | - | -2.41% |
| 7 | XRP | Moving average 50/200 (slow) | $1,030.14 | $30.14 (+3.01%) | -0.37 pts | 4 | 50% of 2 | -2.41% |
| 8 | SOL | Breakout | $1,026.61 | $26.61 (+2.66%) | -1.85 pts | 10 | 60% of 5 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,019.83 | $19.83 (+1.98%) | -1.51 pts | 6 | 100% of 3 | -2.87% |
| 10 | SOL | RSI buy the dip | $1,002.46 | $2.46 (+0.25%) | -4.27 pts | 23 | 73% of 11 | -1.86% |
| 11 | BTC | RSI buy the dip | $1,002.45 | $2.45 (+0.24%) | -4.32 pts | 27 | 54% of 13 | -1.17% |
| 12 | ETH | RSI buy the dip | $999.34 | $-0.66 (-0.07%) | -3.56 pts | 22 | 55% of 11 | -2.05% |
| 13 | BTC | Breakout | $995.99 | $-4.01 (-0.40%) | -4.97 pts | 14 | 29% of 7 | -5.21% |
| 14 | XRP | RSI buy the dip | $994.26 | $-5.74 (-0.57%) | -3.96 pts | 23 | 64% of 11 | -1.79% |
| 15 | ETH | Moving average 9/21 (fast) | $993.32 | $-6.68 (-0.67%) | -4.16 pts | 40 | 30% of 20 | -3.08% |
| 16 | SOL | Moving average 9/21 (fast) | $992.94 | $-7.06 (-0.71%) | -5.22 pts | 40 | 30% of 20 | -2.60% |
| 17 | XRP | Breakout | $987.11 | $-12.89 (-1.29%) | -4.67 pts | 14 | 14% of 7 | -4.09% |
| 18 | BTC | Moving average 9/21 (fast) | $980.44 | $-19.56 (-1.96%) | -6.52 pts | 46 | 22% of 23 | -5.66% |
| 19 | ETH | Breakout | $976.82 | $-23.18 (-2.32%) | -5.81 pts | 17 | 38% of 8 | -3.46% |
| 20 | XRP | Moving average 9/21 (fast) | $957.93 | $-42.07 (-4.21%) | -7.59 pts | 46 | 17% of 23 | -5.35% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
