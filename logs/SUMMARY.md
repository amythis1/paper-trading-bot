# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $44,803.38 | Moving average 50/200 (slow) | $19.56 (+1.96%) | +1.67% | 2026-12-06 10:43 |
| ETH | $1,410.45 | Moving average 50/200 (slow) | $10.07 (+1.01%) | +1.18% | 2026-12-06 10:43 |
| SOL | $59.71 | RSI buy the dip | $10.93 (+1.09%) | +1.29% | 2026-12-06 10:43 |
| XRP | $0.7499 | Moving average 50/200 (slow) | $0.87 (+0.09%) | +0.90% | 2026-12-06 10:43 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,019.56 | $19.56 (+1.96%) | +0.28 pts | 1 | - | -0.76% |
| 2 | BTC | Buy and hold (benchmark) | $1,016.73 | $16.73 (+1.67%) | - | 1 | - | -1.47% |
| 3 | SOL | Buy and hold (benchmark) | $1,012.91 | $12.91 (+1.29%) | - | 1 | - | -1.29% |
| 4 | ETH | Buy and hold (benchmark) | $1,011.78 | $11.78 (+1.18%) | - | 1 | - | -1.37% |
| 5 | SOL | RSI buy the dip | $1,010.93 | $10.93 (+1.09%) | -0.20 pts | 10 | 100% of 5 | -0.54% |
| 6 | ETH | Moving average 50/200 (slow) | $1,010.07 | $10.07 (+1.01%) | -0.17 pts | 1 | - | -1.37% |
| 7 | XRP | Buy and hold (benchmark) | $1,008.96 | $8.96 (+0.90%) | - | 1 | - | -1.43% |
| 8 | SOL | Moving average 50/200 (slow) | $1,008.12 | $8.12 (+0.81%) | -0.48 pts | 1 | - | -1.29% |
| 9 | SOL | Breakout | $1,006.45 | $6.45 (+0.64%) | -0.65 pts | 3 | 0% of 1 | -1.32% |
| 10 | BTC | Breakout | $1,005.65 | $5.65 (+0.57%) | -1.11 pts | 5 | 0% of 2 | -1.23% |
| 11 | ETH | RSI buy the dip | $1,004.87 | $4.87 (+0.49%) | -0.69 pts | 6 | 67% of 3 | -0.65% |
| 12 | BTC | RSI buy the dip | $1,002.35 | $2.35 (+0.24%) | -1.44 pts | 8 | 75% of 4 | -1.17% |
| 13 | XRP | Moving average 50/200 (slow) | $1,000.87 | $0.87 (+0.09%) | -0.81 pts | 3 | 0% of 1 | -1.44% |
| 14 | BTC | Moving average 9/21 (fast) | $998.62 | $-1.38 (-0.14%) | -1.81 pts | 12 | 17% of 6 | -1.92% |
| 15 | XRP | RSI buy the dip | $997.93 | $-2.07 (-0.21%) | -1.10 pts | 6 | 67% of 3 | -0.94% |
| 16 | ETH | Breakout | $996.62 | $-3.38 (-0.34%) | -1.52 pts | 5 | 0% of 2 | -1.35% |
| 17 | XRP | Breakout | $993.50 | $-6.50 (-0.65%) | -1.55 pts | 5 | 0% of 2 | -1.25% |
| 18 | SOL | Moving average 9/21 (fast) | $989.34 | $-10.66 (-1.07%) | -2.36 pts | 14 | 43% of 7 | -1.97% |
| 19 | XRP | Moving average 9/21 (fast) | $979.63 | $-20.37 (-2.04%) | -2.93 pts | 16 | 12% of 8 | -2.04% |
| 20 | ETH | Moving average 9/21 (fast) | $978.75 | $-21.25 (-2.13%) | -3.30 pts | 18 | 22% of 9 | -2.93% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
