# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $45,159.04 | Moving average 50/200 (slow) | $27.65 (+2.77%) | +2.48% | 2026-12-06 12:14 |
| ETH | $1,407.16 | RSI buy the dip | $12.29 (+1.23%) | +0.94% | 2026-12-06 12:14 |
| SOL | $60.25 | RSI buy the dip | $18.53 (+1.85%) | +2.21% | 2026-12-06 12:14 |
| XRP | $0.7520 | RSI buy the dip | $4.48 (+0.45%) | +1.18% | 2026-12-06 12:14 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,027.65 | $27.65 (+2.77%) | +0.29 pts | 1 | - | -1.17% |
| 2 | BTC | Buy and hold (benchmark) | $1,024.80 | $24.80 (+2.48%) | - | 1 | - | -1.47% |
| 3 | SOL | Buy and hold (benchmark) | $1,022.07 | $22.07 (+2.21%) | - | 1 | - | -1.29% |
| 4 | SOL | RSI buy the dip | $1,018.53 | $18.53 (+1.85%) | -0.35 pts | 14 | 100% of 7 | -0.54% |
| 5 | SOL | Moving average 50/200 (slow) | $1,017.23 | $17.23 (+1.72%) | -0.48 pts | 1 | - | -1.29% |
| 6 | ETH | RSI buy the dip | $1,012.29 | $12.29 (+1.23%) | +0.29 pts | 11 | 60% of 5 | -0.65% |
| 7 | XRP | Buy and hold (benchmark) | $1,011.78 | $11.78 (+1.18%) | - | 1 | - | -1.43% |
| 8 | ETH | Buy and hold (benchmark) | $1,009.42 | $9.42 (+0.94%) | - | 1 | - | -1.37% |
| 9 | BTC | Breakout | $1,008.46 | $8.46 (+0.85%) | -1.63 pts | 6 | 33% of 3 | -1.23% |
| 10 | BTC | RSI buy the dip | $1,007.94 | $7.94 (+0.79%) | -1.69 pts | 11 | 80% of 5 | -1.17% |
| 11 | SOL | Breakout | $1,007.30 | $7.30 (+0.73%) | -1.48 pts | 5 | 50% of 2 | -1.32% |
| 12 | ETH | Moving average 50/200 (slow) | $1,006.71 | $6.71 (+0.67%) | -0.27 pts | 2 | 100% of 1 | -1.37% |
| 13 | XRP | RSI buy the dip | $1,004.48 | $4.48 (+0.45%) | -0.73 pts | 10 | 80% of 5 | -0.94% |
| 14 | XRP | Moving average 50/200 (slow) | $1,003.68 | $3.68 (+0.37%) | -0.81 pts | 3 | 0% of 1 | -1.44% |
| 15 | BTC | Moving average 9/21 (fast) | $992.96 | $-7.04 (-0.70%) | -3.18 pts | 19 | 22% of 9 | -1.92% |
| 16 | XRP | Breakout | $988.08 | $-11.92 (-1.19%) | -2.37 pts | 7 | 0% of 3 | -1.43% |
| 17 | ETH | Breakout | $986.43 | $-13.57 (-1.36%) | -2.30 pts | 8 | 25% of 4 | -1.64% |
| 18 | SOL | Moving average 9/21 (fast) | $978.20 | $-21.80 (-2.18%) | -4.39 pts | 21 | 30% of 10 | -2.45% |
| 19 | XRP | Moving average 9/21 (fast) | $972.92 | $-27.08 (-2.71%) | -3.89 pts | 21 | 10% of 10 | -2.81% |
| 20 | ETH | Moving average 9/21 (fast) | $969.89 | $-30.11 (-3.01%) | -3.95 pts | 23 | 18% of 11 | -3.05% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
