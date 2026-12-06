# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,100.01 | Moving average 50/200 (slow) | $42.94 (+4.29%) | +4.62% | 2026-12-06 19:32 |
| ETH | $1,438.72 | Moving average 50/200 (slow) | $19.83 (+1.98%) | +3.21% | 2026-12-06 19:32 |
| SOL | $61.83 | Moving average 50/200 (slow) | $41.05 (+4.11%) | +4.89% | 2026-12-06 19:32 |
| XRP | $0.7677 | Moving average 50/200 (slow) | $30.14 (+3.01%) | +3.29% | 2026-12-06 19:32 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | SOL | Buy and hold (benchmark) | $1,048.87 | $48.87 (+4.89%) | - | 1 | - | -2.93% |
| 2 | BTC | Buy and hold (benchmark) | $1,046.15 | $46.15 (+4.62%) | - | 1 | - | -3.15% |
| 3 | BTC | Moving average 50/200 (slow) | $1,042.94 | $42.94 (+4.29%) | -0.32 pts | 4 | 50% of 2 | -3.31% |
| 4 | SOL | Moving average 50/200 (slow) | $1,041.05 | $41.05 (+4.11%) | -0.78 pts | 4 | 100% of 2 | -2.93% |
| 5 | XRP | Buy and hold (benchmark) | $1,032.91 | $32.91 (+3.29%) | - | 1 | - | -2.49% |
| 6 | ETH | Buy and hold (benchmark) | $1,032.06 | $32.06 (+3.21%) | - | 1 | - | -2.87% |
| 7 | XRP | Moving average 50/200 (slow) | $1,030.14 | $30.14 (+3.01%) | -0.28 pts | 4 | 50% of 2 | -2.41% |
| 8 | SOL | Breakout | $1,025.09 | $25.09 (+2.51%) | -2.38 pts | 11 | 60% of 5 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,019.83 | $19.83 (+1.98%) | -1.22 pts | 6 | 100% of 3 | -2.87% |
| 10 | SOL | RSI buy the dip | $1,005.03 | $5.03 (+0.50%) | -4.38 pts | 24 | 75% of 12 | -1.86% |
| 11 | BTC | RSI buy the dip | $1,002.90 | $2.90 (+0.29%) | -4.33 pts | 27 | 54% of 13 | -1.27% |
| 12 | ETH | RSI buy the dip | $998.15 | $-1.85 (-0.19%) | -3.39 pts | 23 | 55% of 11 | -2.05% |
| 13 | BTC | Breakout | $995.99 | $-4.01 (-0.40%) | -5.02 pts | 14 | 29% of 7 | -5.21% |
| 14 | XRP | RSI buy the dip | $993.36 | $-6.64 (-0.66%) | -3.95 pts | 23 | 64% of 11 | -1.79% |
| 15 | ETH | Moving average 9/21 (fast) | $993.32 | $-6.68 (-0.67%) | -3.87 pts | 40 | 30% of 20 | -3.08% |
| 16 | SOL | Moving average 9/21 (fast) | $992.27 | $-7.73 (-0.77%) | -5.66 pts | 41 | 30% of 20 | -2.60% |
| 17 | XRP | Breakout | $987.11 | $-12.89 (-1.29%) | -4.58 pts | 14 | 14% of 7 | -4.09% |
| 18 | BTC | Moving average 9/21 (fast) | $979.46 | $-20.54 (-2.05%) | -6.67 pts | 47 | 22% of 23 | -5.76% |
| 19 | ETH | Breakout | $973.33 | $-26.67 (-2.67%) | -5.87 pts | 18 | 33% of 9 | -3.80% |
| 20 | XRP | Moving average 9/21 (fast) | $956.97 | $-43.03 (-4.30%) | -7.59 pts | 47 | 17% of 23 | -5.45% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
