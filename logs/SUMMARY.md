# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,264.34 | Moving average 50/200 (slow) | $29.79 (+2.98%) | +4.99% | 2026-12-06 23:33 |
| ETH | $1,433.49 | Moving average 50/200 (slow) | $10.89 (+1.09%) | +2.83% | 2026-12-06 23:33 |
| SOL | $60.90 | Moving average 50/200 (slow) | $34.29 (+3.43%) | +3.31% | 2026-12-06 23:33 |
| XRP | $0.7665 | Moving average 50/200 (slow) | $19.89 (+1.99%) | +3.13% | 2026-12-06 23:33 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,049.88 | $49.88 (+4.99%) | - | 1 | - | -3.46% |
| 2 | SOL | Moving average 50/200 (slow) | $1,034.29 | $34.29 (+3.43%) | +0.12 pts | 6 | 67% of 3 | -2.93% |
| 3 | SOL | Buy and hold (benchmark) | $1,033.10 | $33.10 (+3.31%) | - | 1 | - | -3.93% |
| 4 | XRP | Buy and hold (benchmark) | $1,031.29 | $31.29 (+3.13%) | - | 1 | - | -2.90% |
| 5 | BTC | Moving average 50/200 (slow) | $1,029.79 | $29.79 (+2.98%) | -2.01 pts | 6 | 33% of 3 | -4.26% |
| 6 | ETH | Buy and hold (benchmark) | $1,028.31 | $28.31 (+2.83%) | - | 1 | - | -2.87% |
| 7 | SOL | Breakout | $1,026.38 | $26.38 (+2.64%) | -0.67 pts | 12 | 50% of 6 | -2.51% |
| 8 | XRP | Moving average 50/200 (slow) | $1,019.89 | $19.89 (+1.99%) | -1.14 pts | 6 | 33% of 3 | -3.05% |
| 9 | ETH | Moving average 50/200 (slow) | $1,010.89 | $10.89 (+1.09%) | -1.74 pts | 8 | 75% of 4 | -2.87% |
| 10 | BTC | Breakout | $999.68 | $-0.32 (-0.03%) | -5.02 pts | 17 | 38% of 8 | -5.31% |
| 11 | SOL | RSI buy the dip | $997.30 | $-2.70 (-0.27%) | -3.58 pts | 30 | 67% of 15 | -3.03% |
| 12 | XRP | Breakout | $991.90 | $-8.10 (-0.81%) | -3.94 pts | 16 | 25% of 8 | -4.27% |
| 13 | BTC | RSI buy the dip | $991.03 | $-8.97 (-0.90%) | -5.89 pts | 30 | 53% of 15 | -2.80% |
| 14 | ETH | RSI buy the dip | $988.43 | $-11.57 (-1.16%) | -3.99 pts | 28 | 50% of 14 | -2.96% |
| 15 | XRP | RSI buy the dip | $986.70 | $-13.30 (-1.33%) | -4.46 pts | 26 | 54% of 13 | -2.63% |
| 16 | BTC | Moving average 9/21 (fast) | $977.33 | $-22.67 (-2.27%) | -7.26 pts | 59 | 24% of 29 | -6.17% |
| 17 | ETH | Moving average 9/21 (fast) | $976.85 | $-23.15 (-2.32%) | -5.15 pts | 53 | 31% of 26 | -3.94% |
| 18 | ETH | Breakout | $968.08 | $-31.92 (-3.19%) | -6.02 pts | 21 | 30% of 10 | -4.32% |
| 19 | SOL | Moving average 9/21 (fast) | $966.37 | $-33.63 (-3.36%) | -6.67 pts | 55 | 26% of 27 | -4.72% |
| 20 | XRP | Moving average 9/21 (fast) | $956.43 | $-43.57 (-4.36%) | -7.49 pts | 57 | 18% of 28 | -5.50% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
