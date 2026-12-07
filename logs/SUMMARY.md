# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,297.39 | Moving average 50/200 (slow) | $23.61 (+2.36%) | +5.06% | 2026-12-07 01:19 |
| ETH | $1,434.08 | Moving average 50/200 (slow) | $10.89 (+1.09%) | +2.87% | 2026-12-07 01:19 |
| SOL | $60.91 | Breakout | $21.31 (+2.13%) | +3.33% | 2026-12-07 01:19 |
| XRP | $0.7695 | Moving average 50/200 (slow) | $10.73 (+1.07%) | +3.53% | 2026-12-07 01:19 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,050.63 | $50.63 (+5.06%) | - | 1 | - | -3.46% |
| 2 | XRP | Buy and hold (benchmark) | $1,035.33 | $35.33 (+3.53%) | - | 1 | - | -2.90% |
| 3 | SOL | Buy and hold (benchmark) | $1,033.27 | $33.27 (+3.33%) | - | 1 | - | -4.04% |
| 4 | ETH | Buy and hold (benchmark) | $1,028.73 | $28.73 (+2.87%) | - | 1 | - | -3.18% |
| 5 | BTC | Moving average 50/200 (slow) | $1,023.61 | $23.61 (+2.36%) | -2.70 pts | 7 | 33% of 3 | -5.66% |
| 6 | SOL | Breakout | $1,021.31 | $21.31 (+2.13%) | -1.20 pts | 14 | 43% of 7 | -2.51% |
| 7 | SOL | Moving average 50/200 (slow) | $1,018.90 | $18.90 (+1.89%) | -1.44 pts | 8 | 50% of 4 | -3.58% |
| 8 | ETH | Moving average 50/200 (slow) | $1,010.89 | $10.89 (+1.09%) | -1.78 pts | 8 | 75% of 4 | -2.87% |
| 9 | XRP | Moving average 50/200 (slow) | $1,010.73 | $10.73 (+1.07%) | -2.46 pts | 7 | 33% of 3 | -4.35% |
| 10 | BTC | Breakout | $1,001.58 | $1.58 (+0.16%) | -4.91 pts | 18 | 33% of 9 | -5.31% |
| 11 | ETH | RSI buy the dip | $998.64 | $-1.36 (-0.14%) | -3.01 pts | 32 | 56% of 16 | -2.96% |
| 12 | SOL | RSI buy the dip | $995.96 | $-4.04 (-0.40%) | -3.73 pts | 32 | 62% of 16 | -3.03% |
| 13 | XRP | Breakout | $991.59 | $-8.41 (-0.84%) | -4.37 pts | 18 | 22% of 9 | -4.27% |
| 14 | BTC | RSI buy the dip | $991.44 | $-8.56 (-0.86%) | -5.92 pts | 32 | 56% of 16 | -3.12% |
| 15 | XRP | RSI buy the dip | $981.92 | $-18.08 (-1.81%) | -5.34 pts | 28 | 50% of 14 | -2.99% |
| 16 | BTC | Moving average 9/21 (fast) | $964.36 | $-35.64 (-3.56%) | -8.63 pts | 67 | 21% of 33 | -7.21% |
| 17 | ETH | Breakout | $959.48 | $-40.52 (-4.05%) | -6.93 pts | 24 | 25% of 12 | -5.17% |
| 18 | ETH | Moving average 9/21 (fast) | $959.05 | $-40.95 (-4.10%) | -6.97 pts | 63 | 26% of 31 | -5.69% |
| 19 | SOL | Moving average 9/21 (fast) | $949.77 | $-50.23 (-5.02%) | -8.35 pts | 63 | 23% of 31 | -6.37% |
| 20 | XRP | Moving average 9/21 (fast) | $945.99 | $-54.01 (-5.40%) | -8.93 pts | 65 | 16% of 32 | -6.53% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
