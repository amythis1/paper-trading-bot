# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,040.21 | Moving average 50/200 (slow) | $42.94 (+4.29%) | +4.48% | 2026-12-06 18:46 |
| ETH | $1,443.23 | Moving average 50/200 (slow) | $19.83 (+1.98%) | +3.53% | 2026-12-06 18:46 |
| SOL | $61.47 | Moving average 50/200 (slow) | $41.05 (+4.11%) | +4.28% | 2026-12-06 18:46 |
| XRP | $0.7709 | Moving average 50/200 (slow) | $30.14 (+3.01%) | +3.72% | 2026-12-06 18:46 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,044.80 | $44.80 (+4.48%) | - | 1 | - | -3.15% |
| 2 | BTC | Moving average 50/200 (slow) | $1,042.94 | $42.94 (+4.29%) | -0.19 pts | 4 | 50% of 2 | -3.31% |
| 3 | SOL | Buy and hold (benchmark) | $1,042.77 | $42.77 (+4.28%) | - | 1 | - | -2.93% |
| 4 | SOL | Moving average 50/200 (slow) | $1,041.05 | $41.05 (+4.11%) | -0.17 pts | 4 | 100% of 2 | -2.93% |
| 5 | XRP | Buy and hold (benchmark) | $1,037.21 | $37.21 (+3.72%) | - | 1 | - | -2.41% |
| 6 | ETH | Buy and hold (benchmark) | $1,035.30 | $35.30 (+3.53%) | - | 1 | - | -2.87% |
| 7 | XRP | Moving average 50/200 (slow) | $1,030.14 | $30.14 (+3.01%) | -0.71 pts | 4 | 50% of 2 | -2.41% |
| 8 | SOL | Breakout | $1,026.61 | $26.61 (+2.66%) | -1.62 pts | 10 | 60% of 5 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,019.83 | $19.83 (+1.98%) | -1.55 pts | 6 | 100% of 3 | -2.87% |
| 10 | BTC | RSI buy the dip | $1,002.77 | $2.77 (+0.28%) | -4.20 pts | 25 | 58% of 12 | -1.17% |
| 11 | SOL | RSI buy the dip | $1,000.07 | $0.07 (+0.01%) | -4.27 pts | 21 | 80% of 10 | -1.86% |
| 12 | ETH | Moving average 9/21 (fast) | $999.37 | $-0.63 (-0.06%) | -3.59 pts | 37 | 33% of 18 | -3.08% |
| 13 | ETH | RSI buy the dip | $999.34 | $-0.66 (-0.07%) | -3.60 pts | 22 | 55% of 11 | -2.05% |
| 14 | XRP | RSI buy the dip | $997.50 | $-2.50 (-0.25%) | -3.97 pts | 23 | 64% of 11 | -1.79% |
| 15 | BTC | Breakout | $995.99 | $-4.01 (-0.40%) | -4.88 pts | 14 | 29% of 7 | -5.21% |
| 16 | SOL | Moving average 9/21 (fast) | $994.61 | $-5.39 (-0.54%) | -4.82 pts | 38 | 32% of 19 | -2.60% |
| 17 | XRP | Breakout | $987.11 | $-12.89 (-1.29%) | -5.01 pts | 14 | 14% of 7 | -4.09% |
| 18 | BTC | Moving average 9/21 (fast) | $984.86 | $-15.14 (-1.51%) | -5.99 pts | 43 | 24% of 21 | -5.24% |
| 19 | ETH | Breakout | $980.66 | $-19.34 (-1.93%) | -5.46 pts | 16 | 38% of 8 | -3.18% |
| 20 | XRP | Moving average 9/21 (fast) | $961.84 | $-38.16 (-3.82%) | -7.54 pts | 44 | 18% of 22 | -4.97% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
