# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,024.09 | Moving average 50/200 (slow) | $47.34 (+4.73%) | +4.44% | 2026-12-06 15:00 |
| ETH | $1,425.85 | Moving average 50/200 (slow) | $8.64 (+0.86%) | +2.28% | 2026-12-06 15:00 |
| SOL | $61.13 | Moving average 50/200 (slow) | $26.65 (+2.66%) | +3.70% | 2026-12-06 15:00 |
| XRP | $0.7712 | Moving average 50/200 (slow) | $29.30 (+2.93%) | +3.76% | 2026-12-06 15:00 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,047.34 | $47.34 (+4.73%) | +0.29 pts | 1 | - | -3.15% |
| 2 | BTC | Buy and hold (benchmark) | $1,044.43 | $44.43 (+4.44%) | - | 1 | - | -3.15% |
| 3 | XRP | Buy and hold (benchmark) | $1,037.61 | $37.61 (+3.76%) | - | 1 | - | -2.41% |
| 4 | SOL | Buy and hold (benchmark) | $1,037.00 | $37.00 (+3.70%) | - | 1 | - | -2.93% |
| 5 | XRP | Moving average 50/200 (slow) | $1,029.30 | $29.30 (+2.93%) | -0.83 pts | 3 | 0% of 1 | -2.41% |
| 6 | SOL | Moving average 50/200 (slow) | $1,026.65 | $26.65 (+2.66%) | -1.04 pts | 3 | 100% of 1 | -2.93% |
| 7 | ETH | Buy and hold (benchmark) | $1,022.83 | $22.83 (+2.28%) | - | 1 | - | -2.87% |
| 8 | SOL | Breakout | $1,018.48 | $18.48 (+1.85%) | -1.85 pts | 7 | 67% of 3 | -2.26% |
| 9 | BTC | Breakout | $1,018.00 | $18.00 (+1.80%) | -2.64 pts | 9 | 50% of 4 | -3.32% |
| 10 | SOL | RSI buy the dip | $1,011.83 | $11.83 (+1.18%) | -2.52 pts | 17 | 88% of 8 | -1.67% |
| 11 | ETH | Moving average 50/200 (slow) | $1,008.64 | $8.64 (+0.86%) | -1.42 pts | 5 | 100% of 2 | -2.87% |
| 12 | BTC | RSI buy the dip | $1,008.39 | $8.39 (+0.84%) | -3.60 pts | 17 | 75% of 8 | -1.17% |
| 13 | XRP | Breakout | $1,002.17 | $2.17 (+0.22%) | -3.54 pts | 9 | 25% of 4 | -2.79% |
| 14 | BTC | Moving average 9/21 (fast) | $1,000.22 | $0.22 (+0.02%) | -4.42 pts | 30 | 20% of 15 | -3.76% |
| 15 | XRP | RSI buy the dip | $999.36 | $-0.64 (-0.06%) | -3.83 pts | 15 | 71% of 7 | -1.79% |
| 16 | ETH | Moving average 9/21 (fast) | $997.50 | $-2.50 (-0.25%) | -2.53 pts | 26 | 31% of 13 | -3.08% |
| 17 | ETH | RSI buy the dip | $995.39 | $-4.61 (-0.46%) | -2.74 pts | 15 | 57% of 7 | -2.03% |
| 18 | ETH | Breakout | $987.17 | $-12.83 (-1.28%) | -3.57 pts | 12 | 33% of 6 | -2.44% |
| 19 | SOL | Moving average 9/21 (fast) | $986.21 | $-13.79 (-1.38%) | -5.08 pts | 29 | 29% of 14 | -2.48% |
| 20 | XRP | Moving average 9/21 (fast) | $974.40 | $-25.60 (-2.56%) | -6.32 pts | 30 | 13% of 15 | -3.73% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
