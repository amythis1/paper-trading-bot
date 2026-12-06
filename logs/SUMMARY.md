# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,758.91 | Moving average 50/200 (slow) | $41.88 (+4.19%) | +6.11% | 2026-12-06 20:32 |
| ETH | $1,457.09 | Moving average 50/200 (slow) | $22.22 (+2.22%) | +4.52% | 2026-12-06 20:32 |
| SOL | $62.24 | Moving average 50/200 (slow) | $42.19 (+4.22%) | +5.58% | 2026-12-06 20:32 |
| XRP | $0.7808 | Moving average 50/200 (slow) | $32.28 (+3.23%) | +5.05% | 2026-12-06 20:32 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,061.11 | $61.11 (+6.11%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,055.83 | $55.83 (+5.58%) | - | 1 | - | -2.93% |
| 3 | XRP | Buy and hold (benchmark) | $1,050.53 | $50.53 (+5.05%) | - | 1 | - | -2.49% |
| 4 | ETH | Buy and hold (benchmark) | $1,045.24 | $45.24 (+4.52%) | - | 1 | - | -2.87% |
| 5 | SOL | Moving average 50/200 (slow) | $1,042.19 | $42.19 (+4.22%) | -1.36 pts | 5 | 100% of 2 | -2.93% |
| 6 | BTC | Moving average 50/200 (slow) | $1,041.88 | $41.88 (+4.19%) | -1.92 pts | 5 | 50% of 2 | -3.52% |
| 7 | XRP | Moving average 50/200 (slow) | $1,032.28 | $32.28 (+3.23%) | -1.82 pts | 5 | 50% of 2 | -2.41% |
| 8 | SOL | Breakout | $1,031.88 | $31.88 (+3.19%) | -2.39 pts | 11 | 60% of 5 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,022.22 | $22.22 (+2.22%) | -2.30 pts | 7 | 100% of 3 | -2.87% |
| 10 | BTC | RSI buy the dip | $1,009.31 | $9.31 (+0.93%) | -5.18 pts | 28 | 57% of 14 | -1.27% |
| 11 | SOL | RSI buy the dip | $1,007.91 | $7.91 (+0.79%) | -4.79 pts | 25 | 75% of 12 | -1.86% |
| 12 | BTC | Breakout | $1,005.34 | $5.34 (+0.53%) | -5.58 pts | 15 | 29% of 7 | -5.31% |
| 13 | ETH | RSI buy the dip | $1,002.43 | $2.43 (+0.24%) | -4.28 pts | 24 | 58% of 12 | -2.05% |
| 14 | ETH | Moving average 9/21 (fast) | $997.99 | $-2.01 (-0.20%) | -4.73 pts | 43 | 33% of 21 | -3.08% |
| 15 | XRP | Breakout | $997.37 | $-2.63 (-0.26%) | -5.32 pts | 15 | 14% of 7 | -4.27% |
| 16 | XRP | RSI buy the dip | $997.28 | $-2.72 (-0.27%) | -5.33 pts | 24 | 58% of 12 | -1.79% |
| 17 | SOL | Moving average 9/21 (fast) | $989.90 | $-10.10 (-1.01%) | -6.59 pts | 45 | 32% of 22 | -2.60% |
| 18 | BTC | Moving average 9/21 (fast) | $988.54 | $-11.46 (-1.15%) | -7.26 pts | 49 | 25% of 24 | -5.86% |
| 19 | ETH | Breakout | $977.67 | $-22.33 (-2.23%) | -6.76 pts | 19 | 33% of 9 | -4.01% |
| 20 | XRP | Moving average 9/21 (fast) | $968.12 | $-31.88 (-3.19%) | -8.24 pts | 49 | 21% of 24 | -5.45% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
