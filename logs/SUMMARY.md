# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $44,929.56 | Moving average 50/200 (slow) | $22.43 (+2.24%) | +1.96% | 2026-12-06 10:58 |
| ETH | $1,412.28 | Moving average 50/200 (slow) | $11.38 (+1.14%) | +1.31% | 2026-12-06 10:58 |
| SOL | $59.89 | RSI buy the dip | $13.47 (+1.35%) | +1.60% | 2026-12-06 10:58 |
| XRP | $0.7492 | Moving average 50/200 (slow) | $-0.06 (-0.01%) | +0.80% | 2026-12-06 10:58 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,022.43 | $22.43 (+2.24%) | +0.28 pts | 1 | - | -0.76% |
| 2 | BTC | Buy and hold (benchmark) | $1,019.59 | $19.59 (+1.96%) | - | 1 | - | -1.47% |
| 3 | SOL | Buy and hold (benchmark) | $1,015.96 | $15.96 (+1.60%) | - | 1 | - | -1.29% |
| 4 | SOL | RSI buy the dip | $1,013.47 | $13.47 (+1.35%) | -0.25 pts | 12 | 100% of 6 | -0.54% |
| 5 | ETH | Buy and hold (benchmark) | $1,013.10 | $13.10 (+1.31%) | - | 1 | - | -1.37% |
| 6 | ETH | Moving average 50/200 (slow) | $1,011.38 | $11.38 (+1.14%) | -0.17 pts | 1 | - | -1.37% |
| 7 | SOL | Moving average 50/200 (slow) | $1,011.16 | $11.16 (+1.12%) | -0.48 pts | 1 | - | -1.29% |
| 8 | SOL | Breakout | $1,009.48 | $9.48 (+0.95%) | -0.65 pts | 3 | 0% of 1 | -1.32% |
| 9 | BTC | Breakout | $1,008.48 | $8.48 (+0.85%) | -1.11 pts | 5 | 0% of 2 | -1.23% |
| 10 | XRP | Buy and hold (benchmark) | $1,008.01 | $8.01 (+0.80%) | - | 1 | - | -1.43% |
| 11 | ETH | RSI buy the dip | $1,005.34 | $5.34 (+0.53%) | -0.78 pts | 7 | 67% of 3 | -0.65% |
| 12 | BTC | RSI buy the dip | $1,002.35 | $2.35 (+0.24%) | -1.72 pts | 8 | 75% of 4 | -1.17% |
| 13 | XRP | Moving average 50/200 (slow) | $999.94 | $-0.06 (-0.01%) | -0.81 pts | 3 | 0% of 1 | -1.44% |
| 14 | XRP | RSI buy the dip | $997.93 | $-2.07 (-0.21%) | -1.01 pts | 6 | 67% of 3 | -0.94% |
| 15 | BTC | Moving average 9/21 (fast) | $997.11 | $-2.89 (-0.29%) | -2.25 pts | 13 | 17% of 6 | -1.92% |
| 16 | ETH | Breakout | $995.06 | $-4.94 (-0.49%) | -1.80 pts | 6 | 33% of 3 | -1.35% |
| 17 | XRP | Breakout | $992.57 | $-7.43 (-0.74%) | -1.54 pts | 5 | 0% of 2 | -1.25% |
| 18 | SOL | Moving average 9/21 (fast) | $986.05 | $-13.95 (-1.40%) | -2.99 pts | 15 | 43% of 7 | -1.97% |
| 19 | XRP | Moving average 9/21 (fast) | $979.56 | $-20.44 (-2.04%) | -2.84 pts | 17 | 12% of 8 | -2.14% |
| 20 | ETH | Moving average 9/21 (fast) | $976.74 | $-23.26 (-2.33%) | -3.64 pts | 19 | 22% of 9 | -2.93% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
