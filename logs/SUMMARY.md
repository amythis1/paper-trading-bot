# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,612.72 | Moving average 50/200 (slow) | $45.95 (+4.60%) | +5.78% | 2026-12-06 16:15 |
| ETH | $1,453.33 | Moving average 50/200 (slow) | $28.08 (+2.81%) | +4.25% | 2026-12-06 16:15 |
| SOL | $62.25 | Moving average 50/200 (slow) | $45.46 (+4.55%) | +5.60% | 2026-12-06 16:15 |
| XRP | $0.7825 | Moving average 50/200 (slow) | $44.38 (+4.44%) | +5.28% | 2026-12-06 16:15 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,057.79 | $57.79 (+5.78%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,056.00 | $56.00 (+5.60%) | - | 1 | - | -2.93% |
| 3 | XRP | Buy and hold (benchmark) | $1,052.82 | $52.82 (+5.28%) | - | 1 | - | -2.41% |
| 4 | BTC | Moving average 50/200 (slow) | $1,045.95 | $45.95 (+4.60%) | -1.18 pts | 3 | 100% of 1 | -3.29% |
| 5 | SOL | Moving average 50/200 (slow) | $1,045.46 | $45.46 (+4.55%) | -1.05 pts | 3 | 100% of 1 | -2.93% |
| 6 | XRP | Moving average 50/200 (slow) | $1,044.38 | $44.38 (+4.44%) | -0.84 pts | 3 | 0% of 1 | -2.41% |
| 7 | ETH | Buy and hold (benchmark) | $1,042.54 | $42.54 (+4.25%) | - | 1 | - | -2.87% |
| 8 | ETH | Moving average 50/200 (slow) | $1,028.08 | $28.08 (+2.81%) | -1.45 pts | 5 | 100% of 2 | -2.87% |
| 9 | SOL | Breakout | $1,027.64 | $27.64 (+2.76%) | -2.84 pts | 9 | 50% of 4 | -2.51% |
| 10 | SOL | RSI buy the dip | $1,015.78 | $15.78 (+1.58%) | -4.02 pts | 18 | 89% of 9 | -1.67% |
| 11 | BTC | RSI buy the dip | $1,010.36 | $10.36 (+1.04%) | -4.74 pts | 20 | 70% of 10 | -1.17% |
| 12 | ETH | Moving average 9/21 (fast) | $1,009.13 | $9.13 (+0.91%) | -3.34 pts | 29 | 36% of 14 | -3.08% |
| 13 | BTC | Moving average 9/21 (fast) | $1,008.02 | $8.02 (+0.80%) | -4.98 pts | 33 | 25% of 16 | -3.90% |
| 14 | BTC | Breakout | $1,006.34 | $6.34 (+0.63%) | -5.15 pts | 12 | 33% of 6 | -4.23% |
| 15 | ETH | RSI buy the dip | $1,003.77 | $3.77 (+0.38%) | -3.88 pts | 18 | 56% of 9 | -2.05% |
| 16 | SOL | Moving average 9/21 (fast) | $1,003.41 | $3.41 (+0.34%) | -5.26 pts | 31 | 33% of 15 | -2.60% |
| 17 | XRP | RSI buy the dip | $1,001.90 | $1.90 (+0.19%) | -5.09 pts | 18 | 67% of 9 | -1.79% |
| 18 | XRP | Breakout | $996.19 | $-3.81 (-0.38%) | -5.66 pts | 12 | 17% of 6 | -3.21% |
| 19 | XRP | Moving average 9/21 (fast) | $985.96 | $-14.04 (-1.40%) | -6.69 pts | 33 | 19% of 16 | -4.01% |
| 20 | ETH | Breakout | $983.80 | $-16.20 (-1.62%) | -5.87 pts | 15 | 29% of 7 | -3.18% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
