# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $45,087.44 | Moving average 50/200 (slow) | $26.02 (+2.60%) | +2.32% | 2026-12-06 11:28 |
| ETH | $1,408.96 | RSI buy the dip | $10.20 (+1.02%) | +1.07% | 2026-12-06 11:28 |
| SOL | $60.25 | RSI buy the dip | $18.20 (+1.82%) | +2.21% | 2026-12-06 11:28 |
| XRP | $0.7491 | Moving average 50/200 (slow) | $-0.19 (-0.02%) | +0.79% | 2026-12-06 11:28 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,026.02 | $26.02 (+2.60%) | +0.28 pts | 1 | - | -0.90% |
| 2 | BTC | Buy and hold (benchmark) | $1,023.18 | $23.18 (+2.32%) | - | 1 | - | -1.47% |
| 3 | SOL | Buy and hold (benchmark) | $1,022.07 | $22.07 (+2.21%) | - | 1 | - | -1.29% |
| 4 | SOL | RSI buy the dip | $1,018.20 | $18.20 (+1.82%) | -0.39 pts | 13 | 100% of 6 | -0.54% |
| 5 | SOL | Moving average 50/200 (slow) | $1,017.23 | $17.23 (+1.72%) | -0.48 pts | 1 | - | -1.29% |
| 6 | SOL | Breakout | $1,015.55 | $15.55 (+1.55%) | -0.65 pts | 3 | 0% of 1 | -1.32% |
| 7 | BTC | Breakout | $1,012.03 | $12.03 (+1.20%) | -1.11 pts | 5 | 0% of 2 | -1.23% |
| 8 | ETH | Buy and hold (benchmark) | $1,010.71 | $10.71 (+1.07%) | - | 1 | - | -1.37% |
| 9 | ETH | RSI buy the dip | $1,010.20 | $10.20 (+1.02%) | -0.05 pts | 9 | 75% of 4 | -0.65% |
| 10 | ETH | Moving average 50/200 (slow) | $1,009.00 | $9.00 (+0.90%) | -0.17 pts | 1 | - | -1.37% |
| 11 | XRP | Buy and hold (benchmark) | $1,007.88 | $7.88 (+0.79%) | - | 1 | - | -1.43% |
| 12 | BTC | RSI buy the dip | $1,002.93 | $2.93 (+0.29%) | -2.02 pts | 9 | 75% of 4 | -1.17% |
| 13 | BTC | Moving average 9/21 (fast) | $1,001.68 | $1.68 (+0.17%) | -2.15 pts | 14 | 29% of 7 | -1.92% |
| 14 | XRP | Moving average 50/200 (slow) | $999.81 | $-0.19 (-0.02%) | -0.81 pts | 3 | 0% of 1 | -1.44% |
| 15 | XRP | RSI buy the dip | $998.67 | $-1.33 (-0.13%) | -0.92 pts | 7 | 67% of 3 | -0.94% |
| 16 | XRP | Breakout | $989.73 | $-10.27 (-1.03%) | -1.82 pts | 6 | 0% of 3 | -1.25% |
| 17 | SOL | Moving average 9/21 (fast) | $986.87 | $-13.13 (-1.31%) | -3.52 pts | 16 | 38% of 8 | -1.97% |
| 18 | ETH | Breakout | $986.43 | $-13.57 (-1.36%) | -2.43 pts | 8 | 25% of 4 | -1.64% |
| 19 | XRP | Moving average 9/21 (fast) | $979.37 | $-20.63 (-2.06%) | -2.85 pts | 18 | 11% of 9 | -2.14% |
| 20 | ETH | Moving average 9/21 (fast) | $975.09 | $-24.91 (-2.49%) | -3.56 pts | 20 | 20% of 10 | -2.93% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
