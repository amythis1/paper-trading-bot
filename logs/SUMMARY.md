# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,678.19 | Moving average 50/200 (slow) | $40.09 (+4.01%) | +5.93% | 2026-12-06 20:17 |
| ETH | $1,450.15 | Moving average 50/200 (slow) | $17.35 (+1.74%) | +4.03% | 2026-12-06 20:17 |
| SOL | $62.11 | Moving average 50/200 (slow) | $40.01 (+4.00%) | +5.36% | 2026-12-06 20:17 |
| XRP | $0.7781 | Moving average 50/200 (slow) | $30.14 (+3.01%) | +4.69% | 2026-12-06 20:17 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,059.27 | $59.27 (+5.93%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,053.62 | $53.62 (+5.36%) | - | 1 | - | -2.93% |
| 3 | XRP | Buy and hold (benchmark) | $1,046.90 | $46.90 (+4.69%) | - | 1 | - | -2.49% |
| 4 | ETH | Buy and hold (benchmark) | $1,040.26 | $40.26 (+4.03%) | - | 1 | - | -2.87% |
| 5 | BTC | Moving average 50/200 (slow) | $1,040.09 | $40.09 (+4.01%) | -1.92 pts | 5 | 50% of 2 | -3.33% |
| 6 | SOL | Moving average 50/200 (slow) | $1,040.01 | $40.01 (+4.00%) | -1.36 pts | 5 | 100% of 2 | -2.93% |
| 7 | XRP | Moving average 50/200 (slow) | $1,030.14 | $30.14 (+3.01%) | -1.68 pts | 4 | 50% of 2 | -2.41% |
| 8 | SOL | Breakout | $1,029.73 | $29.73 (+2.97%) | -2.39 pts | 11 | 60% of 5 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,017.35 | $17.35 (+1.74%) | -2.29 pts | 7 | 100% of 3 | -2.87% |
| 10 | BTC | RSI buy the dip | $1,009.31 | $9.31 (+0.93%) | -5.00 pts | 28 | 57% of 14 | -1.27% |
| 11 | SOL | RSI buy the dip | $1,005.03 | $5.03 (+0.50%) | -4.86 pts | 24 | 75% of 12 | -1.86% |
| 12 | BTC | Breakout | $1,003.60 | $3.60 (+0.36%) | -5.57 pts | 15 | 29% of 7 | -5.31% |
| 13 | ETH | RSI buy the dip | $1,002.43 | $2.43 (+0.24%) | -3.78 pts | 24 | 58% of 12 | -2.05% |
| 14 | XRP | RSI buy the dip | $997.28 | $-2.72 (-0.27%) | -4.96 pts | 24 | 58% of 12 | -1.79% |
| 15 | ETH | Moving average 9/21 (fast) | $995.85 | $-4.15 (-0.42%) | -4.44 pts | 41 | 30% of 20 | -3.08% |
| 16 | XRP | Breakout | $993.92 | $-6.08 (-0.61%) | -5.30 pts | 15 | 14% of 7 | -4.27% |
| 17 | SOL | Moving average 9/21 (fast) | $993.00 | $-7.00 (-0.70%) | -6.06 pts | 43 | 29% of 21 | -2.60% |
| 18 | BTC | Moving average 9/21 (fast) | $991.75 | $-8.25 (-0.83%) | -6.75 pts | 47 | 22% of 23 | -5.86% |
| 19 | ETH | Breakout | $973.02 | $-26.98 (-2.70%) | -6.72 pts | 19 | 33% of 9 | -4.01% |
| 20 | XRP | Moving average 9/21 (fast) | $969.93 | $-30.07 (-3.01%) | -7.70 pts | 47 | 17% of 23 | -5.45% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
