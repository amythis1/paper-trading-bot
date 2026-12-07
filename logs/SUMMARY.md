# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $47,155.59 | Moving average 50/200 (slow) | $23.01 (+2.30%) | +7.01% | 2026-12-07 03:05 |
| ETH | $1,470.50 | Moving average 50/200 (slow) | $26.68 (+2.67%) | +5.49% | 2026-12-07 03:05 |
| SOL | $61.99 | Moving average 50/200 (slow) | $26.49 (+2.65%) | +5.16% | 2026-12-07 03:05 |
| XRP | $0.7808 | Moving average 50/200 (slow) | $12.18 (+1.22%) | +5.05% | 2026-12-07 03:05 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,070.11 | $70.11 (+7.01%) | - | 1 | - | -3.46% |
| 2 | ETH | Buy and hold (benchmark) | $1,054.86 | $54.86 (+5.49%) | - | 1 | - | -3.18% |
| 3 | SOL | Buy and hold (benchmark) | $1,051.59 | $51.59 (+5.16%) | - | 1 | - | -4.04% |
| 4 | XRP | Buy and hold (benchmark) | $1,050.53 | $50.53 (+5.05%) | - | 1 | - | -2.90% |
| 5 | ETH | Moving average 50/200 (slow) | $1,026.68 | $26.68 (+2.67%) | -2.82 pts | 9 | 75% of 4 | -2.87% |
| 6 | SOL | Moving average 50/200 (slow) | $1,026.49 | $26.49 (+2.65%) | -2.51 pts | 9 | 50% of 4 | -3.80% |
| 7 | SOL | Breakout | $1,024.94 | $24.94 (+2.49%) | -2.66 pts | 17 | 50% of 8 | -2.51% |
| 8 | BTC | Moving average 50/200 (slow) | $1,023.01 | $23.01 (+2.30%) | -4.71 pts | 9 | 25% of 4 | -5.81% |
| 9 | BTC | Breakout | $1,013.85 | $13.85 (+1.38%) | -5.63 pts | 19 | 33% of 9 | -5.31% |
| 10 | XRP | Moving average 50/200 (slow) | $1,012.18 | $12.18 (+1.22%) | -3.83 pts | 9 | 25% of 4 | -4.35% |
| 11 | SOL | RSI buy the dip | $1,000.37 | $0.37 (+0.04%) | -5.12 pts | 34 | 65% of 17 | -3.03% |
| 12 | ETH | RSI buy the dip | $998.64 | $-1.36 (-0.14%) | -5.62 pts | 32 | 56% of 16 | -2.96% |
| 13 | BTC | RSI buy the dip | $991.44 | $-8.56 (-0.86%) | -7.87 pts | 32 | 56% of 16 | -3.12% |
| 14 | XRP | Breakout | $990.08 | $-9.92 (-0.99%) | -6.05 pts | 21 | 30% of 10 | -4.27% |
| 15 | XRP | RSI buy the dip | $988.78 | $-11.22 (-1.12%) | -6.18 pts | 32 | 56% of 16 | -2.99% |
| 16 | ETH | Breakout | $976.13 | $-23.87 (-2.39%) | -7.87 pts | 25 | 25% of 12 | -5.27% |
| 17 | ETH | Moving average 9/21 (fast) | $970.77 | $-29.23 (-2.92%) | -8.41 pts | 69 | 26% of 34 | -6.32% |
| 18 | BTC | Moving average 9/21 (fast) | $970.09 | $-29.91 (-2.99%) | -10.00 pts | 75 | 22% of 37 | -8.11% |
| 19 | SOL | Moving average 9/21 (fast) | $950.91 | $-49.09 (-4.91%) | -10.07 pts | 69 | 24% of 34 | -7.72% |
| 20 | XRP | Moving average 9/21 (fast) | $944.76 | $-55.24 (-5.52%) | -10.58 pts | 71 | 17% of 35 | -7.54% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
