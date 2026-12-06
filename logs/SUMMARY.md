# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,200.83 | Moving average 50/200 (slow) | $51.36 (+5.14%) | +4.84% | 2026-12-06 14:45 |
| ETH | $1,432.19 | Moving average 50/200 (slow) | $13.12 (+1.31%) | +2.74% | 2026-12-06 14:45 |
| SOL | $61.00 | Moving average 50/200 (slow) | $24.46 (+2.45%) | +3.48% | 2026-12-06 14:45 |
| XRP | $0.7726 | Moving average 50/200 (slow) | $31.17 (+3.12%) | +3.95% | 2026-12-06 14:45 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,051.36 | $51.36 (+5.14%) | +0.29 pts | 1 | - | -3.15% |
| 2 | BTC | Buy and hold (benchmark) | $1,048.44 | $48.44 (+4.84%) | - | 1 | - | -3.15% |
| 3 | XRP | Buy and hold (benchmark) | $1,039.50 | $39.50 (+3.95%) | - | 1 | - | -2.41% |
| 4 | SOL | Buy and hold (benchmark) | $1,034.79 | $34.79 (+3.48%) | - | 1 | - | -2.93% |
| 5 | XRP | Moving average 50/200 (slow) | $1,031.17 | $31.17 (+3.12%) | -0.83 pts | 3 | 0% of 1 | -2.41% |
| 6 | ETH | Buy and hold (benchmark) | $1,027.38 | $27.38 (+2.74%) | - | 1 | - | -2.87% |
| 7 | SOL | Moving average 50/200 (slow) | $1,024.46 | $24.46 (+2.45%) | -1.03 pts | 3 | 100% of 1 | -2.93% |
| 8 | BTC | Breakout | $1,021.91 | $21.91 (+2.19%) | -2.65 pts | 9 | 50% of 4 | -2.74% |
| 9 | SOL | Breakout | $1,016.31 | $16.31 (+1.63%) | -1.85 pts | 7 | 67% of 3 | -2.14% |
| 10 | ETH | Moving average 50/200 (slow) | $1,013.12 | $13.12 (+1.31%) | -1.43 pts | 5 | 100% of 2 | -2.87% |
| 11 | SOL | RSI buy the dip | $1,010.19 | $10.19 (+1.02%) | -2.46 pts | 16 | 88% of 8 | -1.67% |
| 12 | BTC | RSI buy the dip | $1,008.99 | $8.99 (+0.90%) | -3.95 pts | 16 | 75% of 8 | -1.17% |
| 13 | BTC | Moving average 9/21 (fast) | $1,005.75 | $5.75 (+0.57%) | -4.27 pts | 29 | 21% of 14 | -3.23% |
| 14 | XRP | Breakout | $1,003.99 | $3.99 (+0.40%) | -3.55 pts | 9 | 25% of 4 | -2.45% |
| 15 | ETH | Moving average 9/21 (fast) | $1,000.89 | $0.89 (+0.09%) | -2.65 pts | 25 | 25% of 12 | -3.08% |
| 16 | XRP | RSI buy the dip | $1,000.75 | $0.75 (+0.08%) | -3.87 pts | 14 | 71% of 7 | -1.79% |
| 17 | ETH | RSI buy the dip | $998.43 | $-1.57 (-0.16%) | -2.90 pts | 14 | 57% of 7 | -2.03% |
| 18 | ETH | Breakout | $992.28 | $-7.72 (-0.77%) | -3.51 pts | 11 | 40% of 5 | -1.93% |
| 19 | SOL | Moving average 9/21 (fast) | $987.87 | $-12.13 (-1.21%) | -4.69 pts | 27 | 31% of 13 | -2.48% |
| 20 | XRP | Moving average 9/21 (fast) | $976.77 | $-23.23 (-2.32%) | -6.27 pts | 29 | 14% of 14 | -3.49% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
