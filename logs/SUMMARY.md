# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $47,196.69 | Moving average 50/200 (slow) | $23.90 (+2.39%) | +7.10% | 2026-12-07 03:58 |
| ETH | $1,469.34 | Moving average 50/200 (slow) | $25.87 (+2.59%) | +5.40% | 2026-12-07 03:58 |
| SOL | $61.47 | Moving average 50/200 (slow) | $17.88 (+1.79%) | +4.28% | 2026-12-07 03:58 |
| XRP | $0.7773 | Moving average 50/200 (slow) | $7.64 (+0.76%) | +4.58% | 2026-12-07 03:58 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,071.04 | $71.04 (+7.10%) | - | 1 | - | -3.46% |
| 2 | ETH | Buy and hold (benchmark) | $1,054.03 | $54.03 (+5.40%) | - | 1 | - | -3.18% |
| 3 | XRP | Buy and hold (benchmark) | $1,045.82 | $45.82 (+4.58%) | - | 1 | - | -2.90% |
| 4 | SOL | Buy and hold (benchmark) | $1,042.77 | $42.77 (+4.28%) | - | 1 | - | -4.04% |
| 5 | ETH | Moving average 50/200 (slow) | $1,025.87 | $25.87 (+2.59%) | -2.82 pts | 9 | 75% of 4 | -2.87% |
| 6 | BTC | Moving average 50/200 (slow) | $1,023.90 | $23.90 (+2.39%) | -4.71 pts | 9 | 25% of 4 | -5.81% |
| 7 | SOL | Moving average 50/200 (slow) | $1,017.88 | $17.88 (+1.79%) | -2.49 pts | 9 | 50% of 4 | -4.14% |
| 8 | SOL | Breakout | $1,014.34 | $14.34 (+1.43%) | -2.84 pts | 18 | 44% of 9 | -2.51% |
| 9 | BTC | Breakout | $1,007.90 | $7.90 (+0.79%) | -6.31 pts | 20 | 40% of 10 | -5.31% |
| 10 | XRP | Moving average 50/200 (slow) | $1,007.64 | $7.64 (+0.76%) | -3.82 pts | 9 | 25% of 4 | -4.35% |
| 11 | SOL | RSI buy the dip | $998.86 | $-1.14 (-0.11%) | -4.39 pts | 36 | 61% of 18 | -3.03% |
| 12 | ETH | RSI buy the dip | $998.58 | $-1.42 (-0.14%) | -5.54 pts | 34 | 53% of 17 | -2.96% |
| 13 | BTC | RSI buy the dip | $990.15 | $-9.85 (-0.99%) | -8.09 pts | 34 | 53% of 17 | -3.12% |
| 14 | XRP | RSI buy the dip | $988.20 | $-11.80 (-1.18%) | -5.76 pts | 34 | 53% of 17 | -2.99% |
| 15 | XRP | Breakout | $983.13 | $-16.87 (-1.69%) | -6.27 pts | 22 | 27% of 11 | -4.48% |
| 16 | ETH | Breakout | $969.20 | $-30.80 (-3.08%) | -8.48 pts | 26 | 31% of 13 | -5.27% |
| 17 | BTC | Moving average 9/21 (fast) | $965.91 | $-34.09 (-3.41%) | -10.51 pts | 79 | 21% of 39 | -8.11% |
| 18 | ETH | Moving average 9/21 (fast) | $962.37 | $-37.63 (-3.76%) | -9.17 pts | 73 | 28% of 36 | -6.32% |
| 19 | SOL | Moving average 9/21 (fast) | $942.12 | $-57.88 (-5.79%) | -10.06 pts | 71 | 23% of 35 | -7.72% |
| 20 | XRP | Moving average 9/21 (fast) | $938.41 | $-61.59 (-6.16%) | -10.74 pts | 73 | 17% of 36 | -7.54% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
