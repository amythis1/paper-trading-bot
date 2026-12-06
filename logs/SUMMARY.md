# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $43,999.64 | Moving average 50/200 (slow) | $1.27 (+0.13%) | -0.15% | 2026-12-06 08:57 |
| ETH | $1,398.03 | RSI buy the dip | $5.36 (+0.54%) | +0.29% | 2026-12-06 08:57 |
| SOL | $59.00 | RSI buy the dip | $6.27 (+0.63%) | +0.09% | 2026-12-06 08:57 |
| XRP | $0.7429 | RSI buy the dip | $-0.53 (-0.05%) | -0.05% | 2026-12-06 08:57 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | SOL | RSI buy the dip | $1,006.27 | $6.27 (+0.63%) | +0.54 pts | 7 | 100% of 3 | -0.54% |
| 2 | ETH | RSI buy the dip | $1,005.36 | $5.36 (+0.54%) | +0.25 pts | 4 | 100% of 2 | -0.65% |
| 3 | ETH | Buy and hold (benchmark) | $1,002.87 | $2.87 (+0.29%) | - | 1 | - | -1.10% |
| 4 | BTC | Moving average 50/200 (slow) | $1,001.27 | $1.27 (+0.13%) | +0.28 pts | 1 | - | -0.40% |
| 5 | ETH | Moving average 50/200 (slow) | $1,001.18 | $1.18 (+0.12%) | -0.17 pts | 1 | - | -1.10% |
| 6 | SOL | Buy and hold (benchmark) | $1,000.87 | $0.87 (+0.09%) | - | 1 | - | -1.07% |
| 7 | BTC | RSI buy the dip | $999.61 | $-0.39 (-0.04%) | +0.11 pts | 6 | 67% of 3 | -1.17% |
| 8 | XRP | Buy and hold (benchmark) | $999.54 | $-0.46 (-0.05%) | - | 1 | - | -1.01% |
| 9 | XRP | RSI buy the dip | $999.47 | $-0.53 (-0.05%) | -0.01 pts | 5 | 100% of 2 | -0.52% |
| 10 | SOL | Breakout | $999.36 | $-0.64 (-0.06%) | -0.15 pts | 2 | 0% of 1 | -1.07% |
| 11 | XRP | Moving average 50/200 (slow) | $999.27 | $-0.73 (-0.07%) | -0.03 pts | 1 | - | -1.01% |
| 12 | BTC | Buy and hold (benchmark) | $998.49 | $-1.51 (-0.15%) | - | 1 | - | -1.47% |
| 13 | SOL | Moving average 50/200 (slow) | $996.13 | $-3.87 (-0.39%) | -0.47 pts | 1 | - | -1.07% |
| 14 | XRP | Moving average 9/21 (fast) | $993.75 | $-6.25 (-0.63%) | -0.58 pts | 8 | 25% of 4 | -1.15% |
| 15 | ETH | Breakout | $992.61 | $-7.39 (-0.74%) | -1.03 pts | 4 | 0% of 2 | -1.02% |
| 16 | XRP | Breakout | $991.05 | $-8.95 (-0.90%) | -0.85 pts | 4 | 0% of 2 | -0.92% |
| 17 | BTC | Breakout | $990.60 | $-9.40 (-0.94%) | -0.79 pts | 4 | 0% of 2 | -0.98% |
| 18 | SOL | Moving average 9/21 (fast) | $990.32 | $-9.68 (-0.97%) | -1.05 pts | 8 | 25% of 4 | -1.31% |
| 19 | BTC | Moving average 9/21 (fast) | $986.89 | $-13.11 (-1.31%) | -1.16 pts | 9 | 0% of 4 | -1.35% |
| 20 | ETH | Moving average 9/21 (fast) | $978.94 | $-21.06 (-2.11%) | -2.39 pts | 11 | 20% of 5 | -2.17% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
