# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,627.32 | Moving average 50/200 (slow) | $46.28 (+4.63%) | +5.81% | 2026-12-06 17:16 |
| ETH | $1,445.81 | Moving average 50/200 (slow) | $22.76 (+2.28%) | +3.71% | 2026-12-06 17:16 |
| SOL | $61.96 | Moving average 50/200 (slow) | $40.58 (+4.06%) | +5.11% | 2026-12-06 17:16 |
| XRP | $0.7777 | Moving average 50/200 (slow) | $37.98 (+3.80%) | +4.64% | 2026-12-06 17:16 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,058.12 | $58.12 (+5.81%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,051.08 | $51.08 (+5.11%) | - | 1 | - | -2.93% |
| 3 | XRP | Buy and hold (benchmark) | $1,046.36 | $46.36 (+4.64%) | - | 1 | - | -2.41% |
| 4 | BTC | Moving average 50/200 (slow) | $1,046.28 | $46.28 (+4.63%) | -1.18 pts | 3 | 100% of 1 | -3.29% |
| 5 | SOL | Moving average 50/200 (slow) | $1,040.58 | $40.58 (+4.06%) | -1.05 pts | 3 | 100% of 1 | -2.93% |
| 6 | XRP | Moving average 50/200 (slow) | $1,037.98 | $37.98 (+3.80%) | -0.84 pts | 3 | 0% of 1 | -2.41% |
| 7 | ETH | Buy and hold (benchmark) | $1,037.15 | $37.15 (+3.71%) | - | 1 | - | -2.87% |
| 8 | SOL | Breakout | $1,026.61 | $26.61 (+2.66%) | -2.45 pts | 10 | 60% of 5 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,022.76 | $22.76 (+2.28%) | -1.44 pts | 5 | 100% of 2 | -2.87% |
| 10 | BTC | RSI buy the dip | $1,009.99 | $9.99 (+1.00%) | -4.81 pts | 22 | 64% of 11 | -1.17% |
| 11 | ETH | Moving average 9/21 (fast) | $1,007.78 | $7.78 (+0.78%) | -2.94 pts | 32 | 38% of 16 | -3.08% |
| 12 | SOL | RSI buy the dip | $1,005.99 | $5.99 (+0.60%) | -4.51 pts | 19 | 89% of 9 | -1.67% |
| 13 | XRP | RSI buy the dip | $1,004.38 | $4.38 (+0.44%) | -4.20 pts | 20 | 70% of 10 | -1.79% |
| 14 | SOL | Moving average 9/21 (fast) | $1,002.96 | $2.96 (+0.30%) | -4.81 pts | 34 | 35% of 17 | -2.60% |
| 15 | ETH | RSI buy the dip | $999.10 | $-0.90 (-0.09%) | -3.80 pts | 19 | 56% of 9 | -2.05% |
| 16 | BTC | Moving average 9/21 (fast) | $998.45 | $-1.55 (-0.16%) | -5.97 pts | 37 | 28% of 18 | -3.93% |
| 17 | BTC | Breakout | $995.99 | $-4.01 (-0.40%) | -6.21 pts | 14 | 29% of 7 | -5.21% |
| 18 | XRP | Breakout | $987.11 | $-12.89 (-1.29%) | -5.92 pts | 14 | 14% of 7 | -4.09% |
| 19 | ETH | Breakout | $980.66 | $-19.34 (-1.93%) | -5.65 pts | 16 | 38% of 8 | -3.18% |
| 20 | XRP | Moving average 9/21 (fast) | $974.87 | $-25.13 (-2.51%) | -7.15 pts | 37 | 22% of 18 | -4.01% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
