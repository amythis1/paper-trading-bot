# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,021.47 | Moving average 50/200 (slow) | $47.28 (+4.73%) | +4.44% | 2026-12-06 14:15 |
| ETH | $1,425.24 | Moving average 50/200 (slow) | $13.64 (+1.36%) | +2.24% | 2026-12-06 14:15 |
| SOL | $60.88 | Moving average 50/200 (slow) | $27.87 (+2.79%) | +3.28% | 2026-12-06 14:15 |
| XRP | $0.7711 | Moving average 50/200 (slow) | $29.17 (+2.92%) | +3.75% | 2026-12-06 14:15 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,047.28 | $47.28 (+4.73%) | +0.29 pts | 1 | - | -3.15% |
| 2 | BTC | Buy and hold (benchmark) | $1,044.37 | $44.37 (+4.44%) | - | 1 | - | -3.15% |
| 3 | XRP | Buy and hold (benchmark) | $1,037.48 | $37.48 (+3.75%) | - | 1 | - | -2.41% |
| 4 | SOL | Buy and hold (benchmark) | $1,032.76 | $32.76 (+3.28%) | - | 1 | - | -2.93% |
| 5 | XRP | Moving average 50/200 (slow) | $1,029.17 | $29.17 (+2.92%) | -0.83 pts | 3 | 0% of 1 | -2.41% |
| 6 | SOL | Moving average 50/200 (slow) | $1,027.87 | $27.87 (+2.79%) | -0.49 pts | 1 | - | -2.93% |
| 7 | BTC | Breakout | $1,027.12 | $27.12 (+2.71%) | -1.72 pts | 8 | 50% of 4 | -2.25% |
| 8 | ETH | Buy and hold (benchmark) | $1,022.39 | $22.39 (+2.24%) | - | 1 | - | -2.87% |
| 9 | SOL | Breakout | $1,022.33 | $22.33 (+2.23%) | -1.04 pts | 6 | 67% of 3 | -1.56% |
| 10 | ETH | Moving average 50/200 (slow) | $1,013.64 | $13.64 (+1.36%) | -0.88 pts | 3 | 100% of 1 | -2.87% |
| 11 | XRP | Breakout | $1,010.19 | $10.19 (+1.02%) | -2.73 pts | 8 | 25% of 4 | -1.85% |
| 12 | SOL | RSI buy the dip | $1,010.19 | $10.19 (+1.02%) | -2.26 pts | 16 | 88% of 8 | -1.67% |
| 13 | BTC | Moving average 9/21 (fast) | $1,010.06 | $10.06 (+1.01%) | -3.43 pts | 27 | 23% of 13 | -2.84% |
| 14 | BTC | RSI buy the dip | $1,003.26 | $3.26 (+0.33%) | -4.11 pts | 15 | 71% of 7 | -1.17% |
| 15 | ETH | RSI buy the dip | $998.43 | $-1.57 (-0.16%) | -2.40 pts | 14 | 57% of 7 | -2.03% |
| 16 | ETH | Moving average 9/21 (fast) | $996.04 | $-3.96 (-0.40%) | -2.64 pts | 25 | 25% of 12 | -3.08% |
| 17 | ETH | Breakout | $994.72 | $-5.28 (-0.53%) | -2.77 pts | 10 | 40% of 5 | -1.92% |
| 18 | XRP | RSI buy the dip | $994.47 | $-5.53 (-0.55%) | -4.30 pts | 12 | 67% of 6 | -1.79% |
| 19 | SOL | Moving average 9/21 (fast) | $991.64 | $-8.36 (-0.84%) | -4.11 pts | 25 | 33% of 12 | -2.48% |
| 20 | XRP | Moving average 9/21 (fast) | $984.70 | $-15.30 (-1.53%) | -5.28 pts | 27 | 15% of 13 | -2.81% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
