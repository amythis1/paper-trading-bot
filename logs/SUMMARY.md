# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $47,168.51 | Moving average 50/200 (slow) | $73.38 (+7.34%) | +7.04% | 2026-12-06 12:44 |
| ETH | $1,450.26 | Moving average 50/200 (slow) | $31.43 (+3.14%) | +4.03% | 2026-12-06 12:44 |
| SOL | $61.94 | Moving average 50/200 (slow) | $45.77 (+4.58%) | +5.07% | 2026-12-06 12:44 |
| XRP | $0.7797 | Moving average 50/200 (slow) | $40.65 (+4.06%) | +4.91% | 2026-12-06 12:44 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,073.38 | $73.38 (+7.34%) | +0.30 pts | 1 | - | -1.17% |
| 2 | BTC | Buy and hold (benchmark) | $1,070.40 | $70.40 (+7.04%) | - | 1 | - | -1.47% |
| 3 | SOL | Buy and hold (benchmark) | $1,050.74 | $50.74 (+5.07%) | - | 1 | - | -1.29% |
| 4 | XRP | Buy and hold (benchmark) | $1,049.05 | $49.05 (+4.91%) | - | 1 | - | -1.43% |
| 5 | BTC | Breakout | $1,048.57 | $48.57 (+4.86%) | -2.18 pts | 7 | 33% of 3 | -1.23% |
| 6 | SOL | Moving average 50/200 (slow) | $1,045.77 | $45.77 (+4.58%) | -0.50 pts | 1 | - | -1.29% |
| 7 | XRP | Moving average 50/200 (slow) | $1,040.65 | $40.65 (+4.06%) | -0.84 pts | 3 | 0% of 1 | -1.44% |
| 8 | ETH | Buy and hold (benchmark) | $1,040.34 | $40.34 (+4.03%) | - | 1 | - | -1.37% |
| 9 | BTC | Moving average 9/21 (fast) | $1,037.15 | $37.15 (+3.71%) | -3.33 pts | 19 | 22% of 9 | -1.92% |
| 10 | SOL | Breakout | $1,035.56 | $35.56 (+3.56%) | -1.52 pts | 5 | 50% of 2 | -1.32% |
| 11 | ETH | Moving average 50/200 (slow) | $1,031.43 | $31.43 (+3.14%) | -0.89 pts | 3 | 100% of 1 | -1.37% |
| 12 | XRP | Breakout | $1,024.48 | $24.48 (+2.45%) | -2.46 pts | 7 | 0% of 3 | -1.43% |
| 13 | SOL | RSI buy the dip | $1,018.53 | $18.53 (+1.85%) | -3.22 pts | 14 | 100% of 7 | -0.54% |
| 14 | ETH | RSI buy the dip | $1,013.17 | $13.17 (+1.32%) | -2.72 pts | 12 | 67% of 6 | -0.65% |
| 15 | ETH | Breakout | $1,010.40 | $10.40 (+1.04%) | -2.99 pts | 9 | 25% of 4 | -1.92% |
| 16 | XRP | Moving average 9/21 (fast) | $1,008.76 | $8.76 (+0.88%) | -4.03 pts | 21 | 10% of 10 | -2.81% |
| 17 | BTC | RSI buy the dip | $1,007.87 | $7.87 (+0.79%) | -6.25 pts | 12 | 83% of 6 | -1.17% |
| 18 | SOL | Moving average 9/21 (fast) | $1,005.64 | $5.64 (+0.56%) | -4.51 pts | 21 | 30% of 10 | -2.48% |
| 19 | XRP | RSI buy the dip | $1,004.48 | $4.48 (+0.45%) | -4.46 pts | 10 | 80% of 5 | -0.94% |
| 20 | ETH | Moving average 9/21 (fast) | $999.59 | $-0.41 (-0.04%) | -4.07 pts | 23 | 18% of 11 | -3.08% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
