# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,708.14 | Moving average 50/200 (slow) | $40.75 (+4.08%) | +6.00% | 2026-12-06 21:32 |
| ETH | $1,445.71 | Moving average 50/200 (slow) | $14.24 (+1.42%) | +3.71% | 2026-12-06 21:32 |
| SOL | $61.95 | Moving average 50/200 (slow) | $37.33 (+3.73%) | +5.09% | 2026-12-06 21:32 |
| XRP | $0.7762 | Moving average 50/200 (slow) | $26.20 (+2.62%) | +4.43% | 2026-12-06 21:32 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,059.95 | $59.95 (+6.00%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,050.91 | $50.91 (+5.09%) | - | 1 | - | -2.93% |
| 3 | XRP | Buy and hold (benchmark) | $1,044.34 | $44.34 (+4.43%) | - | 1 | - | -2.49% |
| 4 | BTC | Moving average 50/200 (slow) | $1,040.75 | $40.75 (+4.08%) | -1.92 pts | 5 | 50% of 2 | -3.68% |
| 5 | SOL | Moving average 50/200 (slow) | $1,037.33 | $37.33 (+3.73%) | -1.36 pts | 5 | 100% of 2 | -2.93% |
| 6 | ETH | Buy and hold (benchmark) | $1,037.08 | $37.08 (+3.71%) | - | 1 | - | -2.87% |
| 7 | SOL | Breakout | $1,026.38 | $26.38 (+2.64%) | -2.45 pts | 12 | 50% of 6 | -2.51% |
| 8 | XRP | Moving average 50/200 (slow) | $1,026.20 | $26.20 (+2.62%) | -1.81 pts | 5 | 50% of 2 | -2.43% |
| 9 | ETH | Moving average 50/200 (slow) | $1,014.24 | $14.24 (+1.42%) | -2.28 pts | 7 | 100% of 3 | -2.87% |
| 10 | BTC | RSI buy the dip | $1,008.24 | $8.24 (+0.82%) | -5.17 pts | 29 | 57% of 14 | -1.27% |
| 11 | SOL | RSI buy the dip | $1,006.65 | $6.65 (+0.67%) | -4.43 pts | 28 | 71% of 14 | -1.86% |
| 12 | BTC | Breakout | $1,002.02 | $2.02 (+0.20%) | -5.79 pts | 16 | 38% of 8 | -5.31% |
| 13 | ETH | RSI buy the dip | $996.86 | $-3.14 (-0.31%) | -4.02 pts | 25 | 58% of 12 | -2.05% |
| 14 | XRP | RSI buy the dip | $995.77 | $-4.23 (-0.42%) | -4.86 pts | 25 | 58% of 12 | -1.79% |
| 15 | ETH | Moving average 9/21 (fast) | $992.69 | $-7.31 (-0.73%) | -4.44 pts | 46 | 35% of 23 | -3.08% |
| 16 | XRP | Breakout | $991.90 | $-8.10 (-0.81%) | -5.24 pts | 16 | 25% of 8 | -4.27% |
| 17 | BTC | Moving average 9/21 (fast) | $981.16 | $-18.84 (-1.88%) | -7.88 pts | 53 | 23% of 26 | -5.86% |
| 18 | SOL | Moving average 9/21 (fast) | $979.46 | $-20.54 (-2.05%) | -7.14 pts | 49 | 29% of 24 | -3.49% |
| 19 | ETH | Breakout | $972.50 | $-27.50 (-2.75%) | -6.46 pts | 20 | 30% of 10 | -4.01% |
| 20 | XRP | Moving average 9/21 (fast) | $965.56 | $-34.44 (-3.44%) | -7.88 pts | 51 | 20% of 25 | -5.45% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
