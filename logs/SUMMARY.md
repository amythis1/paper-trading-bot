# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,703.21 | Moving average 50/200 (slow) | $47.99 (+4.80%) | +5.98% | 2026-12-06 17:31 |
| ETH | $1,445.15 | Moving average 50/200 (slow) | $22.29 (+2.23%) | +3.67% | 2026-12-06 17:31 |
| SOL | $62.04 | Moving average 50/200 (slow) | $41.93 (+4.19%) | +5.24% | 2026-12-06 17:31 |
| XRP | $0.7771 | Moving average 50/200 (slow) | $37.18 (+3.72%) | +4.56% | 2026-12-06 17:31 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,059.84 | $59.84 (+5.98%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,052.44 | $52.44 (+5.24%) | - | 1 | - | -2.93% |
| 3 | BTC | Moving average 50/200 (slow) | $1,047.99 | $47.99 (+4.80%) | -1.19 pts | 3 | 100% of 1 | -3.29% |
| 4 | XRP | Buy and hold (benchmark) | $1,045.55 | $45.55 (+4.56%) | - | 1 | - | -2.41% |
| 5 | SOL | Moving average 50/200 (slow) | $1,041.93 | $41.93 (+4.19%) | -1.05 pts | 3 | 100% of 1 | -2.93% |
| 6 | XRP | Moving average 50/200 (slow) | $1,037.18 | $37.18 (+3.72%) | -0.84 pts | 3 | 0% of 1 | -2.41% |
| 7 | ETH | Buy and hold (benchmark) | $1,036.68 | $36.68 (+3.67%) | - | 1 | - | -2.87% |
| 8 | SOL | Breakout | $1,026.61 | $26.61 (+2.66%) | -2.58 pts | 10 | 60% of 5 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,022.29 | $22.29 (+2.23%) | -1.44 pts | 5 | 100% of 2 | -2.87% |
| 10 | BTC | RSI buy the dip | $1,012.03 | $12.03 (+1.20%) | -4.78 pts | 23 | 64% of 11 | -1.17% |
| 11 | ETH | Moving average 9/21 (fast) | $1,007.78 | $7.78 (+0.78%) | -2.89 pts | 32 | 38% of 16 | -3.08% |
| 12 | SOL | RSI buy the dip | $1,007.29 | $7.29 (+0.73%) | -4.51 pts | 19 | 89% of 9 | -1.67% |
| 13 | XRP | RSI buy the dip | $1,003.76 | $3.76 (+0.38%) | -4.18 pts | 21 | 70% of 10 | -1.79% |
| 14 | SOL | Moving average 9/21 (fast) | $1,002.96 | $2.96 (+0.30%) | -4.95 pts | 34 | 35% of 17 | -2.60% |
| 15 | ETH | RSI buy the dip | $998.65 | $-1.35 (-0.14%) | -3.80 pts | 19 | 56% of 9 | -2.05% |
| 16 | BTC | Moving average 9/21 (fast) | $996.40 | $-3.60 (-0.36%) | -6.34 pts | 38 | 26% of 19 | -4.13% |
| 17 | BTC | Breakout | $995.99 | $-4.01 (-0.40%) | -6.39 pts | 14 | 29% of 7 | -5.21% |
| 18 | XRP | Breakout | $987.11 | $-12.89 (-1.29%) | -5.84 pts | 14 | 14% of 7 | -4.09% |
| 19 | ETH | Breakout | $980.66 | $-19.34 (-1.93%) | -5.60 pts | 16 | 38% of 8 | -3.18% |
| 20 | XRP | Moving average 9/21 (fast) | $974.90 | $-25.10 (-2.51%) | -7.07 pts | 38 | 21% of 19 | -4.01% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
