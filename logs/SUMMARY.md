# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $44,740.97 | Moving average 50/200 (slow) | $18.14 (+1.81%) | +1.53% | 2026-12-06 10:13 |
| ETH | $1,409.94 | Moving average 50/200 (slow) | $9.71 (+0.97%) | +1.14% | 2026-12-06 10:13 |
| SOL | $59.55 | RSI buy the dip | $10.93 (+1.09%) | +1.02% | 2026-12-06 10:13 |
| XRP | $0.7464 | RSI buy the dip | $-2.07 (-0.21%) | +0.42% | 2026-12-06 10:13 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,018.14 | $18.14 (+1.81%) | +0.28 pts | 1 | - | -0.76% |
| 2 | BTC | Buy and hold (benchmark) | $1,015.31 | $15.31 (+1.53%) | - | 1 | - | -1.47% |
| 3 | ETH | Buy and hold (benchmark) | $1,011.42 | $11.42 (+1.14%) | - | 1 | - | -1.37% |
| 4 | SOL | RSI buy the dip | $1,010.93 | $10.93 (+1.09%) | +0.07 pts | 10 | 100% of 5 | -0.54% |
| 5 | SOL | Buy and hold (benchmark) | $1,010.20 | $10.20 (+1.02%) | - | 1 | - | -1.29% |
| 6 | ETH | Moving average 50/200 (slow) | $1,009.71 | $9.71 (+0.97%) | -0.17 pts | 1 | - | -1.37% |
| 7 | SOL | Moving average 50/200 (slow) | $1,005.42 | $5.42 (+0.54%) | -0.48 pts | 1 | - | -1.29% |
| 8 | ETH | RSI buy the dip | $1,004.87 | $4.87 (+0.49%) | -0.66 pts | 6 | 67% of 3 | -0.65% |
| 9 | BTC | Breakout | $1,004.25 | $4.25 (+0.43%) | -1.11 pts | 5 | 0% of 2 | -1.23% |
| 10 | XRP | Buy and hold (benchmark) | $1,004.25 | $4.25 (+0.42%) | - | 1 | - | -1.43% |
| 11 | SOL | Breakout | $1,003.75 | $3.75 (+0.38%) | -0.64 pts | 3 | 0% of 1 | -1.32% |
| 12 | BTC | RSI buy the dip | $1,002.35 | $2.35 (+0.24%) | -1.30 pts | 8 | 75% of 4 | -1.17% |
| 13 | BTC | Moving average 9/21 (fast) | $998.61 | $-1.39 (-0.14%) | -1.67 pts | 11 | 0% of 5 | -1.92% |
| 14 | XRP | RSI buy the dip | $997.93 | $-2.07 (-0.21%) | -0.63 pts | 6 | 67% of 3 | -0.94% |
| 15 | ETH | Breakout | $996.26 | $-3.74 (-0.37%) | -1.52 pts | 5 | 0% of 2 | -1.35% |
| 16 | XRP | Moving average 50/200 (slow) | $996.20 | $-3.80 (-0.38%) | -0.80 pts | 3 | 0% of 1 | -1.44% |
| 17 | XRP | Breakout | $988.86 | $-11.14 (-1.11%) | -1.54 pts | 5 | 0% of 2 | -1.25% |
| 18 | SOL | Moving average 9/21 (fast) | $988.67 | $-11.33 (-1.13%) | -2.15 pts | 12 | 33% of 6 | -1.97% |
| 19 | XRP | Moving average 9/21 (fast) | $983.17 | $-16.83 (-1.68%) | -2.11 pts | 14 | 14% of 7 | -1.68% |
| 20 | ETH | Moving average 9/21 (fast) | $980.53 | $-19.47 (-1.95%) | -3.09 pts | 15 | 14% of 7 | -2.93% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
