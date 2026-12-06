# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,375.10 | Moving average 50/200 (slow) | $40.62 (+4.06%) | +5.24% | 2026-12-06 17:46 |
| ETH | $1,438.00 | Moving average 50/200 (slow) | $17.23 (+1.72%) | +3.15% | 2026-12-06 17:46 |
| SOL | $61.77 | Moving average 50/200 (slow) | $37.39 (+3.74%) | +4.79% | 2026-12-06 17:46 |
| XRP | $0.7735 | Moving average 50/200 (slow) | $32.37 (+3.24%) | +4.07% | 2026-12-06 17:46 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,052.40 | $52.40 (+5.24%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,047.86 | $47.86 (+4.79%) | - | 1 | - | -2.93% |
| 3 | XRP | Buy and hold (benchmark) | $1,040.71 | $40.71 (+4.07%) | - | 1 | - | -2.41% |
| 4 | BTC | Moving average 50/200 (slow) | $1,040.62 | $40.62 (+4.06%) | -1.18 pts | 3 | 100% of 1 | -3.31% |
| 5 | SOL | Moving average 50/200 (slow) | $1,037.39 | $37.39 (+3.74%) | -1.05 pts | 3 | 100% of 1 | -2.93% |
| 6 | XRP | Moving average 50/200 (slow) | $1,032.37 | $32.37 (+3.24%) | -0.83 pts | 3 | 0% of 1 | -2.41% |
| 7 | ETH | Buy and hold (benchmark) | $1,031.55 | $31.55 (+3.15%) | - | 1 | - | -2.87% |
| 8 | SOL | Breakout | $1,026.61 | $26.61 (+2.66%) | -2.12 pts | 10 | 60% of 5 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,017.23 | $17.23 (+1.72%) | -1.43 pts | 5 | 100% of 2 | -2.87% |
| 10 | BTC | RSI buy the dip | $1,004.92 | $4.92 (+0.49%) | -4.75 pts | 23 | 64% of 11 | -1.17% |
| 11 | ETH | Moving average 9/21 (fast) | $1,004.32 | $4.32 (+0.43%) | -2.72 pts | 34 | 35% of 17 | -3.08% |
| 12 | SOL | RSI buy the dip | $1,002.91 | $2.91 (+0.29%) | -4.49 pts | 19 | 89% of 9 | -1.67% |
| 13 | SOL | Moving average 9/21 (fast) | $1,000.47 | $0.47 (+0.05%) | -4.74 pts | 36 | 33% of 18 | -2.60% |
| 14 | XRP | RSI buy the dip | $999.11 | $-0.89 (-0.09%) | -4.16 pts | 21 | 70% of 10 | -1.79% |
| 15 | BTC | Breakout | $995.99 | $-4.01 (-0.40%) | -5.64 pts | 14 | 29% of 7 | -5.21% |
| 16 | ETH | RSI buy the dip | $993.70 | $-6.30 (-0.63%) | -3.78 pts | 19 | 56% of 9 | -2.05% |
| 17 | BTC | Moving average 9/21 (fast) | $992.69 | $-7.31 (-0.73%) | -5.97 pts | 40 | 25% of 20 | -4.49% |
| 18 | XRP | Breakout | $987.11 | $-12.89 (-1.29%) | -5.36 pts | 14 | 14% of 7 | -4.09% |
| 19 | ETH | Breakout | $980.66 | $-19.34 (-1.93%) | -5.09 pts | 16 | 38% of 8 | -3.18% |
| 20 | XRP | Moving average 9/21 (fast) | $967.33 | $-32.67 (-3.27%) | -7.34 pts | 40 | 20% of 20 | -4.43% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
