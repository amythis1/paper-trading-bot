# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,889.56 | Moving average 50/200 (slow) | $17.24 (+1.72%) | +6.41% | 2026-12-07 03:37 |
| ETH | $1,462.41 | Moving average 50/200 (slow) | $21.03 (+2.10%) | +4.91% | 2026-12-07 03:37 |
| SOL | $61.20 | Breakout | $14.34 (+1.43%) | +3.82% | 2026-12-07 03:37 |
| XRP | $0.7747 | Moving average 50/200 (slow) | $4.27 (+0.43%) | +4.23% | 2026-12-07 03:37 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,064.07 | $64.07 (+6.41%) | - | 1 | - | -3.46% |
| 2 | ETH | Buy and hold (benchmark) | $1,049.06 | $49.06 (+4.91%) | - | 1 | - | -3.18% |
| 3 | XRP | Buy and hold (benchmark) | $1,042.32 | $42.32 (+4.23%) | - | 1 | - | -2.90% |
| 4 | SOL | Buy and hold (benchmark) | $1,038.19 | $38.19 (+3.82%) | - | 1 | - | -4.04% |
| 5 | ETH | Moving average 50/200 (slow) | $1,021.03 | $21.03 (+2.10%) | -2.80 pts | 9 | 75% of 4 | -2.87% |
| 6 | BTC | Moving average 50/200 (slow) | $1,017.24 | $17.24 (+1.72%) | -4.68 pts | 9 | 25% of 4 | -5.81% |
| 7 | SOL | Breakout | $1,014.34 | $14.34 (+1.43%) | -2.39 pts | 18 | 44% of 9 | -2.51% |
| 8 | SOL | Moving average 50/200 (slow) | $1,013.41 | $13.41 (+1.34%) | -2.48 pts | 9 | 50% of 4 | -4.14% |
| 9 | BTC | Breakout | $1,007.90 | $7.90 (+0.79%) | -5.62 pts | 20 | 40% of 10 | -5.31% |
| 10 | XRP | Moving average 50/200 (slow) | $1,004.27 | $4.27 (+0.43%) | -3.80 pts | 9 | 25% of 4 | -4.35% |
| 11 | ETH | RSI buy the dip | $995.81 | $-4.19 (-0.42%) | -5.32 pts | 33 | 56% of 16 | -2.96% |
| 12 | SOL | RSI buy the dip | $995.30 | $-4.70 (-0.47%) | -4.29 pts | 35 | 65% of 17 | -3.03% |
| 13 | BTC | RSI buy the dip | $988.24 | $-11.76 (-1.18%) | -7.58 pts | 33 | 56% of 16 | -3.12% |
| 14 | XRP | RSI buy the dip | $984.74 | $-15.26 (-1.53%) | -5.76 pts | 33 | 56% of 16 | -2.99% |
| 15 | XRP | Breakout | $983.13 | $-16.87 (-1.69%) | -5.92 pts | 22 | 27% of 11 | -4.48% |
| 16 | ETH | Breakout | $969.20 | $-30.80 (-3.08%) | -7.99 pts | 26 | 31% of 13 | -5.27% |
| 17 | BTC | Moving average 9/21 (fast) | $963.69 | $-36.31 (-3.63%) | -10.04 pts | 78 | 21% of 39 | -8.11% |
| 18 | ETH | Moving average 9/21 (fast) | $961.41 | $-38.59 (-3.86%) | -8.76 pts | 72 | 28% of 36 | -6.32% |
| 19 | SOL | Moving average 9/21 (fast) | $941.53 | $-58.47 (-5.85%) | -9.67 pts | 70 | 23% of 35 | -7.72% |
| 20 | XRP | Moving average 9/21 (fast) | $939.47 | $-60.53 (-6.05%) | -10.29 pts | 72 | 17% of 36 | -7.54% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
