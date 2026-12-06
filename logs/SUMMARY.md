# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $44,225.67 | Moving average 50/200 (slow) | $6.41 (+0.64%) | +0.36% | 2026-12-06 09:43 |
| ETH | $1,400.09 | RSI buy the dip | $4.87 (+0.49%) | +0.44% | 2026-12-06 09:43 |
| SOL | $59.14 | RSI buy the dip | $10.93 (+1.09%) | +0.32% | 2026-12-06 09:43 |
| XRP | $0.7433 | Moving average 50/200 (slow) | $-2.00 (-0.20%) | +0.01% | 2026-12-06 09:43 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | SOL | RSI buy the dip | $1,010.93 | $10.93 (+1.09%) | +0.77 pts | 10 | 100% of 5 | -0.54% |
| 2 | BTC | Moving average 50/200 (slow) | $1,006.41 | $6.41 (+0.64%) | +0.28 pts | 1 | - | -0.76% |
| 3 | ETH | RSI buy the dip | $1,004.87 | $4.87 (+0.49%) | +0.05 pts | 6 | 67% of 3 | -0.65% |
| 4 | ETH | Buy and hold (benchmark) | $1,004.35 | $4.35 (+0.44%) | - | 1 | - | -1.37% |
| 5 | BTC | Buy and hold (benchmark) | $1,003.62 | $3.62 (+0.36%) | - | 1 | - | -1.47% |
| 6 | SOL | Buy and hold (benchmark) | $1,003.24 | $3.24 (+0.32%) | - | 1 | - | -1.29% |
| 7 | ETH | Moving average 50/200 (slow) | $1,002.65 | $2.65 (+0.27%) | -0.17 pts | 1 | - | -1.37% |
| 8 | BTC | RSI buy the dip | $1,002.35 | $2.35 (+0.24%) | -0.13 pts | 8 | 75% of 4 | -1.17% |
| 9 | XRP | Buy and hold (benchmark) | $1,000.08 | $0.08 (+0.01%) | - | 1 | - | -1.43% |
| 10 | SOL | Moving average 50/200 (slow) | $998.49 | $-1.51 (-0.15%) | -0.47 pts | 1 | - | -1.29% |
| 11 | XRP | Moving average 50/200 (slow) | $998.00 | $-2.00 (-0.20%) | -0.21 pts | 2 | 0% of 1 | -1.43% |
| 12 | XRP | RSI buy the dip | $997.93 | $-2.07 (-0.21%) | -0.21 pts | 6 | 67% of 3 | -0.94% |
| 13 | SOL | Breakout | $996.84 | $-3.16 (-0.32%) | -0.64 pts | 3 | 0% of 1 | -1.32% |
| 14 | BTC | Breakout | $992.68 | $-7.32 (-0.73%) | -1.09 pts | 5 | 0% of 2 | -1.23% |
| 15 | XRP | Breakout | $991.05 | $-8.95 (-0.90%) | -0.90 pts | 4 | 0% of 2 | -0.92% |
| 16 | ETH | Breakout | $989.30 | $-10.70 (-1.07%) | -1.51 pts | 5 | 0% of 2 | -1.35% |
| 17 | XRP | Moving average 9/21 (fast) | $987.71 | $-12.29 (-1.23%) | -1.24 pts | 11 | 20% of 5 | -1.23% |
| 18 | BTC | Moving average 9/21 (fast) | $987.10 | $-12.90 (-1.29%) | -1.65 pts | 11 | 0% of 5 | -1.92% |
| 19 | SOL | Moving average 9/21 (fast) | $982.85 | $-17.15 (-1.72%) | -2.04 pts | 11 | 20% of 5 | -1.97% |
| 20 | ETH | Moving average 9/21 (fast) | $973.68 | $-26.32 (-2.63%) | -3.07 pts | 15 | 14% of 7 | -2.93% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
