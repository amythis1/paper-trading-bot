# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $43,900.01 | RSI buy the dip | $-0.98 (-0.10%) | -0.38% | 2026-12-06 08:12 |
| ETH | $1,397.88 | RSI buy the dip | $4.01 (+0.40%) | +0.28% | 2026-12-06 08:12 |
| SOL | $59.11 | RSI buy the dip | $3.34 (+0.33%) | +0.27% | 2026-12-06 08:12 |
| XRP | $0.7473 | Moving average 50/200 (slow) | $5.19 (+0.52%) | +0.55% | 2026-12-06 08:12 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | XRP | Buy and hold (benchmark) | $1,005.46 | $5.46 (+0.55%) | - | 1 | - | -0.73% |
| 2 | XRP | Moving average 50/200 (slow) | $1,005.19 | $5.19 (+0.52%) | -0.03 pts | 1 | - | -0.43% |
| 3 | XRP | RSI buy the dip | $1,004.11 | $4.11 (+0.41%) | -0.14 pts | 4 | 100% of 2 | -0.32% |
| 4 | ETH | RSI buy the dip | $1,004.01 | $4.01 (+0.40%) | +0.12 pts | 2 | 100% of 1 | -0.65% |
| 5 | SOL | RSI buy the dip | $1,003.34 | $3.34 (+0.33%) | +0.06 pts | 4 | 100% of 2 | -0.54% |
| 6 | ETH | Buy and hold (benchmark) | $1,002.77 | $2.77 (+0.28%) | - | 1 | - | -0.81% |
| 7 | SOL | Buy and hold (benchmark) | $1,002.73 | $2.73 (+0.27%) | - | 1 | - | -1.03% |
| 8 | SOL | Breakout | $1,002.56 | $2.56 (+0.26%) | -0.02 pts | 1 | - | -0.76% |
| 9 | ETH | Moving average 50/200 (slow) | $1,001.07 | $1.07 (+0.11%) | -0.17 pts | 1 | - | -0.81% |
| 10 | BTC | RSI buy the dip | $999.02 | $-0.98 (-0.10%) | +0.28 pts | 4 | 50% of 2 | -1.17% |
| 11 | BTC | Moving average 50/200 (slow) | $999.00 | $-1.00 (-0.10%) | +0.28 pts | 1 | - | -0.10% |
| 12 | SOL | Moving average 50/200 (slow) | $997.99 | $-2.01 (-0.20%) | -0.47 pts | 1 | - | -0.76% |
| 13 | BTC | Buy and hold (benchmark) | $996.23 | $-3.77 (-0.38%) | - | 1 | - | -1.47% |
| 14 | ETH | Breakout | $994.77 | $-5.23 (-0.52%) | -0.80 pts | 3 | 0% of 1 | -0.88% |
| 15 | XRP | Breakout | $994.30 | $-5.70 (-0.57%) | -1.12 pts | 3 | 0% of 1 | -0.84% |
| 16 | SOL | Moving average 9/21 (fast) | $993.98 | $-6.02 (-0.60%) | -0.88 pts | 6 | 33% of 3 | -1.31% |
| 17 | XRP | Moving average 9/21 (fast) | $993.75 | $-6.25 (-0.63%) | -1.17 pts | 8 | 25% of 4 | -1.15% |
| 18 | BTC | Breakout | $991.99 | $-8.01 (-0.80%) | -0.42 pts | 3 | 0% of 1 | -0.98% |
| 19 | BTC | Moving average 9/21 (fast) | $989.21 | $-10.79 (-1.08%) | -0.70 pts | 6 | 0% of 3 | -1.17% |
| 20 | ETH | Moving average 9/21 (fast) | $984.31 | $-15.69 (-1.57%) | -1.85 pts | 8 | 25% of 4 | -1.78% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
