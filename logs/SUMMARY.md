# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $44,088.56 | Moving average 50/200 (slow) | $3.29 (+0.33%) | +0.05% | 2026-12-06 09:27 |
| ETH | $1,398.63 | RSI buy the dip | $4.87 (+0.49%) | +0.33% | 2026-12-06 09:27 |
| SOL | $58.95 | RSI buy the dip | $7.14 (+0.71%) | +0.00% | 2026-12-06 09:27 |
| XRP | $0.7433 | Moving average 50/200 (slow) | $-2.00 (-0.20%) | +0.01% | 2026-12-06 09:27 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | SOL | RSI buy the dip | $1,007.14 | $7.14 (+0.71%) | +0.71 pts | 8 | 100% of 4 | -0.54% |
| 2 | ETH | RSI buy the dip | $1,004.87 | $4.87 (+0.49%) | +0.16 pts | 6 | 67% of 3 | -0.65% |
| 3 | ETH | Buy and hold (benchmark) | $1,003.30 | $3.30 (+0.33%) | - | 1 | - | -1.37% |
| 4 | BTC | Moving average 50/200 (slow) | $1,003.29 | $3.29 (+0.33%) | +0.28 pts | 1 | - | -0.76% |
| 5 | BTC | RSI buy the dip | $1,002.35 | $2.35 (+0.24%) | +0.18 pts | 8 | 75% of 4 | -1.17% |
| 6 | ETH | Moving average 50/200 (slow) | $1,001.61 | $1.61 (+0.16%) | -0.17 pts | 1 | - | -1.37% |
| 7 | BTC | Buy and hold (benchmark) | $1,000.51 | $0.51 (+0.05%) | - | 1 | - | -1.47% |
| 8 | XRP | Buy and hold (benchmark) | $1,000.08 | $0.08 (+0.01%) | - | 1 | - | -1.43% |
| 9 | SOL | Buy and hold (benchmark) | $1,000.02 | $0.02 (+0.00%) | - | 1 | - | -1.29% |
| 10 | SOL | Breakout | $999.36 | $-0.64 (-0.06%) | -0.07 pts | 2 | 0% of 1 | -1.07% |
| 11 | XRP | Moving average 50/200 (slow) | $998.00 | $-2.00 (-0.20%) | -0.21 pts | 2 | 0% of 1 | -1.43% |
| 12 | XRP | RSI buy the dip | $997.93 | $-2.07 (-0.21%) | -0.21 pts | 6 | 67% of 3 | -0.94% |
| 13 | SOL | Moving average 50/200 (slow) | $995.29 | $-4.71 (-0.47%) | -0.47 pts | 1 | - | -1.29% |
| 14 | XRP | Moving average 9/21 (fast) | $993.56 | $-6.44 (-0.64%) | -0.65 pts | 9 | 25% of 4 | -1.15% |
| 15 | ETH | Breakout | $992.61 | $-7.39 (-0.74%) | -1.07 pts | 4 | 0% of 2 | -1.02% |
| 16 | XRP | Breakout | $991.05 | $-8.95 (-0.90%) | -0.90 pts | 4 | 0% of 2 | -0.92% |
| 17 | BTC | Breakout | $989.61 | $-10.39 (-1.04%) | -1.09 pts | 5 | 0% of 2 | -1.04% |
| 18 | SOL | Moving average 9/21 (fast) | $985.49 | $-14.51 (-1.45%) | -1.45 pts | 10 | 20% of 5 | -1.70% |
| 19 | BTC | Moving average 9/21 (fast) | $984.04 | $-15.96 (-1.60%) | -1.65 pts | 11 | 0% of 5 | -1.92% |
| 20 | ETH | Moving average 9/21 (fast) | $976.13 | $-23.87 (-2.39%) | -2.72 pts | 13 | 17% of 6 | -2.73% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
