# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,402.22 | Moving average 50/200 (slow) | $33.94 (+3.39%) | +5.30% | 2026-12-06 22:03 |
| ETH | $1,438.16 | Moving average 50/200 (slow) | $10.89 (+1.09%) | +3.17% | 2026-12-06 22:03 |
| SOL | $61.50 | Moving average 50/200 (slow) | $34.29 (+3.43%) | +4.33% | 2026-12-06 22:03 |
| XRP | $0.7714 | Moving average 50/200 (slow) | $19.85 (+1.99%) | +3.79% | 2026-12-06 22:03 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,053.01 | $53.01 (+5.30%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,043.28 | $43.28 (+4.33%) | - | 1 | - | -2.93% |
| 3 | XRP | Buy and hold (benchmark) | $1,037.88 | $37.88 (+3.79%) | - | 1 | - | -2.49% |
| 4 | SOL | Moving average 50/200 (slow) | $1,034.29 | $34.29 (+3.43%) | -0.90 pts | 6 | 67% of 3 | -2.93% |
| 5 | BTC | Moving average 50/200 (slow) | $1,033.94 | $33.94 (+3.39%) | -1.91 pts | 5 | 50% of 2 | -4.22% |
| 6 | ETH | Buy and hold (benchmark) | $1,031.66 | $31.66 (+3.17%) | - | 1 | - | -2.87% |
| 7 | SOL | Breakout | $1,026.38 | $26.38 (+2.64%) | -1.69 pts | 12 | 50% of 6 | -2.51% |
| 8 | XRP | Moving average 50/200 (slow) | $1,019.85 | $19.85 (+1.99%) | -1.80 pts | 5 | 50% of 2 | -3.05% |
| 9 | ETH | Moving average 50/200 (slow) | $1,010.89 | $10.89 (+1.09%) | -2.08 pts | 8 | 75% of 4 | -2.87% |
| 10 | SOL | RSI buy the dip | $1,004.99 | $4.99 (+0.50%) | -3.83 pts | 29 | 71% of 14 | -1.86% |
| 11 | BTC | Breakout | $1,002.02 | $2.02 (+0.20%) | -5.10 pts | 16 | 38% of 8 | -5.31% |
| 12 | BTC | RSI buy the dip | $1,001.64 | $1.64 (+0.16%) | -5.14 pts | 29 | 57% of 14 | -1.51% |
| 13 | ETH | Moving average 9/21 (fast) | $992.69 | $-7.31 (-0.73%) | -3.90 pts | 46 | 35% of 23 | -3.08% |
| 14 | XRP | Breakout | $991.90 | $-8.10 (-0.81%) | -4.60 pts | 16 | 25% of 8 | -4.27% |
| 15 | ETH | RSI buy the dip | $991.66 | $-8.34 (-0.83%) | -4.00 pts | 25 | 58% of 12 | -2.52% |
| 16 | XRP | RSI buy the dip | $989.61 | $-10.39 (-1.04%) | -4.83 pts | 25 | 58% of 12 | -1.86% |
| 17 | BTC | Moving average 9/21 (fast) | $978.02 | $-21.98 (-2.20%) | -7.50 pts | 54 | 22% of 27 | -5.90% |
| 18 | ETH | Breakout | $972.50 | $-27.50 (-2.75%) | -5.92 pts | 20 | 30% of 10 | -4.01% |
| 19 | SOL | Moving average 9/21 (fast) | $970.38 | $-29.62 (-2.96%) | -7.29 pts | 52 | 27% of 26 | -4.32% |
| 20 | XRP | Moving average 9/21 (fast) | $963.23 | $-36.77 (-3.68%) | -7.47 pts | 52 | 19% of 26 | -5.45% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
