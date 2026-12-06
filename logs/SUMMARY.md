# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,649.67 | Moving average 50/200 (slow) | $61.57 (+6.16%) | +5.86% | 2026-12-06 13:30 |
| ETH | $1,431.69 | Moving average 50/200 (slow) | $18.23 (+1.82%) | +2.70% | 2026-12-06 13:30 |
| SOL | $61.05 | Moving average 50/200 (slow) | $30.74 (+3.07%) | +3.56% | 2026-12-06 13:30 |
| XRP | $0.7746 | Moving average 50/200 (slow) | $33.84 (+3.38%) | +4.22% | 2026-12-06 13:30 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,061.57 | $61.57 (+6.16%) | +0.29 pts | 1 | - | -2.15% |
| 2 | BTC | Buy and hold (benchmark) | $1,058.63 | $58.63 (+5.86%) | - | 1 | - | -2.15% |
| 3 | XRP | Buy and hold (benchmark) | $1,042.19 | $42.19 (+4.22%) | - | 1 | - | -1.43% |
| 4 | SOL | Buy and hold (benchmark) | $1,035.64 | $35.64 (+3.56%) | - | 1 | - | -1.79% |
| 5 | XRP | Moving average 50/200 (slow) | $1,033.84 | $33.84 (+3.38%) | -0.83 pts | 3 | 0% of 1 | -1.44% |
| 6 | SOL | Moving average 50/200 (slow) | $1,030.74 | $30.74 (+3.07%) | -0.49 pts | 1 | - | -1.79% |
| 7 | BTC | Breakout | $1,027.12 | $27.12 (+2.71%) | -3.15 pts | 8 | 50% of 4 | -2.25% |
| 8 | ETH | Buy and hold (benchmark) | $1,027.02 | $27.02 (+2.70%) | - | 1 | - | -1.66% |
| 9 | BTC | Moving average 9/21 (fast) | $1,025.01 | $25.01 (+2.50%) | -3.36 pts | 22 | 27% of 11 | -1.92% |
| 10 | SOL | Breakout | $1,022.33 | $22.33 (+2.23%) | -1.33 pts | 6 | 67% of 3 | -1.56% |
| 11 | ETH | Moving average 50/200 (slow) | $1,018.23 | $18.23 (+1.82%) | -0.88 pts | 3 | 100% of 1 | -1.66% |
| 12 | XRP | Breakout | $1,017.77 | $17.77 (+1.78%) | -2.44 pts | 7 | 0% of 3 | -1.43% |
| 13 | SOL | RSI buy the dip | $1,014.19 | $14.19 (+1.42%) | -2.15 pts | 15 | 100% of 7 | -0.54% |
| 14 | ETH | RSI buy the dip | $1,007.47 | $7.47 (+0.75%) | -1.95 pts | 13 | 67% of 6 | -0.81% |
| 15 | BTC | RSI buy the dip | $1,005.67 | $5.67 (+0.57%) | -5.30 pts | 14 | 71% of 7 | -1.17% |
| 16 | XRP | RSI buy the dip | $999.86 | $-0.14 (-0.01%) | -4.23 pts | 11 | 80% of 5 | -0.94% |
| 17 | ETH | Breakout | $994.72 | $-5.28 (-0.53%) | -3.23 pts | 10 | 40% of 5 | -1.92% |
| 18 | ETH | Moving average 9/21 (fast) | $993.30 | $-6.70 (-0.67%) | -3.37 pts | 24 | 25% of 12 | -3.08% |
| 19 | SOL | Moving average 9/21 (fast) | $991.16 | $-8.84 (-0.88%) | -4.45 pts | 24 | 33% of 12 | -2.48% |
| 20 | XRP | Moving average 9/21 (fast) | $990.35 | $-9.65 (-0.96%) | -5.18 pts | 24 | 17% of 12 | -2.81% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
