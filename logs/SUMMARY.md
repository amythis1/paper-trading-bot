# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $44,604.02 | Moving average 50/200 (slow) | $15.02 (+1.50%) | +1.22% | 2026-12-06 09:58 |
| ETH | $1,407.81 | Moving average 50/200 (slow) | $8.18 (+0.82%) | +0.99% | 2026-12-06 09:58 |
| SOL | $59.44 | RSI buy the dip | $10.93 (+1.09%) | +0.83% | 2026-12-06 09:58 |
| XRP | $0.7477 | Moving average 50/200 (slow) | $-2.00 (-0.20%) | +0.60% | 2026-12-06 09:58 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,015.02 | $15.02 (+1.50%) | +0.28 pts | 1 | - | -0.76% |
| 2 | BTC | Buy and hold (benchmark) | $1,012.21 | $12.21 (+1.22%) | - | 1 | - | -1.47% |
| 3 | SOL | RSI buy the dip | $1,010.93 | $10.93 (+1.09%) | +0.26 pts | 10 | 100% of 5 | -0.54% |
| 4 | ETH | Buy and hold (benchmark) | $1,009.89 | $9.89 (+0.99%) | - | 1 | - | -1.37% |
| 5 | SOL | Buy and hold (benchmark) | $1,008.33 | $8.33 (+0.83%) | - | 1 | - | -1.29% |
| 6 | ETH | Moving average 50/200 (slow) | $1,008.18 | $8.18 (+0.82%) | -0.17 pts | 1 | - | -1.37% |
| 7 | XRP | Buy and hold (benchmark) | $1,006.00 | $6.00 (+0.60%) | - | 1 | - | -1.43% |
| 8 | ETH | RSI buy the dip | $1,004.87 | $4.87 (+0.49%) | -0.50 pts | 6 | 67% of 3 | -0.65% |
| 9 | SOL | Moving average 50/200 (slow) | $1,003.56 | $3.56 (+0.36%) | -0.48 pts | 1 | - | -1.29% |
| 10 | BTC | RSI buy the dip | $1,002.35 | $2.35 (+0.24%) | -0.99 pts | 8 | 75% of 4 | -1.17% |
| 11 | SOL | Breakout | $1,001.90 | $1.90 (+0.19%) | -0.64 pts | 3 | 0% of 1 | -1.32% |
| 12 | BTC | Breakout | $1,001.18 | $1.18 (+0.12%) | -1.10 pts | 5 | 0% of 2 | -1.23% |
| 13 | XRP | Moving average 50/200 (slow) | $998.00 | $-2.00 (-0.20%) | -0.80 pts | 2 | 0% of 1 | -1.43% |
| 14 | XRP | RSI buy the dip | $997.93 | $-2.07 (-0.21%) | -0.81 pts | 6 | 67% of 3 | -0.94% |
| 15 | BTC | Moving average 9/21 (fast) | $995.55 | $-4.45 (-0.45%) | -1.67 pts | 11 | 0% of 5 | -1.92% |
| 16 | ETH | Breakout | $994.75 | $-5.25 (-0.52%) | -1.51 pts | 5 | 0% of 2 | -1.35% |
| 17 | XRP | Breakout | $990.58 | $-9.42 (-0.94%) | -1.54 pts | 5 | 0% of 2 | -1.08% |
| 18 | SOL | Moving average 9/21 (fast) | $987.83 | $-12.17 (-1.22%) | -2.05 pts | 11 | 20% of 5 | -1.97% |
| 19 | XRP | Moving average 9/21 (fast) | $986.79 | $-13.21 (-1.32%) | -1.92 pts | 13 | 17% of 6 | -1.44% |
| 20 | ETH | Moving average 9/21 (fast) | $979.05 | $-20.95 (-2.10%) | -3.08 pts | 15 | 14% of 7 | -2.93% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
