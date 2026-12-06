# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $45,993.55 | Moving average 50/200 (slow) | $46.64 (+4.66%) | +4.37% | 2026-12-06 14:30 |
| ETH | $1,429.00 | Moving average 50/200 (slow) | $10.87 (+1.09%) | +2.51% | 2026-12-06 14:30 |
| SOL | $60.67 | Moving average 50/200 (slow) | $23.64 (+2.36%) | +2.92% | 2026-12-06 14:30 |
| XRP | $0.7701 | Moving average 50/200 (slow) | $27.83 (+2.78%) | +3.61% | 2026-12-06 14:30 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,046.64 | $46.64 (+4.66%) | +0.29 pts | 1 | - | -3.15% |
| 2 | BTC | Buy and hold (benchmark) | $1,043.74 | $43.74 (+4.37%) | - | 1 | - | -3.15% |
| 3 | XRP | Buy and hold (benchmark) | $1,036.13 | $36.13 (+3.61%) | - | 1 | - | -2.41% |
| 4 | SOL | Buy and hold (benchmark) | $1,029.20 | $29.20 (+2.92%) | - | 1 | - | -2.93% |
| 5 | XRP | Moving average 50/200 (slow) | $1,027.83 | $27.83 (+2.78%) | -0.83 pts | 3 | 0% of 1 | -2.41% |
| 6 | BTC | Breakout | $1,027.12 | $27.12 (+2.71%) | -1.66 pts | 8 | 50% of 4 | -2.25% |
| 7 | ETH | Buy and hold (benchmark) | $1,025.09 | $25.09 (+2.51%) | - | 1 | - | -2.87% |
| 8 | SOL | Moving average 50/200 (slow) | $1,023.64 | $23.64 (+2.36%) | -0.56 pts | 2 | 100% of 1 | -2.93% |
| 9 | SOL | Breakout | $1,022.33 | $22.33 (+2.23%) | -0.69 pts | 6 | 67% of 3 | -1.56% |
| 10 | ETH | Moving average 50/200 (slow) | $1,010.87 | $10.87 (+1.09%) | -1.42 pts | 5 | 100% of 2 | -2.87% |
| 11 | XRP | Breakout | $1,010.19 | $10.19 (+1.02%) | -2.59 pts | 8 | 25% of 4 | -1.85% |
| 12 | SOL | RSI buy the dip | $1,010.19 | $10.19 (+1.02%) | -1.90 pts | 16 | 88% of 8 | -1.67% |
| 13 | BTC | Moving average 9/21 (fast) | $1,008.78 | $8.78 (+0.88%) | -3.50 pts | 28 | 21% of 14 | -2.94% |
| 14 | BTC | RSI buy the dip | $1,002.65 | $2.65 (+0.26%) | -4.11 pts | 15 | 71% of 7 | -1.17% |
| 15 | ETH | Moving average 9/21 (fast) | $998.66 | $-1.34 (-0.13%) | -2.64 pts | 25 | 25% of 12 | -3.08% |
| 16 | ETH | RSI buy the dip | $998.43 | $-1.57 (-0.16%) | -2.67 pts | 14 | 57% of 7 | -2.03% |
| 17 | XRP | RSI buy the dip | $995.55 | $-4.45 (-0.45%) | -4.06 pts | 13 | 67% of 6 | -1.79% |
| 18 | ETH | Breakout | $994.72 | $-5.28 (-0.53%) | -3.04 pts | 10 | 40% of 5 | -1.92% |
| 19 | SOL | Moving average 9/21 (fast) | $989.34 | $-10.66 (-1.07%) | -3.99 pts | 26 | 31% of 13 | -2.48% |
| 20 | XRP | Moving average 9/21 (fast) | $980.65 | $-19.35 (-1.93%) | -5.55 pts | 28 | 14% of 14 | -3.11% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
