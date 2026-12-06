# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,655.13 | Moving average 50/200 (slow) | $39.57 (+3.96%) | +5.88% | 2026-12-06 21:17 |
| ETH | $1,446.44 | Moving average 50/200 (slow) | $14.75 (+1.48%) | +3.76% | 2026-12-06 21:17 |
| SOL | $61.80 | Moving average 50/200 (slow) | $34.82 (+3.48%) | +4.84% | 2026-12-06 21:17 |
| XRP | $0.7761 | Moving average 50/200 (slow) | $26.07 (+2.61%) | +4.42% | 2026-12-06 21:17 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,058.75 | $58.75 (+5.88%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,048.36 | $48.36 (+4.84%) | - | 1 | - | -2.93% |
| 3 | XRP | Buy and hold (benchmark) | $1,044.21 | $44.21 (+4.42%) | - | 1 | - | -2.49% |
| 4 | BTC | Moving average 50/200 (slow) | $1,039.57 | $39.57 (+3.96%) | -1.92 pts | 5 | 50% of 2 | -3.68% |
| 5 | ETH | Buy and hold (benchmark) | $1,037.60 | $37.60 (+3.76%) | - | 1 | - | -2.87% |
| 6 | SOL | Moving average 50/200 (slow) | $1,034.82 | $34.82 (+3.48%) | -1.35 pts | 5 | 100% of 2 | -2.93% |
| 7 | SOL | Breakout | $1,026.38 | $26.38 (+2.64%) | -2.20 pts | 12 | 50% of 6 | -2.51% |
| 8 | XRP | Moving average 50/200 (slow) | $1,026.07 | $26.07 (+2.61%) | -1.81 pts | 5 | 50% of 2 | -2.43% |
| 9 | ETH | Moving average 50/200 (slow) | $1,014.75 | $14.75 (+1.48%) | -2.28 pts | 7 | 100% of 3 | -2.87% |
| 10 | BTC | RSI buy the dip | $1,007.10 | $7.10 (+0.71%) | -5.17 pts | 29 | 57% of 14 | -1.27% |
| 11 | SOL | RSI buy the dip | $1,005.22 | $5.22 (+0.52%) | -4.31 pts | 27 | 77% of 13 | -1.86% |
| 12 | BTC | Breakout | $1,002.02 | $2.02 (+0.20%) | -5.67 pts | 16 | 38% of 8 | -5.31% |
| 13 | ETH | RSI buy the dip | $997.37 | $-2.63 (-0.26%) | -4.02 pts | 25 | 58% of 12 | -2.05% |
| 14 | XRP | RSI buy the dip | $995.64 | $-4.36 (-0.44%) | -4.86 pts | 25 | 58% of 12 | -1.79% |
| 15 | ETH | Moving average 9/21 (fast) | $994.98 | $-5.02 (-0.50%) | -4.26 pts | 44 | 36% of 22 | -3.08% |
| 16 | XRP | Breakout | $991.90 | $-8.10 (-0.81%) | -5.23 pts | 16 | 25% of 8 | -4.27% |
| 17 | BTC | Moving average 9/21 (fast) | $981.63 | $-18.37 (-1.84%) | -7.71 pts | 52 | 23% of 26 | -5.86% |
| 18 | SOL | Moving average 9/21 (fast) | $979.81 | $-20.19 (-2.02%) | -6.86 pts | 48 | 29% of 24 | -3.39% |
| 19 | ETH | Breakout | $972.50 | $-27.50 (-2.75%) | -6.51 pts | 20 | 30% of 10 | -4.01% |
| 20 | XRP | Moving average 9/21 (fast) | $966.41 | $-33.59 (-3.36%) | -7.78 pts | 50 | 20% of 25 | -5.45% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
