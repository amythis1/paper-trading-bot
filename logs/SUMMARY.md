# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $43,954.36 | Moving average 50/200 (slow) | $0.24 (+0.02%) | -0.25% | 2026-12-06 08:42 |
| ETH | $1,397.38 | RSI buy the dip | $3.53 (+0.35%) | +0.24% | 2026-12-06 08:42 |
| SOL | $59.06 | RSI buy the dip | $5.91 (+0.59%) | +0.19% | 2026-12-06 08:42 |
| XRP | $0.7442 | RSI buy the dip | $1.22 (+0.12%) | +0.13% | 2026-12-06 08:42 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | SOL | RSI buy the dip | $1,005.91 | $5.91 (+0.59%) | +0.40 pts | 6 | 100% of 3 | -0.54% |
| 2 | ETH | RSI buy the dip | $1,003.53 | $3.53 (+0.35%) | +0.11 pts | 3 | 100% of 1 | -0.65% |
| 3 | ETH | Buy and hold (benchmark) | $1,002.41 | $2.41 (+0.24%) | - | 1 | - | -1.10% |
| 4 | SOL | Buy and hold (benchmark) | $1,001.88 | $1.88 (+0.19%) | - | 1 | - | -1.03% |
| 5 | SOL | Breakout | $1,001.71 | $1.71 (+0.17%) | -0.02 pts | 1 | - | -0.96% |
| 6 | XRP | Buy and hold (benchmark) | $1,001.29 | $1.29 (+0.13%) | - | 1 | - | -0.87% |
| 7 | XRP | RSI buy the dip | $1,001.22 | $1.22 (+0.12%) | -0.01 pts | 5 | 100% of 2 | -0.37% |
| 8 | XRP | Moving average 50/200 (slow) | $1,001.02 | $1.02 (+0.10%) | -0.03 pts | 1 | - | -0.87% |
| 9 | ETH | Moving average 50/200 (slow) | $1,000.71 | $0.71 (+0.07%) | -0.17 pts | 1 | - | -1.10% |
| 10 | BTC | Moving average 50/200 (slow) | $1,000.24 | $0.24 (+0.02%) | +0.28 pts | 1 | - | -0.40% |
| 11 | BTC | RSI buy the dip | $999.61 | $-0.39 (-0.04%) | +0.21 pts | 6 | 67% of 3 | -1.17% |
| 12 | BTC | Buy and hold (benchmark) | $997.46 | $-2.54 (-0.25%) | - | 1 | - | -1.47% |
| 13 | SOL | Moving average 50/200 (slow) | $997.14 | $-2.86 (-0.29%) | -0.47 pts | 1 | - | -0.96% |
| 14 | XRP | Moving average 9/21 (fast) | $993.75 | $-6.25 (-0.63%) | -0.75 pts | 8 | 25% of 4 | -1.15% |
| 15 | ETH | Breakout | $992.61 | $-7.39 (-0.74%) | -0.98 pts | 4 | 0% of 2 | -1.02% |
| 16 | XRP | Breakout | $991.05 | $-8.95 (-0.90%) | -1.02 pts | 4 | 0% of 2 | -0.92% |
| 17 | BTC | Breakout | $990.60 | $-9.40 (-0.94%) | -0.69 pts | 4 | 0% of 2 | -0.98% |
| 18 | SOL | Moving average 9/21 (fast) | $990.32 | $-9.68 (-0.97%) | -1.16 pts | 8 | 25% of 4 | -1.31% |
| 19 | BTC | Moving average 9/21 (fast) | $988.83 | $-11.17 (-1.12%) | -0.86 pts | 7 | 0% of 3 | -1.31% |
| 20 | ETH | Moving average 9/21 (fast) | $980.50 | $-19.50 (-1.95%) | -2.19 pts | 10 | 20% of 5 | -2.17% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
