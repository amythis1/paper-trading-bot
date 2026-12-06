# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,173.40 | Moving average 50/200 (slow) | $49.12 (+4.91%) | +4.78% | 2026-12-06 15:15 |
| ETH | $1,431.27 | Moving average 50/200 (slow) | $12.47 (+1.25%) | +2.67% | 2026-12-06 15:15 |
| SOL | $61.49 | Moving average 50/200 (slow) | $32.69 (+3.27%) | +4.31% | 2026-12-06 15:15 |
| XRP | $0.7716 | Moving average 50/200 (slow) | $29.84 (+2.98%) | +3.82% | 2026-12-06 15:15 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,049.12 | $49.12 (+4.91%) | +0.13 pts | 2 | 100% of 1 | -3.15% |
| 2 | BTC | Buy and hold (benchmark) | $1,047.82 | $47.82 (+4.78%) | - | 1 | - | -3.15% |
| 3 | SOL | Buy and hold (benchmark) | $1,043.11 | $43.11 (+4.31%) | - | 1 | - | -2.93% |
| 4 | XRP | Buy and hold (benchmark) | $1,038.15 | $38.15 (+3.82%) | - | 1 | - | -2.41% |
| 5 | SOL | Moving average 50/200 (slow) | $1,032.69 | $32.69 (+3.27%) | -1.04 pts | 3 | 100% of 1 | -2.93% |
| 6 | XRP | Moving average 50/200 (slow) | $1,029.84 | $29.84 (+2.98%) | -0.83 pts | 3 | 0% of 1 | -2.41% |
| 7 | ETH | Buy and hold (benchmark) | $1,026.72 | $26.72 (+2.67%) | - | 1 | - | -2.87% |
| 8 | SOL | RSI buy the dip | $1,017.79 | $17.79 (+1.78%) | -2.53 pts | 17 | 88% of 8 | -1.67% |
| 9 | SOL | Breakout | $1,015.09 | $15.09 (+1.51%) | -2.80 pts | 9 | 50% of 4 | -2.51% |
| 10 | BTC | Breakout | $1,014.62 | $14.62 (+1.46%) | -3.32 pts | 10 | 40% of 5 | -3.44% |
| 11 | ETH | Moving average 50/200 (slow) | $1,012.47 | $12.47 (+1.25%) | -1.42 pts | 5 | 100% of 2 | -2.87% |
| 12 | BTC | RSI buy the dip | $1,010.65 | $10.65 (+1.07%) | -3.72 pts | 18 | 78% of 9 | -1.17% |
| 13 | BTC | Moving average 9/21 (fast) | $999.98 | $-0.02 (-0.00%) | -4.78 pts | 31 | 20% of 15 | -3.90% |
| 14 | XRP | RSI buy the dip | $999.88 | $-0.12 (-0.01%) | -3.83 pts | 15 | 71% of 7 | -1.79% |
| 15 | XRP | Breakout | $999.22 | $-0.78 (-0.08%) | -3.89 pts | 10 | 20% of 5 | -2.91% |
| 16 | ETH | RSI buy the dip | $999.17 | $-0.83 (-0.08%) | -2.75 pts | 15 | 57% of 7 | -2.05% |
| 17 | ETH | Moving average 9/21 (fast) | $996.51 | $-3.49 (-0.35%) | -3.02 pts | 27 | 31% of 13 | -3.08% |
| 18 | SOL | Moving average 9/21 (fast) | $992.02 | $-7.98 (-0.80%) | -5.11 pts | 29 | 29% of 14 | -2.60% |
| 19 | ETH | Breakout | $987.17 | $-12.83 (-1.28%) | -3.95 pts | 12 | 33% of 6 | -2.44% |
| 20 | XRP | Moving average 9/21 (fast) | $972.92 | $-27.08 (-2.71%) | -6.52 pts | 31 | 13% of 15 | -4.01% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
