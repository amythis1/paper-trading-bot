# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,027.66 | Moving average 50/200 (slow) | $29.79 (+2.98%) | +4.45% | 2026-12-06 22:33 |
| ETH | $1,433.55 | Moving average 50/200 (slow) | $10.89 (+1.09%) | +2.84% | 2026-12-06 22:33 |
| SOL | $61.31 | Moving average 50/200 (slow) | $34.29 (+3.43%) | +4.01% | 2026-12-06 22:33 |
| XRP | $0.7697 | Moving average 50/200 (slow) | $19.89 (+1.99%) | +3.56% | 2026-12-06 22:33 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,044.51 | $44.51 (+4.45%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,040.05 | $40.05 (+4.01%) | - | 1 | - | -2.93% |
| 3 | XRP | Buy and hold (benchmark) | $1,035.60 | $35.60 (+3.56%) | - | 1 | - | -2.49% |
| 4 | SOL | Moving average 50/200 (slow) | $1,034.29 | $34.29 (+3.43%) | -0.58 pts | 6 | 67% of 3 | -2.93% |
| 5 | BTC | Moving average 50/200 (slow) | $1,029.79 | $29.79 (+2.98%) | -1.47 pts | 6 | 33% of 3 | -4.26% |
| 6 | ETH | Buy and hold (benchmark) | $1,028.35 | $28.35 (+2.84%) | - | 1 | - | -2.87% |
| 7 | SOL | Breakout | $1,026.38 | $26.38 (+2.64%) | -1.37 pts | 12 | 50% of 6 | -2.51% |
| 8 | XRP | Moving average 50/200 (slow) | $1,019.89 | $19.89 (+1.99%) | -1.57 pts | 6 | 33% of 3 | -3.05% |
| 9 | ETH | Moving average 50/200 (slow) | $1,010.89 | $10.89 (+1.09%) | -1.75 pts | 8 | 75% of 4 | -2.87% |
| 10 | BTC | Breakout | $1,002.02 | $2.02 (+0.20%) | -4.25 pts | 16 | 38% of 8 | -5.31% |
| 11 | SOL | RSI buy the dip | $1,001.89 | $1.89 (+0.19%) | -3.82 pts | 29 | 71% of 14 | -1.86% |
| 12 | BTC | RSI buy the dip | $993.55 | $-6.45 (-0.64%) | -5.10 pts | 29 | 57% of 14 | -1.98% |
| 13 | XRP | Breakout | $991.90 | $-8.10 (-0.81%) | -4.37 pts | 16 | 25% of 8 | -4.27% |
| 14 | ETH | Moving average 9/21 (fast) | $990.04 | $-9.96 (-1.00%) | -3.83 pts | 48 | 33% of 24 | -3.08% |
| 15 | ETH | RSI buy the dip | $989.47 | $-10.53 (-1.05%) | -3.89 pts | 27 | 54% of 13 | -2.52% |
| 16 | XRP | RSI buy the dip | $987.43 | $-12.57 (-1.26%) | -4.82 pts | 25 | 58% of 12 | -1.86% |
| 17 | BTC | Moving average 9/21 (fast) | $976.87 | $-23.13 (-2.31%) | -6.76 pts | 56 | 21% of 28 | -6.01% |
| 18 | ETH | Breakout | $972.50 | $-27.50 (-2.75%) | -5.59 pts | 20 | 30% of 10 | -4.01% |
| 19 | SOL | Moving average 9/21 (fast) | $970.38 | $-29.62 (-2.96%) | -6.97 pts | 52 | 27% of 26 | -4.32% |
| 20 | XRP | Moving average 9/21 (fast) | $960.93 | $-39.07 (-3.91%) | -7.47 pts | 54 | 19% of 27 | -5.45% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
