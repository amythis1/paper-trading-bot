# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,681.74 | Moving average 50/200 (slow) | $49.12 (+4.91%) | +5.94% | 2026-12-06 15:30 |
| ETH | $1,440.55 | Moving average 50/200 (slow) | $19.04 (+1.90%) | +3.34% | 2026-12-06 15:30 |
| SOL | $61.76 | Moving average 50/200 (slow) | $37.23 (+3.72%) | +4.77% | 2026-12-06 15:30 |
| XRP | $0.7818 | Moving average 50/200 (slow) | $43.45 (+4.34%) | +5.19% | 2026-12-06 15:30 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,059.36 | $59.36 (+5.94%) | - | 1 | - | -3.15% |
| 2 | XRP | Buy and hold (benchmark) | $1,051.88 | $51.88 (+5.19%) | - | 1 | - | -2.41% |
| 3 | BTC | Moving average 50/200 (slow) | $1,049.12 | $49.12 (+4.91%) | -1.02 pts | 2 | 100% of 1 | -3.15% |
| 4 | SOL | Buy and hold (benchmark) | $1,047.69 | $47.69 (+4.77%) | - | 1 | - | -2.93% |
| 5 | XRP | Moving average 50/200 (slow) | $1,043.45 | $43.45 (+4.34%) | -0.84 pts | 3 | 0% of 1 | -2.41% |
| 6 | SOL | Moving average 50/200 (slow) | $1,037.23 | $37.23 (+3.72%) | -1.05 pts | 3 | 100% of 1 | -2.93% |
| 7 | ETH | Buy and hold (benchmark) | $1,033.38 | $33.38 (+3.34%) | - | 1 | - | -2.87% |
| 8 | SOL | Breakout | $1,019.55 | $19.55 (+1.95%) | -2.81 pts | 9 | 50% of 4 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,019.04 | $19.04 (+1.90%) | -1.43 pts | 5 | 100% of 2 | -2.87% |
| 10 | SOL | RSI buy the dip | $1,015.78 | $15.78 (+1.58%) | -3.19 pts | 18 | 89% of 9 | -1.67% |
| 11 | BTC | Breakout | $1,014.43 | $14.43 (+1.44%) | -4.49 pts | 11 | 40% of 5 | -3.69% |
| 12 | BTC | Moving average 9/21 (fast) | $1,010.98 | $10.98 (+1.10%) | -4.84 pts | 31 | 20% of 15 | -3.90% |
| 13 | BTC | RSI buy the dip | $1,010.65 | $10.65 (+1.07%) | -4.87 pts | 18 | 78% of 9 | -1.17% |
| 14 | XRP | Breakout | $1,003.09 | $3.09 (+0.31%) | -4.88 pts | 11 | 20% of 5 | -3.01% |
| 15 | ETH | Moving average 9/21 (fast) | $1,002.97 | $2.97 (+0.30%) | -3.04 pts | 27 | 31% of 13 | -3.08% |
| 16 | XRP | RSI buy the dip | $1,000.69 | $0.69 (+0.07%) | -5.12 pts | 16 | 62% of 8 | -1.79% |
| 17 | ETH | RSI buy the dip | $998.13 | $-1.87 (-0.19%) | -3.52 pts | 16 | 50% of 8 | -2.05% |
| 18 | SOL | Moving average 9/21 (fast) | $996.38 | $-3.62 (-0.36%) | -5.13 pts | 29 | 29% of 14 | -2.60% |
| 19 | ETH | Breakout | $985.94 | $-14.06 (-1.41%) | -4.74 pts | 13 | 33% of 6 | -2.71% |
| 20 | XRP | Moving average 9/21 (fast) | $985.78 | $-14.22 (-1.42%) | -6.61 pts | 31 | 13% of 15 | -4.01% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
