# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,523.79 | Moving average 50/200 (slow) | $28.62 (+2.86%) | +5.58% | 2026-12-07 00:33 |
| ETH | $1,432.78 | Moving average 50/200 (slow) | $10.89 (+1.09%) | +2.78% | 2026-12-07 00:33 |
| SOL | $61.08 | Moving average 50/200 (slow) | $34.29 (+3.43%) | +3.62% | 2026-12-07 00:33 |
| XRP | $0.7729 | Moving average 50/200 (slow) | $15.19 (+1.52%) | +3.99% | 2026-12-07 00:33 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,055.77 | $55.77 (+5.58%) | - | 1 | - | -3.46% |
| 2 | XRP | Buy and hold (benchmark) | $1,039.90 | $39.90 (+3.99%) | - | 1 | - | -2.90% |
| 3 | SOL | Buy and hold (benchmark) | $1,036.15 | $36.15 (+3.62%) | - | 1 | - | -3.93% |
| 4 | SOL | Moving average 50/200 (slow) | $1,034.29 | $34.29 (+3.43%) | -0.19 pts | 6 | 67% of 3 | -2.93% |
| 5 | BTC | Moving average 50/200 (slow) | $1,028.62 | $28.62 (+2.86%) | -2.72 pts | 7 | 33% of 3 | -4.50% |
| 6 | ETH | Buy and hold (benchmark) | $1,027.80 | $27.80 (+2.78%) | - | 1 | - | -2.87% |
| 7 | SOL | Breakout | $1,021.31 | $21.31 (+2.13%) | -1.48 pts | 14 | 43% of 7 | -2.51% |
| 8 | XRP | Moving average 50/200 (slow) | $1,015.19 | $15.19 (+1.52%) | -2.47 pts | 7 | 33% of 3 | -3.32% |
| 9 | ETH | Moving average 50/200 (slow) | $1,010.89 | $10.89 (+1.09%) | -1.69 pts | 8 | 75% of 4 | -2.87% |
| 10 | BTC | Breakout | $1,005.28 | $5.28 (+0.53%) | -5.05 pts | 17 | 38% of 8 | -5.31% |
| 11 | SOL | RSI buy the dip | $997.30 | $-2.70 (-0.27%) | -3.89 pts | 30 | 67% of 15 | -3.03% |
| 12 | XRP | Breakout | $993.87 | $-6.13 (-0.61%) | -4.60 pts | 17 | 25% of 8 | -4.27% |
| 13 | BTC | RSI buy the dip | $991.03 | $-8.97 (-0.90%) | -6.47 pts | 30 | 53% of 15 | -2.80% |
| 14 | ETH | RSI buy the dip | $988.90 | $-11.10 (-1.11%) | -3.89 pts | 29 | 50% of 14 | -2.96% |
| 15 | XRP | RSI buy the dip | $986.70 | $-13.30 (-1.33%) | -5.32 pts | 26 | 54% of 13 | -2.63% |
| 16 | BTC | Moving average 9/21 (fast) | $969.94 | $-30.06 (-3.01%) | -8.58 pts | 64 | 22% of 32 | -6.67% |
| 17 | ETH | Breakout | $966.17 | $-33.83 (-3.38%) | -6.16 pts | 22 | 27% of 11 | -4.51% |
| 18 | ETH | Moving average 9/21 (fast) | $964.12 | $-35.88 (-3.59%) | -6.37 pts | 60 | 27% of 30 | -5.19% |
| 19 | SOL | Moving average 9/21 (fast) | $959.82 | $-40.18 (-4.02%) | -7.63 pts | 60 | 23% of 30 | -5.36% |
| 20 | XRP | Moving average 9/21 (fast) | $953.02 | $-46.98 (-4.70%) | -8.69 pts | 62 | 16% of 31 | -5.84% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
