# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $44,019.60 | RSI buy the dip | $3.14 (+0.31%) | -0.11% | 2026-12-06 09:12 |
| ETH | $1,398.13 | RSI buy the dip | $7.52 (+0.75%) | +0.29% | 2026-12-06 09:12 |
| SOL | $59.12 | RSI buy the dip | $8.32 (+0.83%) | +0.29% | 2026-12-06 09:12 |
| XRP | $0.7427 | RSI buy the dip | $-0.80 (-0.08%) | -0.07% | 2026-12-06 09:12 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | SOL | RSI buy the dip | $1,008.32 | $8.32 (+0.83%) | +0.54 pts | 7 | 100% of 3 | -0.54% |
| 2 | ETH | RSI buy the dip | $1,007.52 | $7.52 (+0.75%) | +0.46 pts | 5 | 100% of 2 | -0.65% |
| 3 | BTC | RSI buy the dip | $1,003.14 | $3.14 (+0.31%) | +0.42 pts | 7 | 67% of 3 | -1.17% |
| 4 | ETH | Buy and hold (benchmark) | $1,002.95 | $2.95 (+0.29%) | - | 1 | - | -1.37% |
| 5 | SOL | Buy and hold (benchmark) | $1,002.90 | $2.90 (+0.29%) | - | 1 | - | -1.29% |
| 6 | BTC | Moving average 50/200 (slow) | $1,001.72 | $1.72 (+0.17%) | +0.28 pts | 1 | - | -0.76% |
| 7 | ETH | Moving average 50/200 (slow) | $1,001.25 | $1.25 (+0.12%) | -0.17 pts | 1 | - | -1.37% |
| 8 | SOL | Breakout | $999.36 | $-0.64 (-0.06%) | -0.35 pts | 2 | 0% of 1 | -1.07% |
| 9 | XRP | Buy and hold (benchmark) | $999.27 | $-0.73 (-0.07%) | - | 1 | - | -1.43% |
| 10 | XRP | RSI buy the dip | $999.20 | $-0.80 (-0.08%) | -0.01 pts | 5 | 100% of 2 | -0.94% |
| 11 | BTC | Buy and hold (benchmark) | $998.94 | $-1.06 (-0.11%) | - | 1 | - | -1.47% |
| 12 | SOL | Moving average 50/200 (slow) | $998.16 | $-1.84 (-0.18%) | -0.47 pts | 1 | - | -1.29% |
| 13 | XRP | Moving average 50/200 (slow) | $998.00 | $-2.00 (-0.20%) | -0.13 pts | 2 | 0% of 1 | -1.43% |
| 14 | XRP | Moving average 9/21 (fast) | $993.75 | $-6.25 (-0.63%) | -0.55 pts | 8 | 25% of 4 | -1.15% |
| 15 | ETH | Breakout | $992.61 | $-7.39 (-0.74%) | -1.03 pts | 4 | 0% of 2 | -1.02% |
| 16 | XRP | Breakout | $991.05 | $-8.95 (-0.90%) | -0.82 pts | 4 | 0% of 2 | -0.92% |
| 17 | BTC | Breakout | $990.60 | $-9.40 (-0.94%) | -0.83 pts | 4 | 0% of 2 | -0.98% |
| 18 | SOL | Moving average 9/21 (fast) | $990.16 | $-9.84 (-0.98%) | -1.27 pts | 9 | 25% of 4 | -1.32% |
| 19 | BTC | Moving average 9/21 (fast) | $983.24 | $-16.76 (-1.68%) | -1.57 pts | 10 | 0% of 5 | -1.68% |
| 20 | ETH | Moving average 9/21 (fast) | $976.03 | $-23.97 (-2.40%) | -2.69 pts | 12 | 17% of 6 | -2.43% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
