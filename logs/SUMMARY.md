# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,494.40 | Moving average 50/200 (slow) | $58.04 (+5.80%) | +5.51% | 2026-12-06 12:59 |
| ETH | $1,435.25 | Moving average 50/200 (slow) | $20.76 (+2.08%) | +2.96% | 2026-12-06 12:59 |
| SOL | $61.47 | Moving average 50/200 (slow) | $37.83 (+3.78%) | +4.28% | 2026-12-06 12:59 |
| XRP | $0.7764 | Moving average 50/200 (slow) | $36.24 (+3.62%) | +4.46% | 2026-12-06 12:59 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,058.04 | $58.04 (+5.80%) | +0.29 pts | 1 | - | -1.63% |
| 2 | BTC | Buy and hold (benchmark) | $1,055.10 | $55.10 (+5.51%) | - | 1 | - | -1.63% |
| 3 | XRP | Buy and hold (benchmark) | $1,044.61 | $44.61 (+4.46%) | - | 1 | - | -1.43% |
| 4 | SOL | Buy and hold (benchmark) | $1,042.77 | $42.77 (+4.28%) | - | 1 | - | -1.29% |
| 5 | SOL | Moving average 50/200 (slow) | $1,037.83 | $37.83 (+3.78%) | -0.49 pts | 1 | - | -1.29% |
| 6 | XRP | Moving average 50/200 (slow) | $1,036.24 | $36.24 (+3.62%) | -0.84 pts | 3 | 0% of 1 | -1.44% |
| 7 | BTC | Breakout | $1,033.58 | $33.58 (+3.36%) | -2.15 pts | 7 | 33% of 3 | -1.63% |
| 8 | ETH | Buy and hold (benchmark) | $1,029.57 | $29.57 (+2.96%) | - | 1 | - | -1.37% |
| 9 | SOL | Breakout | $1,027.70 | $27.70 (+2.77%) | -1.51 pts | 5 | 50% of 2 | -1.32% |
| 10 | BTC | Moving average 9/21 (fast) | $1,025.61 | $25.61 (+2.56%) | -2.95 pts | 20 | 30% of 10 | -1.92% |
| 11 | ETH | Moving average 50/200 (slow) | $1,020.76 | $20.76 (+2.08%) | -0.88 pts | 3 | 100% of 1 | -1.37% |
| 12 | XRP | Breakout | $1,020.14 | $20.14 (+2.01%) | -2.45 pts | 7 | 0% of 3 | -1.43% |
| 13 | SOL | RSI buy the dip | $1,018.53 | $18.53 (+1.85%) | -2.42 pts | 14 | 100% of 7 | -0.54% |
| 14 | ETH | RSI buy the dip | $1,009.98 | $9.98 (+1.00%) | -1.96 pts | 13 | 67% of 6 | -0.65% |
| 15 | XRP | Moving average 9/21 (fast) | $1,004.49 | $4.49 (+0.45%) | -4.01 pts | 21 | 10% of 10 | -2.81% |
| 16 | XRP | RSI buy the dip | $1,004.48 | $4.48 (+0.45%) | -4.01 pts | 10 | 80% of 5 | -0.94% |
| 17 | BTC | RSI buy the dip | $1,001.89 | $1.89 (+0.19%) | -5.32 pts | 13 | 83% of 6 | -1.17% |
| 18 | ETH | Breakout | $999.94 | $-0.06 (-0.01%) | -2.96 pts | 9 | 25% of 4 | -1.92% |
| 19 | SOL | Moving average 9/21 (fast) | $999.77 | $-0.23 (-0.02%) | -4.30 pts | 22 | 36% of 11 | -2.48% |
| 20 | ETH | Moving average 9/21 (fast) | $993.30 | $-6.70 (-0.67%) | -3.63 pts | 24 | 25% of 12 | -3.08% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
