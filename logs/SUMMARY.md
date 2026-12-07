# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $47,071.66 | Moving average 50/200 (slow) | $21.19 (+2.12%) | +6.82% | 2026-12-07 03:43 |
| ETH | $1,466.65 | Moving average 50/200 (slow) | $23.99 (+2.40%) | +5.21% | 2026-12-07 03:43 |
| SOL | $61.44 | Moving average 50/200 (slow) | $17.38 (+1.74%) | +4.23% | 2026-12-07 03:43 |
| XRP | $0.7774 | Moving average 50/200 (slow) | $7.77 (+0.78%) | +4.60% | 2026-12-07 03:43 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,068.20 | $68.20 (+6.82%) | - | 1 | - | -3.46% |
| 2 | ETH | Buy and hold (benchmark) | $1,052.10 | $52.10 (+5.21%) | - | 1 | - | -3.18% |
| 3 | XRP | Buy and hold (benchmark) | $1,045.96 | $45.96 (+4.60%) | - | 1 | - | -2.90% |
| 4 | SOL | Buy and hold (benchmark) | $1,042.26 | $42.26 (+4.23%) | - | 1 | - | -4.04% |
| 5 | ETH | Moving average 50/200 (slow) | $1,023.99 | $23.99 (+2.40%) | -2.81 pts | 9 | 75% of 4 | -2.87% |
| 6 | BTC | Moving average 50/200 (slow) | $1,021.19 | $21.19 (+2.12%) | -4.70 pts | 9 | 25% of 4 | -5.81% |
| 7 | SOL | Moving average 50/200 (slow) | $1,017.38 | $17.38 (+1.74%) | -2.49 pts | 9 | 50% of 4 | -4.14% |
| 8 | SOL | Breakout | $1,014.34 | $14.34 (+1.43%) | -2.79 pts | 18 | 44% of 9 | -2.51% |
| 9 | BTC | Breakout | $1,007.90 | $7.90 (+0.79%) | -6.03 pts | 20 | 40% of 10 | -5.31% |
| 10 | XRP | Moving average 50/200 (slow) | $1,007.77 | $7.77 (+0.78%) | -3.82 pts | 9 | 25% of 4 | -4.35% |
| 11 | SOL | RSI buy the dip | $999.21 | $-0.79 (-0.08%) | -4.31 pts | 35 | 65% of 17 | -3.03% |
| 12 | ETH | RSI buy the dip | $998.69 | $-1.31 (-0.13%) | -5.34 pts | 33 | 56% of 16 | -2.96% |
| 13 | BTC | RSI buy the dip | $990.15 | $-9.85 (-0.99%) | -7.81 pts | 34 | 53% of 17 | -3.12% |
| 14 | XRP | RSI buy the dip | $988.17 | $-11.83 (-1.18%) | -5.78 pts | 33 | 56% of 16 | -2.99% |
| 15 | XRP | Breakout | $983.13 | $-16.87 (-1.69%) | -6.28 pts | 22 | 27% of 11 | -4.48% |
| 16 | ETH | Breakout | $969.20 | $-30.80 (-3.08%) | -8.29 pts | 26 | 31% of 13 | -5.27% |
| 17 | BTC | Moving average 9/21 (fast) | $963.35 | $-36.65 (-3.66%) | -10.49 pts | 79 | 21% of 39 | -8.11% |
| 18 | ETH | Moving average 9/21 (fast) | $961.41 | $-38.59 (-3.86%) | -9.07 pts | 72 | 28% of 36 | -6.32% |
| 19 | SOL | Moving average 9/21 (fast) | $941.53 | $-58.47 (-5.85%) | -10.07 pts | 70 | 23% of 35 | -7.72% |
| 20 | XRP | Moving average 9/21 (fast) | $938.53 | $-61.47 (-6.15%) | -10.74 pts | 73 | 17% of 36 | -7.54% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
