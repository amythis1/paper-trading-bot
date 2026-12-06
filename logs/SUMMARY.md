# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,191.96 | Moving average 50/200 (slow) | $42.94 (+4.29%) | +4.82% | 2026-12-06 19:02 |
| ETH | $1,446.46 | Moving average 50/200 (slow) | $19.83 (+1.98%) | +3.76% | 2026-12-06 19:02 |
| SOL | $61.82 | Moving average 50/200 (slow) | $41.05 (+4.11%) | +4.87% | 2026-12-06 19:02 |
| XRP | $0.7707 | Moving average 50/200 (slow) | $30.14 (+3.01%) | +3.69% | 2026-12-06 19:02 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | SOL | Buy and hold (benchmark) | $1,048.70 | $48.70 (+4.87%) | - | 1 | - | -2.93% |
| 2 | BTC | Buy and hold (benchmark) | $1,048.24 | $48.24 (+4.82%) | - | 1 | - | -3.15% |
| 3 | BTC | Moving average 50/200 (slow) | $1,042.94 | $42.94 (+4.29%) | -0.53 pts | 4 | 50% of 2 | -3.31% |
| 4 | SOL | Moving average 50/200 (slow) | $1,041.05 | $41.05 (+4.11%) | -0.76 pts | 4 | 100% of 2 | -2.93% |
| 5 | ETH | Buy and hold (benchmark) | $1,037.61 | $37.61 (+3.76%) | - | 1 | - | -2.87% |
| 6 | XRP | Buy and hold (benchmark) | $1,036.94 | $36.94 (+3.69%) | - | 1 | - | -2.41% |
| 7 | XRP | Moving average 50/200 (slow) | $1,030.14 | $30.14 (+3.01%) | -0.68 pts | 4 | 50% of 2 | -2.41% |
| 8 | SOL | Breakout | $1,026.61 | $26.61 (+2.66%) | -2.21 pts | 10 | 60% of 5 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,019.83 | $19.83 (+1.98%) | -1.78 pts | 6 | 100% of 3 | -2.87% |
| 10 | BTC | RSI buy the dip | $1,006.07 | $6.07 (+0.61%) | -4.22 pts | 25 | 58% of 12 | -1.17% |
| 11 | SOL | RSI buy the dip | $1,005.77 | $5.77 (+0.58%) | -4.29 pts | 21 | 80% of 10 | -1.86% |
| 12 | ETH | RSI buy the dip | $999.34 | $-0.66 (-0.07%) | -3.83 pts | 22 | 55% of 11 | -2.05% |
| 13 | SOL | Moving average 9/21 (fast) | $997.48 | $-2.52 (-0.25%) | -5.12 pts | 39 | 32% of 19 | -2.60% |
| 14 | XRP | RSI buy the dip | $997.24 | $-2.76 (-0.28%) | -3.97 pts | 23 | 64% of 11 | -1.79% |
| 15 | BTC | Breakout | $995.99 | $-4.01 (-0.40%) | -5.22 pts | 14 | 29% of 7 | -5.21% |
| 16 | ETH | Moving average 9/21 (fast) | $995.65 | $-4.35 (-0.43%) | -4.20 pts | 39 | 32% of 19 | -3.08% |
| 17 | XRP | Breakout | $987.11 | $-12.89 (-1.29%) | -4.98 pts | 14 | 14% of 7 | -4.09% |
| 18 | BTC | Moving average 9/21 (fast) | $983.55 | $-16.45 (-1.64%) | -6.47 pts | 45 | 23% of 22 | -5.36% |
| 19 | ETH | Breakout | $979.36 | $-20.64 (-2.06%) | -5.83 pts | 17 | 38% of 8 | -3.21% |
| 20 | XRP | Moving average 9/21 (fast) | $961.84 | $-38.16 (-3.82%) | -7.51 pts | 44 | 18% of 22 | -4.97% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
