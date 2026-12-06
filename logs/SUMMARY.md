# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,556.48 | Moving average 50/200 (slow) | $44.69 (+4.47%) | +5.65% | 2026-12-06 17:01 |
| ETH | $1,449.53 | Moving average 50/200 (slow) | $25.39 (+2.54%) | +3.98% | 2026-12-06 17:01 |
| SOL | $62.36 | Moving average 50/200 (slow) | $47.30 (+4.73%) | +5.79% | 2026-12-06 17:01 |
| XRP | $0.7794 | Moving average 50/200 (slow) | $40.25 (+4.02%) | +4.86% | 2026-12-06 17:01 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | SOL | Buy and hold (benchmark) | $1,057.86 | $57.86 (+5.79%) | - | 1 | - | -2.93% |
| 2 | BTC | Buy and hold (benchmark) | $1,056.51 | $56.51 (+5.65%) | - | 1 | - | -3.15% |
| 3 | XRP | Buy and hold (benchmark) | $1,048.65 | $48.65 (+4.86%) | - | 1 | - | -2.41% |
| 4 | SOL | Moving average 50/200 (slow) | $1,047.30 | $47.30 (+4.73%) | -1.06 pts | 3 | 100% of 1 | -2.93% |
| 5 | BTC | Moving average 50/200 (slow) | $1,044.69 | $44.69 (+4.47%) | -1.18 pts | 3 | 100% of 1 | -3.29% |
| 6 | XRP | Moving average 50/200 (slow) | $1,040.25 | $40.25 (+4.02%) | -0.84 pts | 3 | 0% of 1 | -2.41% |
| 7 | ETH | Buy and hold (benchmark) | $1,039.82 | $39.82 (+3.98%) | - | 1 | - | -2.87% |
| 8 | SOL | Breakout | $1,026.61 | $26.61 (+2.66%) | -3.13 pts | 10 | 60% of 5 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,025.39 | $25.39 (+2.54%) | -1.44 pts | 5 | 100% of 2 | -2.87% |
| 10 | SOL | RSI buy the dip | $1,012.49 | $12.49 (+1.25%) | -4.54 pts | 19 | 89% of 9 | -1.67% |
| 11 | SOL | Moving average 9/21 (fast) | $1,009.33 | $9.33 (+0.93%) | -4.85 pts | 32 | 38% of 16 | -2.60% |
| 12 | ETH | Moving average 9/21 (fast) | $1,007.78 | $7.78 (+0.78%) | -3.20 pts | 32 | 38% of 16 | -3.08% |
| 13 | BTC | RSI buy the dip | $1,006.76 | $6.76 (+0.68%) | -4.98 pts | 21 | 70% of 10 | -1.17% |
| 14 | BTC | Moving average 9/21 (fast) | $1,003.22 | $3.22 (+0.32%) | -5.33 pts | 36 | 28% of 18 | -3.90% |
| 15 | ETH | RSI buy the dip | $1,001.67 | $1.67 (+0.17%) | -3.81 pts | 19 | 56% of 9 | -2.05% |
| 16 | XRP | RSI buy the dip | $1,000.38 | $0.38 (+0.04%) | -4.83 pts | 19 | 67% of 9 | -1.79% |
| 17 | BTC | Breakout | $995.99 | $-4.01 (-0.40%) | -6.05 pts | 14 | 29% of 7 | -5.21% |
| 18 | XRP | Breakout | $987.11 | $-12.89 (-1.29%) | -6.15 pts | 14 | 14% of 7 | -4.09% |
| 19 | XRP | Moving average 9/21 (fast) | $982.37 | $-17.63 (-1.76%) | -6.63 pts | 36 | 22% of 18 | -4.01% |
| 20 | ETH | Breakout | $980.66 | $-19.34 (-1.93%) | -5.92 pts | 16 | 38% of 8 | -3.18% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
