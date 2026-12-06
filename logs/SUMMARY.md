# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $44,018.75 | Moving average 50/200 (slow) | $0.00 (+0.00%) | -0.11% | 2026-12-06 07:57 |
| ETH | $1,399.66 | RSI buy the dip | $4.01 (+0.40%) | +0.40% | 2026-12-06 07:57 |
| SOL | $59.27 | Breakout | $5.28 (+0.53%) | +0.54% | 2026-12-06 07:57 |
| XRP | $0.7484 | Moving average 50/200 (slow) | $6.67 (+0.67%) | +0.69% | 2026-12-06 07:57 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | XRP | Buy and hold (benchmark) | $1,006.94 | $6.94 (+0.69%) | - | 1 | - | -0.73% |
| 2 | XRP | Moving average 50/200 (slow) | $1,006.67 | $6.67 (+0.67%) | -0.03 pts | 1 | - | -0.37% |
| 3 | SOL | Buy and hold (benchmark) | $1,005.45 | $5.45 (+0.54%) | - | 1 | - | -1.03% |
| 4 | SOL | Breakout | $1,005.28 | $5.28 (+0.53%) | -0.02 pts | 1 | - | -0.22% |
| 5 | XRP | RSI buy the dip | $1,004.11 | $4.11 (+0.41%) | -0.28 pts | 4 | 100% of 2 | -0.32% |
| 6 | ETH | Buy and hold (benchmark) | $1,004.04 | $4.04 (+0.40%) | - | 1 | - | -0.72% |
| 7 | ETH | RSI buy the dip | $1,004.01 | $4.01 (+0.40%) | -0.00 pts | 2 | 100% of 1 | -0.65% |
| 8 | SOL | RSI buy the dip | $1,003.34 | $3.34 (+0.33%) | -0.21 pts | 4 | 100% of 2 | -0.54% |
| 9 | ETH | Moving average 50/200 (slow) | $1,002.34 | $2.34 (+0.23%) | -0.17 pts | 1 | - | -0.35% |
| 10 | SOL | Moving average 50/200 (slow) | $1,000.69 | $0.69 (+0.07%) | -0.48 pts | 1 | - | -0.22% |
| 11 | BTC | Moving average 50/200 (slow) | $1,000.00 | $0.00 (+0.00%) | +0.11 pts | 0 | - | 0.00% |
| 12 | BTC | RSI buy the dip | $999.02 | $-0.98 (-0.10%) | +0.01 pts | 4 | 50% of 2 | -1.17% |
| 13 | BTC | Buy and hold (benchmark) | $998.92 | $-1.08 (-0.11%) | - | 1 | - | -1.47% |
| 14 | SOL | Moving average 9/21 (fast) | $997.67 | $-2.33 (-0.23%) | -0.78 pts | 5 | 0% of 2 | -1.31% |
| 15 | XRP | Moving average 9/21 (fast) | $996.21 | $-3.79 (-0.38%) | -1.07 pts | 7 | 33% of 3 | -1.15% |
| 16 | ETH | Breakout | $996.04 | $-3.96 (-0.40%) | -0.80 pts | 3 | 0% of 1 | -0.88% |
| 17 | XRP | Breakout | $995.76 | $-4.24 (-0.42%) | -1.12 pts | 3 | 0% of 1 | -0.84% |
| 18 | BTC | Breakout | $994.68 | $-5.32 (-0.53%) | -0.42 pts | 3 | 0% of 1 | -0.98% |
| 19 | BTC | Moving average 9/21 (fast) | $992.88 | $-7.12 (-0.71%) | -0.60 pts | 5 | 0% of 2 | -1.17% |
| 20 | ETH | Moving average 9/21 (fast) | $986.55 | $-13.45 (-1.34%) | -1.75 pts | 7 | 0% of 3 | -1.78% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
