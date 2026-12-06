# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,615.86 | Moving average 50/200 (slow) | $38.70 (+3.87%) | +5.79% | 2026-12-06 21:47 |
| ETH | $1,443.73 | Moving average 50/200 (slow) | $10.89 (+1.09%) | +3.57% | 2026-12-06 21:47 |
| SOL | $61.97 | Moving average 50/200 (slow) | $37.67 (+3.77%) | +5.12% | 2026-12-06 21:47 |
| XRP | $0.7751 | Moving average 50/200 (slow) | $24.75 (+2.47%) | +4.29% | 2026-12-06 21:48 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,057.86 | $57.86 (+5.79%) | - | 1 | - | -3.15% |
| 2 | SOL | Buy and hold (benchmark) | $1,051.25 | $51.25 (+5.12%) | - | 1 | - | -2.93% |
| 3 | XRP | Buy and hold (benchmark) | $1,042.86 | $42.86 (+4.29%) | - | 1 | - | -2.49% |
| 4 | BTC | Moving average 50/200 (slow) | $1,038.70 | $38.70 (+3.87%) | -1.92 pts | 5 | 50% of 2 | -3.68% |
| 5 | SOL | Moving average 50/200 (slow) | $1,037.67 | $37.67 (+3.77%) | -1.36 pts | 5 | 100% of 2 | -2.93% |
| 6 | ETH | Buy and hold (benchmark) | $1,035.66 | $35.66 (+3.57%) | - | 1 | - | -2.87% |
| 7 | SOL | Breakout | $1,026.38 | $26.38 (+2.64%) | -2.49 pts | 12 | 50% of 6 | -2.51% |
| 8 | XRP | Moving average 50/200 (slow) | $1,024.75 | $24.75 (+2.47%) | -1.81 pts | 5 | 50% of 2 | -2.43% |
| 9 | ETH | Moving average 50/200 (slow) | $1,010.89 | $10.89 (+1.09%) | -2.48 pts | 8 | 75% of 4 | -2.87% |
| 10 | SOL | RSI buy the dip | $1,006.65 | $6.65 (+0.67%) | -4.46 pts | 28 | 71% of 14 | -1.86% |
| 11 | BTC | RSI buy the dip | $1,006.25 | $6.25 (+0.62%) | -5.16 pts | 29 | 57% of 14 | -1.27% |
| 12 | BTC | Breakout | $1,002.02 | $2.02 (+0.20%) | -5.58 pts | 16 | 38% of 8 | -5.31% |
| 13 | ETH | RSI buy the dip | $995.50 | $-4.50 (-0.45%) | -4.02 pts | 25 | 58% of 12 | -2.05% |
| 14 | XRP | RSI buy the dip | $994.35 | $-5.65 (-0.56%) | -4.85 pts | 25 | 58% of 12 | -1.79% |
| 15 | ETH | Moving average 9/21 (fast) | $992.69 | $-7.31 (-0.73%) | -4.30 pts | 46 | 35% of 23 | -3.08% |
| 16 | XRP | Breakout | $991.90 | $-8.10 (-0.81%) | -5.10 pts | 16 | 25% of 8 | -4.27% |
| 17 | BTC | Moving average 9/21 (fast) | $978.02 | $-21.98 (-2.20%) | -7.98 pts | 54 | 22% of 27 | -5.90% |
| 18 | SOL | Moving average 9/21 (fast) | $976.27 | $-23.73 (-2.37%) | -7.50 pts | 50 | 28% of 25 | -3.74% |
| 19 | ETH | Breakout | $972.50 | $-27.50 (-2.75%) | -6.32 pts | 20 | 30% of 10 | -4.01% |
| 20 | XRP | Moving average 9/21 (fast) | $963.23 | $-36.77 (-3.68%) | -7.96 pts | 52 | 19% of 26 | -5.45% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
