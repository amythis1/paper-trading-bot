# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,826.60 | Moving average 50/200 (slow) | $50.75 (+5.08%) | +6.26% | 2026-12-06 16:30 |
| ETH | $1,455.34 | Moving average 50/200 (slow) | $29.50 (+2.95%) | +4.40% | 2026-12-06 16:30 |
| SOL | $62.69 | Moving average 50/200 (slow) | $52.84 (+5.28%) | +6.35% | 2026-12-06 16:30 |
| XRP | $0.7851 | Moving average 50/200 (slow) | $47.85 (+4.79%) | +5.63% | 2026-12-06 16:31 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | SOL | Buy and hold (benchmark) | $1,063.46 | $63.46 (+6.35%) | - | 1 | - | -2.93% |
| 2 | BTC | Buy and hold (benchmark) | $1,062.64 | $62.64 (+6.26%) | - | 1 | - | -3.15% |
| 3 | XRP | Buy and hold (benchmark) | $1,056.32 | $56.32 (+5.63%) | - | 1 | - | -2.41% |
| 4 | SOL | Moving average 50/200 (slow) | $1,052.84 | $52.84 (+5.28%) | -1.06 pts | 3 | 100% of 1 | -2.93% |
| 5 | BTC | Moving average 50/200 (slow) | $1,050.75 | $50.75 (+5.08%) | -1.19 pts | 3 | 100% of 1 | -3.29% |
| 6 | XRP | Moving average 50/200 (slow) | $1,047.85 | $47.85 (+4.79%) | -0.85 pts | 3 | 0% of 1 | -2.41% |
| 7 | ETH | Buy and hold (benchmark) | $1,043.98 | $43.98 (+4.40%) | - | 1 | - | -2.87% |
| 8 | SOL | Breakout | $1,034.90 | $34.90 (+3.49%) | -2.86 pts | 9 | 50% of 4 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,029.50 | $29.50 (+2.95%) | -1.45 pts | 5 | 100% of 2 | -2.87% |
| 10 | SOL | RSI buy the dip | $1,015.78 | $15.78 (+1.58%) | -4.77 pts | 18 | 89% of 9 | -1.67% |
| 11 | BTC | Moving average 9/21 (fast) | $1,012.64 | $12.64 (+1.26%) | -5.00 pts | 33 | 25% of 16 | -3.90% |
| 12 | ETH | Moving average 9/21 (fast) | $1,010.52 | $10.52 (+1.05%) | -3.35 pts | 29 | 36% of 14 | -3.08% |
| 13 | SOL | Moving average 9/21 (fast) | $1,010.50 | $10.50 (+1.05%) | -5.30 pts | 31 | 33% of 15 | -2.60% |
| 14 | BTC | RSI buy the dip | $1,010.36 | $10.36 (+1.04%) | -5.23 pts | 20 | 70% of 10 | -1.17% |
| 15 | ETH | RSI buy the dip | $1,003.77 | $3.77 (+0.38%) | -4.02 pts | 18 | 56% of 9 | -2.05% |
| 16 | BTC | Breakout | $1,002.09 | $2.09 (+0.21%) | -6.06 pts | 13 | 33% of 6 | -4.77% |
| 17 | XRP | RSI buy the dip | $1,001.90 | $1.90 (+0.19%) | -5.44 pts | 18 | 67% of 9 | -1.79% |
| 18 | XRP | Breakout | $994.82 | $-5.18 (-0.52%) | -6.15 pts | 13 | 17% of 6 | -3.69% |
| 19 | XRP | Moving average 9/21 (fast) | $989.23 | $-10.77 (-1.08%) | -6.71 pts | 33 | 19% of 16 | -4.01% |
| 20 | ETH | Breakout | $985.16 | $-14.84 (-1.48%) | -5.88 pts | 15 | 29% of 7 | -3.18% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
