# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,356.12 | Moving average 50/200 (slow) | $42.94 (+4.29%) | +5.20% | 2026-12-06 19:47 |
| ETH | $1,443.81 | Moving average 50/200 (slow) | $19.83 (+1.98%) | +3.57% | 2026-12-06 19:47 |
| SOL | $61.69 | Moving average 50/200 (slow) | $41.05 (+4.11%) | +4.65% | 2026-12-06 19:47 |
| XRP | $0.7713 | Moving average 50/200 (slow) | $30.14 (+3.01%) | +3.77% | 2026-12-06 19:47 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,051.97 | $51.97 (+5.20%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,046.50 | $46.50 (+4.65%) | - | 1 | - | -2.93% |
| 3 | BTC | Moving average 50/200 (slow) | $1,042.94 | $42.94 (+4.29%) | -0.90 pts | 4 | 50% of 2 | -3.31% |
| 4 | SOL | Moving average 50/200 (slow) | $1,041.05 | $41.05 (+4.11%) | -0.54 pts | 4 | 100% of 2 | -2.93% |
| 5 | XRP | Buy and hold (benchmark) | $1,037.75 | $37.75 (+3.77%) | - | 1 | - | -2.49% |
| 6 | ETH | Buy and hold (benchmark) | $1,035.71 | $35.71 (+3.57%) | - | 1 | - | -2.87% |
| 7 | XRP | Moving average 50/200 (slow) | $1,030.14 | $30.14 (+3.01%) | -0.76 pts | 4 | 50% of 2 | -2.41% |
| 8 | SOL | Breakout | $1,022.76 | $22.76 (+2.28%) | -2.37 pts | 11 | 60% of 5 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,019.83 | $19.83 (+1.98%) | -1.59 pts | 6 | 100% of 3 | -2.87% |
| 10 | BTC | RSI buy the dip | $1,009.31 | $9.31 (+0.93%) | -4.27 pts | 28 | 57% of 14 | -1.27% |
| 11 | SOL | RSI buy the dip | $1,005.03 | $5.03 (+0.50%) | -4.15 pts | 24 | 75% of 12 | -1.86% |
| 12 | ETH | RSI buy the dip | $1,001.68 | $1.68 (+0.17%) | -3.40 pts | 23 | 55% of 11 | -2.05% |
| 13 | XRP | RSI buy the dip | $997.28 | $-2.72 (-0.27%) | -4.05 pts | 24 | 58% of 12 | -1.79% |
| 14 | BTC | Breakout | $996.68 | $-3.32 (-0.33%) | -5.53 pts | 15 | 29% of 7 | -5.31% |
| 15 | ETH | Moving average 9/21 (fast) | $991.49 | $-8.51 (-0.85%) | -4.42 pts | 41 | 30% of 20 | -3.08% |
| 16 | SOL | Moving average 9/21 (fast) | $989.99 | $-10.01 (-1.00%) | -5.65 pts | 42 | 29% of 21 | -2.60% |
| 17 | XRP | Breakout | $985.23 | $-14.77 (-1.48%) | -5.25 pts | 15 | 14% of 7 | -4.27% |
| 18 | BTC | Moving average 9/21 (fast) | $984.90 | $-15.10 (-1.51%) | -6.71 pts | 47 | 22% of 23 | -5.86% |
| 19 | ETH | Breakout | $973.33 | $-26.67 (-2.67%) | -6.24 pts | 18 | 33% of 9 | -3.80% |
| 20 | XRP | Moving average 9/21 (fast) | $961.46 | $-38.54 (-3.85%) | -7.63 pts | 47 | 17% of 23 | -5.45% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
