# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,676.39 | Moving average 50/200 (slow) | $62.18 (+6.22%) | +5.92% | 2026-12-06 13:14 |
| ETH | $1,433.60 | Moving average 50/200 (slow) | $19.58 (+1.96%) | +2.84% | 2026-12-06 13:14 |
| SOL | $61.52 | Moving average 50/200 (slow) | $38.68 (+3.87%) | +4.36% | 2026-12-06 13:14 |
| XRP | $0.7822 | Moving average 50/200 (slow) | $43.98 (+4.40%) | +5.24% | 2026-12-06 13:14 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,062.18 | $62.18 (+6.22%) | +0.29 pts | 1 | - | -2.15% |
| 2 | BTC | Buy and hold (benchmark) | $1,059.23 | $59.23 (+5.92%) | - | 1 | - | -2.15% |
| 3 | XRP | Buy and hold (benchmark) | $1,052.41 | $52.41 (+5.24%) | - | 1 | - | -1.43% |
| 4 | XRP | Moving average 50/200 (slow) | $1,043.98 | $43.98 (+4.40%) | -0.84 pts | 3 | 0% of 1 | -1.44% |
| 5 | SOL | Buy and hold (benchmark) | $1,043.61 | $43.61 (+4.36%) | - | 1 | - | -1.43% |
| 6 | SOL | Moving average 50/200 (slow) | $1,038.68 | $38.68 (+3.87%) | -0.49 pts | 1 | - | -1.43% |
| 7 | SOL | Breakout | $1,028.54 | $28.54 (+2.85%) | -1.51 pts | 5 | 50% of 2 | -1.43% |
| 8 | ETH | Buy and hold (benchmark) | $1,028.39 | $28.39 (+2.84%) | - | 1 | - | -1.59% |
| 9 | XRP | Breakout | $1,027.76 | $27.76 (+2.78%) | -2.47 pts | 7 | 0% of 3 | -1.43% |
| 10 | BTC | Breakout | $1,027.12 | $27.12 (+2.71%) | -3.21 pts | 8 | 50% of 4 | -2.25% |
| 11 | BTC | Moving average 9/21 (fast) | $1,026.00 | $26.00 (+2.60%) | -3.32 pts | 21 | 30% of 10 | -1.92% |
| 12 | ETH | Moving average 50/200 (slow) | $1,019.58 | $19.58 (+1.96%) | -0.88 pts | 3 | 100% of 1 | -1.59% |
| 13 | SOL | RSI buy the dip | $1,018.53 | $18.53 (+1.85%) | -2.51 pts | 14 | 100% of 7 | -0.54% |
| 14 | ETH | RSI buy the dip | $1,008.81 | $8.81 (+0.88%) | -1.96 pts | 13 | 67% of 6 | -0.74% |
| 15 | BTC | RSI buy the dip | $1,005.82 | $5.82 (+0.58%) | -5.34 pts | 13 | 83% of 6 | -1.17% |
| 16 | XRP | RSI buy the dip | $1,004.48 | $4.48 (+0.45%) | -4.79 pts | 10 | 80% of 5 | -0.94% |
| 17 | XRP | Moving average 9/21 (fast) | $997.72 | $-2.28 (-0.23%) | -5.47 pts | 23 | 18% of 11 | -2.81% |
| 18 | ETH | Breakout | $994.72 | $-5.28 (-0.53%) | -3.37 pts | 10 | 40% of 5 | -1.92% |
| 19 | ETH | Moving average 9/21 (fast) | $993.30 | $-6.70 (-0.67%) | -3.51 pts | 24 | 25% of 12 | -3.08% |
| 20 | SOL | Moving average 9/21 (fast) | $991.16 | $-8.84 (-0.88%) | -5.25 pts | 24 | 33% of 12 | -2.48% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
