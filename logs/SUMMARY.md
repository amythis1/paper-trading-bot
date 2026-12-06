# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $43,829.38 | Moving average 50/200 (slow) | $0.00 (+0.00%) | -0.54% | 2026-12-06 06:40 |
| ETH | $1,389.75 | Moving average 50/200 (slow) | $0.00 (+0.00%) | -0.31% | 2026-12-06 06:40 |
| SOL | $58.52 | RSI buy the dip | $0.24 (+0.02%) | -0.73% | 2026-12-06 06:40 |
| XRP | $0.7415 | RSI buy the dip | $2.86 (+0.29%) | -0.23% | 2026-12-06 06:40 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | XRP | RSI buy the dip | $1,002.86 | $2.86 (+0.29%) | +0.52 pts | 2 | 100% of 1 | -0.19% |
| 2 | SOL | RSI buy the dip | $1,000.24 | $0.24 (+0.02%) | +0.75 pts | 3 | 100% of 1 | -0.28% |
| 3 | BTC | Moving average 50/200 (slow) | $1,000.00 | $0.00 (+0.00%) | +0.54 pts | 0 | - | 0.00% |
| 4 | ETH | Moving average 50/200 (slow) | $1,000.00 | $0.00 (+0.00%) | +0.31 pts | 0 | - | 0.00% |
| 5 | ETH | RSI buy the dip | $1,000.00 | $0.00 (+0.00%) | +0.31 pts | 0 | - | 0.00% |
| 6 | SOL | Moving average 50/200 (slow) | $1,000.00 | $0.00 (+0.00%) | +0.73 pts | 0 | - | 0.00% |
| 7 | SOL | Breakout | $1,000.00 | $0.00 (+0.00%) | +0.73 pts | 0 | - | 0.00% |
| 8 | XRP | Moving average 50/200 (slow) | $1,000.00 | $0.00 (+0.00%) | +0.23 pts | 0 | - | 0.00% |
| 9 | BTC | RSI buy the dip | $999.05 | $-0.95 (-0.09%) | +0.44 pts | 3 | 100% of 1 | -0.30% |
| 10 | XRP | Moving average 9/21 (fast) | $997.65 | $-2.35 (-0.23%) | +0.00 pts | 1 | - | -0.33% |
| 11 | XRP | Buy and hold (benchmark) | $997.65 | $-2.35 (-0.23%) | - | 1 | - | -0.54% |
| 12 | ETH | Breakout | $996.93 | $-3.07 (-0.31%) | +0.00 pts | 1 | - | -0.47% |
| 13 | ETH | Buy and hold (benchmark) | $996.93 | $-3.07 (-0.31%) | - | 1 | - | -0.47% |
| 14 | XRP | Breakout | $996.71 | $-3.29 (-0.33%) | -0.09 pts | 1 | - | -0.42% |
| 15 | ETH | Moving average 9/21 (fast) | $996.13 | $-3.87 (-0.39%) | -0.08 pts | 1 | - | -0.42% |
| 16 | BTC | Moving average 9/21 (fast) | $995.10 | $-4.90 (-0.49%) | +0.05 pts | 2 | 0% of 1 | -0.49% |
| 17 | BTC | Buy and hold (benchmark) | $994.63 | $-5.37 (-0.54%) | - | 1 | - | -0.61% |
| 18 | SOL | Moving average 9/21 (fast) | $994.26 | $-5.74 (-0.57%) | +0.15 pts | 2 | 0% of 1 | -0.57% |
| 19 | BTC | Breakout | $993.37 | $-6.63 (-0.66%) | -0.13 pts | 2 | 0% of 1 | -0.66% |
| 20 | SOL | Buy and hold (benchmark) | $992.72 | $-7.28 (-0.73%) | - | 1 | - | -0.78% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
