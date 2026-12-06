# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $45,022.28 | Moving average 50/200 (slow) | $24.54 (+2.45%) | +2.17% | 2026-12-06 11:58 |
| ETH | $1,406.35 | RSI buy the dip | $10.45 (+1.05%) | +0.88% | 2026-12-06 11:58 |
| SOL | $60.03 | RSI buy the dip | $14.48 (+1.45%) | +1.83% | 2026-12-06 11:58 |
| XRP | $0.7473 | RSI buy the dip | $-1.47 (-0.15%) | +0.55% | 2026-12-06 11:59 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,024.54 | $24.54 (+2.45%) | +0.28 pts | 1 | - | -0.91% |
| 2 | BTC | Buy and hold (benchmark) | $1,021.70 | $21.70 (+2.17%) | - | 1 | - | -1.47% |
| 3 | SOL | Buy and hold (benchmark) | $1,018.34 | $18.34 (+1.83%) | - | 1 | - | -1.29% |
| 4 | SOL | RSI buy the dip | $1,014.48 | $14.48 (+1.45%) | -0.39 pts | 13 | 100% of 6 | -0.54% |
| 5 | SOL | Moving average 50/200 (slow) | $1,013.52 | $13.52 (+1.35%) | -0.48 pts | 1 | - | -1.29% |
| 6 | SOL | Breakout | $1,011.84 | $11.84 (+1.18%) | -0.65 pts | 3 | 0% of 1 | -1.32% |
| 7 | ETH | RSI buy the dip | $1,010.45 | $10.45 (+1.05%) | +0.16 pts | 10 | 60% of 5 | -0.65% |
| 8 | ETH | Buy and hold (benchmark) | $1,008.84 | $8.84 (+0.88%) | - | 1 | - | -1.37% |
| 9 | BTC | Breakout | $1,008.46 | $8.46 (+0.85%) | -1.32 pts | 6 | 33% of 3 | -1.23% |
| 10 | ETH | Moving average 50/200 (slow) | $1,007.14 | $7.14 (+0.71%) | -0.17 pts | 1 | - | -1.37% |
| 11 | XRP | Buy and hold (benchmark) | $1,005.46 | $5.46 (+0.55%) | - | 1 | - | -1.43% |
| 12 | BTC | RSI buy the dip | $1,004.49 | $4.49 (+0.45%) | -1.72 pts | 10 | 80% of 5 | -1.17% |
| 13 | XRP | RSI buy the dip | $998.53 | $-1.47 (-0.15%) | -0.69 pts | 9 | 75% of 4 | -0.94% |
| 14 | XRP | Moving average 50/200 (slow) | $997.40 | $-2.60 (-0.26%) | -0.81 pts | 3 | 0% of 1 | -1.44% |
| 15 | BTC | Moving average 9/21 (fast) | $995.40 | $-4.60 (-0.46%) | -2.63 pts | 17 | 25% of 8 | -1.92% |
| 16 | XRP | Breakout | $989.73 | $-10.27 (-1.03%) | -1.57 pts | 6 | 0% of 3 | -1.25% |
| 17 | ETH | Breakout | $986.43 | $-13.57 (-1.36%) | -2.24 pts | 8 | 25% of 4 | -1.64% |
| 18 | SOL | Moving average 9/21 (fast) | $979.50 | $-20.50 (-2.05%) | -3.88 pts | 20 | 30% of 10 | -2.30% |
| 19 | XRP | Moving average 9/21 (fast) | $974.55 | $-25.45 (-2.55%) | -3.09 pts | 20 | 10% of 10 | -2.55% |
| 20 | ETH | Moving average 9/21 (fast) | $972.71 | $-27.29 (-2.73%) | -3.61 pts | 21 | 20% of 10 | -2.93% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
