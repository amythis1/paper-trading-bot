# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,676.17 | Moving average 50/200 (slow) | $47.38 (+4.74%) | +5.92% | 2026-12-06 16:46 |
| ETH | $1,452.72 | Moving average 50/200 (slow) | $27.65 (+2.76%) | +4.21% | 2026-12-06 16:46 |
| SOL | $62.50 | Moving average 50/200 (slow) | $49.65 (+4.97%) | +6.02% | 2026-12-06 16:46 |
| XRP | $0.7824 | Moving average 50/200 (slow) | $44.25 (+4.43%) | +5.27% | 2026-12-06 16:46 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | SOL | Buy and hold (benchmark) | $1,060.24 | $60.24 (+6.02%) | - | 1 | - | -2.93% |
| 2 | BTC | Buy and hold (benchmark) | $1,059.23 | $59.23 (+5.92%) | - | 1 | - | -3.15% |
| 3 | XRP | Buy and hold (benchmark) | $1,052.68 | $52.68 (+5.27%) | - | 1 | - | -2.41% |
| 4 | SOL | Moving average 50/200 (slow) | $1,049.65 | $49.65 (+4.97%) | -1.06 pts | 3 | 100% of 1 | -2.93% |
| 5 | BTC | Moving average 50/200 (slow) | $1,047.38 | $47.38 (+4.74%) | -1.19 pts | 3 | 100% of 1 | -3.29% |
| 6 | XRP | Moving average 50/200 (slow) | $1,044.25 | $44.25 (+4.43%) | -0.84 pts | 3 | 0% of 1 | -2.41% |
| 7 | ETH | Buy and hold (benchmark) | $1,042.11 | $42.11 (+4.21%) | - | 1 | - | -2.87% |
| 8 | SOL | Breakout | $1,031.76 | $31.76 (+3.18%) | -2.85 pts | 9 | 50% of 4 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,027.65 | $27.65 (+2.76%) | -1.45 pts | 5 | 100% of 2 | -2.87% |
| 10 | SOL | RSI buy the dip | $1,014.76 | $14.76 (+1.48%) | -4.55 pts | 19 | 89% of 9 | -1.67% |
| 11 | ETH | Moving average 9/21 (fast) | $1,009.76 | $9.76 (+0.98%) | -3.23 pts | 30 | 40% of 15 | -3.08% |
| 12 | BTC | RSI buy the dip | $1,009.35 | $9.35 (+0.93%) | -4.99 pts | 21 | 70% of 10 | -1.17% |
| 13 | SOL | Moving average 9/21 (fast) | $1,009.33 | $9.33 (+0.93%) | -5.09 pts | 32 | 38% of 16 | -2.60% |
| 14 | BTC | Moving average 9/21 (fast) | $1,008.10 | $8.10 (+0.81%) | -5.11 pts | 34 | 29% of 17 | -3.90% |
| 15 | ETH | RSI buy the dip | $1,003.77 | $3.77 (+0.38%) | -3.83 pts | 18 | 56% of 9 | -2.05% |
| 16 | XRP | RSI buy the dip | $1,001.90 | $1.90 (+0.19%) | -5.08 pts | 18 | 67% of 9 | -1.79% |
| 17 | BTC | Breakout | $998.87 | $-1.13 (-0.11%) | -6.04 pts | 13 | 33% of 6 | -4.96% |
| 18 | XRP | Breakout | $991.40 | $-8.60 (-0.86%) | -6.13 pts | 13 | 17% of 6 | -3.69% |
| 19 | ETH | Breakout | $983.39 | $-16.61 (-1.66%) | -5.87 pts | 15 | 29% of 7 | -3.18% |
| 20 | XRP | Moving average 9/21 (fast) | $982.37 | $-17.63 (-1.76%) | -7.03 pts | 36 | 22% of 18 | -4.01% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
