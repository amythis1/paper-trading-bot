# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,652.58 | Moving average 50/200 (slow) | $42.94 (+4.29%) | +5.87% | 2026-12-06 20:02 |
| ETH | $1,450.71 | Moving average 50/200 (slow) | $19.83 (+1.98%) | +4.07% | 2026-12-06 20:02 |
| SOL | $62.02 | Moving average 50/200 (slow) | $41.05 (+4.11%) | +5.21% | 2026-12-06 20:02 |
| XRP | $0.7745 | Moving average 50/200 (slow) | $30.14 (+3.01%) | +4.21% | 2026-12-06 20:02 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,058.69 | $58.69 (+5.87%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,052.10 | $52.10 (+5.21%) | - | 1 | - | -2.93% |
| 3 | BTC | Moving average 50/200 (slow) | $1,042.94 | $42.94 (+4.29%) | -1.58 pts | 4 | 50% of 2 | -3.31% |
| 4 | XRP | Buy and hold (benchmark) | $1,042.05 | $42.05 (+4.21%) | - | 1 | - | -2.49% |
| 5 | SOL | Moving average 50/200 (slow) | $1,041.05 | $41.05 (+4.11%) | -1.10 pts | 4 | 100% of 2 | -2.93% |
| 6 | ETH | Buy and hold (benchmark) | $1,040.66 | $40.66 (+4.07%) | - | 1 | - | -2.87% |
| 7 | XRP | Moving average 50/200 (slow) | $1,030.14 | $30.14 (+3.01%) | -1.19 pts | 4 | 50% of 2 | -2.41% |
| 8 | SOL | Breakout | $1,028.24 | $28.24 (+2.82%) | -2.39 pts | 11 | 60% of 5 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,019.83 | $19.83 (+1.98%) | -2.08 pts | 6 | 100% of 3 | -2.87% |
| 10 | BTC | RSI buy the dip | $1,009.31 | $9.31 (+0.93%) | -4.94 pts | 28 | 57% of 14 | -1.27% |
| 11 | SOL | RSI buy the dip | $1,005.03 | $5.03 (+0.50%) | -4.71 pts | 24 | 75% of 12 | -1.86% |
| 12 | BTC | Breakout | $1,003.05 | $3.05 (+0.31%) | -5.56 pts | 15 | 29% of 7 | -5.31% |
| 13 | ETH | RSI buy the dip | $1,002.43 | $2.43 (+0.24%) | -3.82 pts | 24 | 58% of 12 | -2.05% |
| 14 | XRP | RSI buy the dip | $997.28 | $-2.72 (-0.27%) | -4.48 pts | 24 | 58% of 12 | -1.79% |
| 15 | ETH | Moving average 9/21 (fast) | $996.23 | $-3.77 (-0.38%) | -4.44 pts | 41 | 30% of 20 | -3.08% |
| 16 | SOL | Moving average 9/21 (fast) | $991.56 | $-8.44 (-0.84%) | -6.05 pts | 43 | 29% of 21 | -2.60% |
| 17 | BTC | Moving average 9/21 (fast) | $991.20 | $-8.80 (-0.88%) | -6.75 pts | 47 | 22% of 23 | -5.86% |
| 18 | XRP | Breakout | $989.32 | $-10.68 (-1.07%) | -5.27 pts | 15 | 14% of 7 | -4.27% |
| 19 | ETH | Breakout | $973.39 | $-26.61 (-2.66%) | -6.73 pts | 19 | 33% of 9 | -4.01% |
| 20 | XRP | Moving average 9/21 (fast) | $965.44 | $-34.56 (-3.46%) | -7.66 pts | 47 | 17% of 23 | -5.45% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
