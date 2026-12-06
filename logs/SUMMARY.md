# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $44,836.20 | Moving average 50/200 (slow) | $20.30 (+2.03%) | +1.75% | 2026-12-06 10:28 |
| ETH | $1,412.93 | Moving average 50/200 (slow) | $11.85 (+1.18%) | +1.36% | 2026-12-06 10:28 |
| SOL | $59.86 | RSI buy the dip | $10.93 (+1.09%) | +1.55% | 2026-12-06 10:28 |
| XRP | $0.7483 | Moving average 50/200 (slow) | $-1.26 (-0.13%) | +0.68% | 2026-12-06 10:28 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,020.30 | $20.30 (+2.03%) | +0.28 pts | 1 | - | -0.76% |
| 2 | BTC | Buy and hold (benchmark) | $1,017.47 | $17.47 (+1.75%) | - | 1 | - | -1.47% |
| 3 | SOL | Buy and hold (benchmark) | $1,015.45 | $15.45 (+1.55%) | - | 1 | - | -1.29% |
| 4 | ETH | Buy and hold (benchmark) | $1,013.56 | $13.56 (+1.36%) | - | 1 | - | -1.37% |
| 5 | ETH | Moving average 50/200 (slow) | $1,011.85 | $11.85 (+1.18%) | -0.17 pts | 1 | - | -1.37% |
| 6 | SOL | RSI buy the dip | $1,010.93 | $10.93 (+1.09%) | -0.45 pts | 10 | 100% of 5 | -0.54% |
| 7 | SOL | Moving average 50/200 (slow) | $1,010.65 | $10.65 (+1.06%) | -0.48 pts | 1 | - | -1.29% |
| 8 | SOL | Breakout | $1,008.98 | $8.98 (+0.90%) | -0.65 pts | 3 | 0% of 1 | -1.32% |
| 9 | XRP | Buy and hold (benchmark) | $1,006.80 | $6.80 (+0.68%) | - | 1 | - | -1.43% |
| 10 | BTC | Breakout | $1,006.39 | $6.39 (+0.64%) | -1.11 pts | 5 | 0% of 2 | -1.23% |
| 11 | ETH | RSI buy the dip | $1,004.87 | $4.87 (+0.49%) | -0.87 pts | 6 | 67% of 3 | -0.65% |
| 12 | BTC | RSI buy the dip | $1,002.35 | $2.35 (+0.24%) | -1.51 pts | 8 | 75% of 4 | -1.17% |
| 13 | BTC | Moving average 9/21 (fast) | $1,000.73 | $0.73 (+0.07%) | -1.67 pts | 11 | 0% of 5 | -1.92% |
| 14 | XRP | Moving average 50/200 (slow) | $998.74 | $-1.26 (-0.13%) | -0.81 pts | 3 | 0% of 1 | -1.44% |
| 15 | ETH | Breakout | $998.37 | $-1.63 (-0.16%) | -1.52 pts | 5 | 0% of 2 | -1.35% |
| 16 | XRP | RSI buy the dip | $997.93 | $-2.07 (-0.21%) | -0.89 pts | 6 | 67% of 3 | -0.94% |
| 17 | SOL | Moving average 9/21 (fast) | $992.16 | $-7.84 (-0.78%) | -2.33 pts | 13 | 33% of 6 | -1.97% |
| 18 | XRP | Breakout | $991.38 | $-8.62 (-0.86%) | -1.54 pts | 5 | 0% of 2 | -1.25% |
| 19 | XRP | Moving average 9/21 (fast) | $980.74 | $-19.26 (-1.93%) | -2.61 pts | 15 | 14% of 7 | -1.99% |
| 20 | ETH | Moving average 9/21 (fast) | $979.82 | $-20.18 (-2.02%) | -3.37 pts | 17 | 25% of 8 | -2.93% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
