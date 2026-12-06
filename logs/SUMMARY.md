# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,690.09 | Moving average 50/200 (slow) | $40.35 (+4.04%) | +5.95% | 2026-12-06 20:47 |
| ETH | $1,451.98 | Moving average 50/200 (slow) | $18.64 (+1.86%) | +4.16% | 2026-12-06 20:47 |
| SOL | $62.07 | Moving average 50/200 (slow) | $39.34 (+3.93%) | +5.29% | 2026-12-06 20:47 |
| XRP | $0.7795 | Moving average 50/200 (slow) | $30.56 (+3.06%) | +4.88% | 2026-12-06 20:47 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,059.54 | $59.54 (+5.95%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,052.94 | $52.94 (+5.29%) | - | 1 | - | -2.93% |
| 3 | XRP | Buy and hold (benchmark) | $1,048.78 | $48.78 (+4.88%) | - | 1 | - | -2.49% |
| 4 | ETH | Buy and hold (benchmark) | $1,041.57 | $41.57 (+4.16%) | - | 1 | - | -2.87% |
| 5 | BTC | Moving average 50/200 (slow) | $1,040.35 | $40.35 (+4.04%) | -1.92 pts | 5 | 50% of 2 | -3.52% |
| 6 | SOL | Moving average 50/200 (slow) | $1,039.34 | $39.34 (+3.93%) | -1.36 pts | 5 | 100% of 2 | -2.93% |
| 7 | XRP | Moving average 50/200 (slow) | $1,030.56 | $30.56 (+3.06%) | -1.82 pts | 5 | 50% of 2 | -2.41% |
| 8 | SOL | Breakout | $1,029.06 | $29.06 (+2.91%) | -2.39 pts | 11 | 60% of 5 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,018.64 | $18.64 (+1.86%) | -2.29 pts | 7 | 100% of 3 | -2.87% |
| 10 | SOL | RSI buy the dip | $1,010.62 | $10.62 (+1.06%) | -4.23 pts | 26 | 77% of 13 | -1.86% |
| 11 | BTC | RSI buy the dip | $1,009.31 | $9.31 (+0.93%) | -5.02 pts | 28 | 57% of 14 | -1.27% |
| 12 | BTC | Breakout | $1,003.86 | $3.86 (+0.39%) | -5.57 pts | 15 | 29% of 7 | -5.31% |
| 13 | ETH | RSI buy the dip | $1,002.43 | $2.43 (+0.24%) | -3.91 pts | 24 | 58% of 12 | -2.05% |
| 14 | XRP | RSI buy the dip | $997.28 | $-2.72 (-0.27%) | -5.15 pts | 24 | 58% of 12 | -1.79% |
| 15 | XRP | Breakout | $995.71 | $-4.29 (-0.43%) | -5.31 pts | 15 | 14% of 7 | -4.27% |
| 16 | ETH | Moving average 9/21 (fast) | $994.98 | $-5.02 (-0.50%) | -4.66 pts | 44 | 36% of 22 | -3.08% |
| 17 | BTC | Moving average 9/21 (fast) | $987.08 | $-12.92 (-1.29%) | -7.25 pts | 49 | 25% of 24 | -5.86% |
| 18 | SOL | Moving average 9/21 (fast) | $985.73 | $-14.27 (-1.43%) | -6.72 pts | 46 | 30% of 23 | -2.81% |
| 19 | ETH | Breakout | $974.25 | $-25.75 (-2.58%) | -6.73 pts | 19 | 33% of 9 | -4.01% |
| 20 | XRP | Moving average 9/21 (fast) | $966.51 | $-33.49 (-3.35%) | -8.23 pts | 49 | 21% of 24 | -5.45% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
