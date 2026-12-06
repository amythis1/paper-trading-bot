# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,226.41 | Moving average 50/200 (slow) | $42.94 (+4.29%) | +4.90% | 2026-12-06 19:01 |
| ETH | $1,447.76 | Moving average 50/200 (slow) | $19.83 (+1.98%) | +3.85% | 2026-12-06 19:01 |
| SOL | $61.85 | Moving average 50/200 (slow) | $41.05 (+4.11%) | +4.92% | 2026-12-06 19:01 |
| XRP | $0.7714 | Moving average 50/200 (slow) | $30.14 (+3.01%) | +3.79% | 2026-12-06 19:01 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | SOL | Buy and hold (benchmark) | $1,049.21 | $49.21 (+4.92%) | - | 1 | - | -2.93% |
| 2 | BTC | Buy and hold (benchmark) | $1,049.02 | $49.02 (+4.90%) | - | 1 | - | -3.15% |
| 3 | BTC | Moving average 50/200 (slow) | $1,042.94 | $42.94 (+4.29%) | -0.61 pts | 4 | 50% of 2 | -3.31% |
| 4 | SOL | Moving average 50/200 (slow) | $1,041.05 | $41.05 (+4.11%) | -0.82 pts | 4 | 100% of 2 | -2.93% |
| 5 | ETH | Buy and hold (benchmark) | $1,038.55 | $38.55 (+3.85%) | - | 1 | - | -2.87% |
| 6 | XRP | Buy and hold (benchmark) | $1,037.88 | $37.88 (+3.79%) | - | 1 | - | -2.41% |
| 7 | XRP | Moving average 50/200 (slow) | $1,030.14 | $30.14 (+3.01%) | -0.77 pts | 4 | 50% of 2 | -2.41% |
| 8 | SOL | Breakout | $1,026.61 | $26.61 (+2.66%) | -2.26 pts | 10 | 60% of 5 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,019.83 | $19.83 (+1.98%) | -1.87 pts | 6 | 100% of 3 | -2.87% |
| 10 | BTC | RSI buy the dip | $1,006.82 | $6.82 (+0.68%) | -4.22 pts | 25 | 58% of 12 | -1.17% |
| 11 | SOL | RSI buy the dip | $1,006.25 | $6.25 (+0.63%) | -4.30 pts | 21 | 80% of 10 | -1.86% |
| 12 | ETH | RSI buy the dip | $999.34 | $-0.66 (-0.07%) | -3.92 pts | 22 | 55% of 11 | -2.05% |
| 13 | XRP | RSI buy the dip | $998.14 | $-1.86 (-0.19%) | -3.97 pts | 23 | 64% of 11 | -1.79% |
| 14 | SOL | Moving average 9/21 (fast) | $997.97 | $-2.03 (-0.20%) | -5.12 pts | 39 | 32% of 19 | -2.60% |
| 15 | ETH | Moving average 9/21 (fast) | $996.65 | $-3.35 (-0.33%) | -4.19 pts | 38 | 32% of 19 | -3.08% |
| 16 | BTC | Breakout | $995.99 | $-4.01 (-0.40%) | -5.30 pts | 14 | 29% of 7 | -5.21% |
| 17 | XRP | Breakout | $987.11 | $-12.89 (-1.29%) | -5.08 pts | 14 | 14% of 7 | -4.09% |
| 18 | BTC | Moving average 9/21 (fast) | $984.54 | $-15.46 (-1.55%) | -6.45 pts | 44 | 23% of 22 | -5.27% |
| 19 | ETH | Breakout | $980.24 | $-19.76 (-1.98%) | -5.83 pts | 17 | 38% of 8 | -3.18% |
| 20 | XRP | Moving average 9/21 (fast) | $961.84 | $-38.16 (-3.82%) | -7.60 pts | 44 | 18% of 22 | -4.97% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
