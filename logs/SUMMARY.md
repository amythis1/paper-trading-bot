# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,040.28 | Moving average 50/200 (slow) | $47.70 (+4.77%) | +4.48% | 2026-12-06 14:00 |
| ETH | $1,418.19 | Moving average 50/200 (slow) | $8.62 (+0.86%) | +1.73% | 2026-12-06 14:00 |
| SOL | $60.76 | Moving average 50/200 (slow) | $25.84 (+2.58%) | +3.07% | 2026-12-06 14:00 |
| XRP | $0.7695 | Moving average 50/200 (slow) | $27.03 (+2.70%) | +3.53% | 2026-12-06 14:00 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,047.70 | $47.70 (+4.77%) | +0.29 pts | 1 | - | -3.15% |
| 2 | BTC | Buy and hold (benchmark) | $1,044.80 | $44.80 (+4.48%) | - | 1 | - | -3.15% |
| 3 | XRP | Buy and hold (benchmark) | $1,035.33 | $35.33 (+3.53%) | - | 1 | - | -2.41% |
| 4 | SOL | Buy and hold (benchmark) | $1,030.72 | $30.72 (+3.07%) | - | 1 | - | -2.93% |
| 5 | BTC | Breakout | $1,027.12 | $27.12 (+2.71%) | -1.77 pts | 8 | 50% of 4 | -2.25% |
| 6 | XRP | Moving average 50/200 (slow) | $1,027.03 | $27.03 (+2.70%) | -0.83 pts | 3 | 0% of 1 | -2.41% |
| 7 | SOL | Moving average 50/200 (slow) | $1,025.84 | $25.84 (+2.58%) | -0.49 pts | 1 | - | -2.93% |
| 8 | SOL | Breakout | $1,022.33 | $22.33 (+2.23%) | -0.84 pts | 6 | 67% of 3 | -1.56% |
| 9 | ETH | Buy and hold (benchmark) | $1,017.34 | $17.34 (+1.73%) | - | 1 | - | -2.87% |
| 10 | BTC | Moving average 9/21 (fast) | $1,013.83 | $13.83 (+1.38%) | -3.10 pts | 25 | 25% of 12 | -2.45% |
| 11 | XRP | Breakout | $1,010.19 | $10.19 (+1.02%) | -2.51 pts | 8 | 25% of 4 | -1.85% |
| 12 | SOL | RSI buy the dip | $1,010.19 | $10.19 (+1.02%) | -2.05 pts | 16 | 88% of 8 | -1.67% |
| 13 | ETH | Moving average 50/200 (slow) | $1,008.62 | $8.62 (+0.86%) | -0.87 pts | 3 | 100% of 1 | -2.87% |
| 14 | BTC | RSI buy the dip | $1,003.67 | $3.67 (+0.37%) | -4.11 pts | 15 | 71% of 7 | -1.17% |
| 15 | ETH | RSI buy the dip | $997.97 | $-2.03 (-0.20%) | -1.94 pts | 13 | 67% of 6 | -2.03% |
| 16 | ETH | Breakout | $994.72 | $-5.28 (-0.53%) | -2.26 pts | 10 | 40% of 5 | -1.92% |
| 17 | XRP | RSI buy the dip | $994.47 | $-5.53 (-0.55%) | -4.09 pts | 12 | 67% of 6 | -1.79% |
| 18 | ETH | Moving average 9/21 (fast) | $991.11 | $-8.89 (-0.89%) | -2.62 pts | 25 | 25% of 12 | -3.08% |
| 19 | SOL | Moving average 9/21 (fast) | $989.68 | $-10.32 (-1.03%) | -4.10 pts | 25 | 33% of 12 | -2.48% |
| 20 | XRP | Moving average 9/21 (fast) | $989.24 | $-10.76 (-1.08%) | -4.61 pts | 25 | 17% of 12 | -2.81% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
