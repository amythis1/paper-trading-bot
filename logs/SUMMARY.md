# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $45,784.21 | Moving average 50/200 (slow) | $41.88 (+4.19%) | +3.90% | 2026-12-06 12:29 |
| ETH | $1,418.49 | RSI buy the dip | $13.17 (+1.32%) | +1.76% | 2026-12-06 12:29 |
| SOL | $60.54 | Moving average 50/200 (slow) | $22.13 (+2.21%) | +2.70% | 2026-12-06 12:29 |
| XRP | $0.7614 | Moving average 50/200 (slow) | $16.22 (+1.62%) | +2.44% | 2026-12-06 12:29 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,041.88 | $41.88 (+4.19%) | +0.29 pts | 1 | - | -1.17% |
| 2 | BTC | Buy and hold (benchmark) | $1,038.99 | $38.99 (+3.90%) | - | 1 | - | -1.47% |
| 3 | SOL | Buy and hold (benchmark) | $1,026.99 | $26.99 (+2.70%) | - | 1 | - | -1.29% |
| 4 | XRP | Buy and hold (benchmark) | $1,024.43 | $24.43 (+2.44%) | - | 1 | - | -1.43% |
| 5 | SOL | Moving average 50/200 (slow) | $1,022.13 | $22.13 (+2.21%) | -0.49 pts | 1 | - | -1.29% |
| 6 | SOL | RSI buy the dip | $1,018.53 | $18.53 (+1.85%) | -0.85 pts | 14 | 100% of 7 | -0.54% |
| 7 | BTC | Breakout | $1,017.80 | $17.80 (+1.78%) | -2.12 pts | 7 | 33% of 3 | -1.23% |
| 8 | ETH | Buy and hold (benchmark) | $1,017.55 | $17.55 (+1.76%) | - | 1 | - | -1.37% |
| 9 | XRP | Moving average 50/200 (slow) | $1,016.22 | $16.22 (+1.62%) | -0.82 pts | 3 | 0% of 1 | -1.44% |
| 10 | ETH | RSI buy the dip | $1,013.17 | $13.17 (+1.32%) | -0.44 pts | 12 | 67% of 6 | -0.65% |
| 11 | SOL | Breakout | $1,012.15 | $12.15 (+1.22%) | -1.48 pts | 5 | 50% of 2 | -1.32% |
| 12 | ETH | Moving average 50/200 (slow) | $1,008.84 | $8.84 (+0.88%) | -0.87 pts | 3 | 100% of 1 | -1.37% |
| 13 | BTC | RSI buy the dip | $1,007.87 | $7.87 (+0.79%) | -3.11 pts | 12 | 83% of 6 | -1.17% |
| 14 | BTC | Moving average 9/21 (fast) | $1,006.71 | $6.71 (+0.67%) | -3.23 pts | 19 | 22% of 9 | -1.92% |
| 15 | XRP | RSI buy the dip | $1,004.48 | $4.48 (+0.45%) | -2.00 pts | 10 | 80% of 5 | -0.94% |
| 16 | XRP | Breakout | $1,000.43 | $0.43 (+0.04%) | -2.40 pts | 7 | 0% of 3 | -1.43% |
| 17 | ETH | Breakout | $988.26 | $-11.74 (-1.17%) | -2.93 pts | 9 | 25% of 4 | -1.92% |
| 18 | XRP | Moving average 9/21 (fast) | $985.09 | $-14.91 (-1.49%) | -3.93 pts | 21 | 10% of 10 | -2.81% |
| 19 | SOL | Moving average 9/21 (fast) | $982.91 | $-17.09 (-1.71%) | -4.41 pts | 21 | 30% of 10 | -2.48% |
| 20 | ETH | Moving average 9/21 (fast) | $977.69 | $-22.31 (-2.23%) | -3.99 pts | 23 | 18% of 11 | -3.08% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
