# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $45,903.56 | Moving average 50/200 (slow) | $44.59 (+4.46%) | +4.17% | 2026-12-06 13:45 |
| ETH | $1,414.39 | Moving average 50/200 (slow) | $5.92 (+0.59%) | +1.46% | 2026-12-06 13:45 |
| SOL | $60.30 | Breakout | $22.33 (+2.23%) | +2.29% | 2026-12-06 13:45 |
| XRP | $0.7672 | Moving average 50/200 (slow) | $23.96 (+2.40%) | +3.22% | 2026-12-06 13:45 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,044.59 | $44.59 (+4.46%) | +0.29 pts | 1 | - | -3.07% |
| 2 | BTC | Buy and hold (benchmark) | $1,041.70 | $41.70 (+4.17%) | - | 1 | - | -3.07% |
| 3 | XRP | Buy and hold (benchmark) | $1,032.23 | $32.23 (+3.22%) | - | 1 | - | -2.41% |
| 4 | BTC | Breakout | $1,027.12 | $27.12 (+2.71%) | -1.46 pts | 8 | 50% of 4 | -2.25% |
| 5 | XRP | Moving average 50/200 (slow) | $1,023.96 | $23.96 (+2.40%) | -0.83 pts | 3 | 0% of 1 | -2.41% |
| 6 | SOL | Buy and hold (benchmark) | $1,022.92 | $22.92 (+2.29%) | - | 1 | - | -2.93% |
| 7 | SOL | Breakout | $1,022.33 | $22.33 (+2.23%) | -0.06 pts | 6 | 67% of 3 | -1.56% |
| 8 | SOL | Moving average 50/200 (slow) | $1,018.08 | $18.08 (+1.81%) | -0.48 pts | 1 | - | -2.93% |
| 9 | BTC | Moving average 9/21 (fast) | $1,017.13 | $17.13 (+1.71%) | -2.46 pts | 24 | 25% of 12 | -2.13% |
| 10 | ETH | Buy and hold (benchmark) | $1,014.61 | $14.61 (+1.46%) | - | 1 | - | -2.81% |
| 11 | XRP | Breakout | $1,010.19 | $10.19 (+1.02%) | -2.20 pts | 8 | 25% of 4 | -1.85% |
| 12 | ETH | Moving average 50/200 (slow) | $1,005.92 | $5.92 (+0.59%) | -0.87 pts | 3 | 100% of 1 | -2.81% |
| 13 | SOL | RSI buy the dip | $1,001.73 | $1.73 (+0.17%) | -2.12 pts | 15 | 100% of 7 | -1.67% |
| 14 | BTC | RSI buy the dip | $1,000.69 | $0.69 (+0.07%) | -4.10 pts | 15 | 71% of 7 | -1.17% |
| 15 | ETH | RSI buy the dip | $995.30 | $-4.70 (-0.47%) | -1.93 pts | 13 | 67% of 6 | -1.97% |
| 16 | ETH | Breakout | $994.72 | $-5.28 (-0.53%) | -1.99 pts | 10 | 40% of 5 | -1.92% |
| 17 | ETH | Moving average 9/21 (fast) | $993.30 | $-6.70 (-0.67%) | -2.13 pts | 24 | 25% of 12 | -3.08% |
| 18 | SOL | Moving average 9/21 (fast) | $991.16 | $-8.84 (-0.88%) | -3.18 pts | 24 | 33% of 12 | -2.48% |
| 19 | XRP | Moving average 9/21 (fast) | $990.35 | $-9.65 (-0.96%) | -4.19 pts | 24 | 17% of 12 | -2.81% |
| 20 | XRP | RSI buy the dip | $990.31 | $-9.69 (-0.97%) | -4.19 pts | 11 | 80% of 5 | -1.79% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
