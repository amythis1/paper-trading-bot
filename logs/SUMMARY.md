# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,707.56 | Moving average 50/200 (slow) | $40.74 (+4.07%) | +5.99% | 2026-12-06 21:02 |
| ETH | $1,449.56 | Moving average 50/200 (slow) | $16.94 (+1.69%) | +3.98% | 2026-12-06 21:02 |
| SOL | $62.17 | Moving average 50/200 (slow) | $41.02 (+4.10%) | +5.46% | 2026-12-06 21:02 |
| XRP | $0.7766 | Moving average 50/200 (slow) | $26.73 (+2.67%) | +4.49% | 2026-12-06 21:02 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,059.94 | $59.94 (+5.99%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,054.64 | $54.64 (+5.46%) | - | 1 | - | -2.93% |
| 3 | XRP | Buy and hold (benchmark) | $1,044.88 | $44.88 (+4.49%) | - | 1 | - | -2.49% |
| 4 | SOL | Moving average 50/200 (slow) | $1,041.02 | $41.02 (+4.10%) | -1.36 pts | 5 | 100% of 2 | -2.93% |
| 5 | BTC | Moving average 50/200 (slow) | $1,040.74 | $40.74 (+4.07%) | -1.92 pts | 5 | 50% of 2 | -3.52% |
| 6 | ETH | Buy and hold (benchmark) | $1,039.84 | $39.84 (+3.98%) | - | 1 | - | -2.87% |
| 7 | SOL | Breakout | $1,030.72 | $30.72 (+3.07%) | -2.39 pts | 11 | 60% of 5 | -2.51% |
| 8 | XRP | Moving average 50/200 (slow) | $1,026.73 | $26.73 (+2.67%) | -1.82 pts | 5 | 50% of 2 | -2.41% |
| 9 | ETH | Moving average 50/200 (slow) | $1,016.94 | $16.94 (+1.69%) | -2.29 pts | 7 | 100% of 3 | -2.87% |
| 10 | SOL | RSI buy the dip | $1,011.24 | $11.24 (+1.12%) | -4.34 pts | 27 | 77% of 13 | -1.86% |
| 11 | BTC | RSI buy the dip | $1,008.23 | $8.23 (+0.82%) | -5.17 pts | 29 | 57% of 14 | -1.27% |
| 12 | BTC | Breakout | $1,002.02 | $2.02 (+0.20%) | -5.79 pts | 16 | 38% of 8 | -5.31% |
| 13 | ETH | RSI buy the dip | $999.52 | $-0.48 (-0.05%) | -4.03 pts | 25 | 58% of 12 | -2.05% |
| 14 | XRP | RSI buy the dip | $996.28 | $-3.72 (-0.37%) | -4.86 pts | 25 | 58% of 12 | -1.79% |
| 15 | ETH | Moving average 9/21 (fast) | $994.98 | $-5.02 (-0.50%) | -4.49 pts | 44 | 36% of 22 | -3.08% |
| 16 | XRP | Breakout | $991.90 | $-8.10 (-0.81%) | -5.30 pts | 16 | 25% of 8 | -4.27% |
| 17 | BTC | Moving average 9/21 (fast) | $985.71 | $-14.29 (-1.43%) | -7.42 pts | 51 | 24% of 25 | -5.86% |
| 18 | SOL | Moving average 9/21 (fast) | $983.32 | $-16.68 (-1.67%) | -7.13 pts | 47 | 30% of 23 | -3.05% |
| 19 | ETH | Breakout | $972.50 | $-27.50 (-2.75%) | -6.73 pts | 20 | 30% of 10 | -4.01% |
| 20 | XRP | Moving average 9/21 (fast) | $966.41 | $-33.59 (-3.36%) | -7.85 pts | 50 | 20% of 25 | -5.45% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
