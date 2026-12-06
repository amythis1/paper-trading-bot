# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,413.65 | Moving average 50/200 (slow) | $42.94 (+4.29%) | +5.33% | 2026-12-06 18:16 |
| ETH | $1,444.32 | Moving average 50/200 (slow) | $19.83 (+1.98%) | +3.61% | 2026-12-06 18:16 |
| SOL | $61.91 | Moving average 50/200 (slow) | $41.05 (+4.11%) | +5.02% | 2026-12-06 18:16 |
| XRP | $0.7733 | Moving average 50/200 (slow) | $30.14 (+3.01%) | +4.04% | 2026-12-06 18:16 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,053.27 | $53.27 (+5.33%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,050.23 | $50.23 (+5.02%) | - | 1 | - | -2.93% |
| 3 | BTC | Moving average 50/200 (slow) | $1,042.94 | $42.94 (+4.29%) | -1.03 pts | 4 | 50% of 2 | -3.31% |
| 4 | SOL | Moving average 50/200 (slow) | $1,041.05 | $41.05 (+4.11%) | -0.92 pts | 4 | 100% of 2 | -2.93% |
| 5 | XRP | Buy and hold (benchmark) | $1,040.44 | $40.44 (+4.04%) | - | 1 | - | -2.41% |
| 6 | ETH | Buy and hold (benchmark) | $1,036.08 | $36.08 (+3.61%) | - | 1 | - | -2.87% |
| 7 | XRP | Moving average 50/200 (slow) | $1,030.14 | $30.14 (+3.01%) | -1.03 pts | 4 | 50% of 2 | -2.41% |
| 8 | SOL | Breakout | $1,026.61 | $26.61 (+2.66%) | -2.36 pts | 10 | 60% of 5 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,019.83 | $19.83 (+1.98%) | -1.62 pts | 6 | 100% of 3 | -2.87% |
| 10 | BTC | RSI buy the dip | $1,008.62 | $8.62 (+0.86%) | -4.46 pts | 24 | 58% of 12 | -1.17% |
| 11 | SOL | RSI buy the dip | $1,006.12 | $6.12 (+0.61%) | -4.41 pts | 20 | 80% of 10 | -1.67% |
| 12 | ETH | Moving average 9/21 (fast) | $1,003.97 | $3.97 (+0.40%) | -3.21 pts | 35 | 35% of 17 | -3.08% |
| 13 | XRP | RSI buy the dip | $1,000.31 | $0.31 (+0.03%) | -4.01 pts | 22 | 64% of 11 | -1.79% |
| 14 | ETH | RSI buy the dip | $997.45 | $-2.55 (-0.26%) | -3.86 pts | 20 | 50% of 10 | -2.05% |
| 15 | BTC | Breakout | $995.99 | $-4.01 (-0.40%) | -5.73 pts | 14 | 29% of 7 | -5.21% |
| 16 | SOL | Moving average 9/21 (fast) | $994.61 | $-5.39 (-0.54%) | -5.56 pts | 38 | 32% of 19 | -2.60% |
| 17 | XRP | Breakout | $987.11 | $-12.89 (-1.29%) | -5.33 pts | 14 | 14% of 7 | -4.09% |
| 18 | BTC | Moving average 9/21 (fast) | $986.91 | $-13.09 (-1.31%) | -6.64 pts | 42 | 24% of 21 | -5.04% |
| 19 | ETH | Breakout | $980.66 | $-19.34 (-1.93%) | -5.54 pts | 16 | 38% of 8 | -3.18% |
| 20 | XRP | Moving average 9/21 (fast) | $965.61 | $-34.39 (-3.44%) | -7.48 pts | 41 | 20% of 20 | -4.66% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
