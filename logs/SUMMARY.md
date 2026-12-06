# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,527.61 | Moving average 50/200 (slow) | $58.79 (+5.88%) | +5.59% | 2026-12-06 13:29 |
| ETH | $1,428.49 | Moving average 50/200 (slow) | $15.95 (+1.59%) | +2.47% | 2026-12-06 13:29 |
| SOL | $61.01 | Moving average 50/200 (slow) | $30.07 (+3.01%) | +3.50% | 2026-12-06 13:29 |
| XRP | $0.7745 | Moving average 50/200 (slow) | $33.71 (+3.37%) | +4.21% | 2026-12-06 13:29 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,058.79 | $58.79 (+5.88%) | +0.29 pts | 1 | - | -2.15% |
| 2 | BTC | Buy and hold (benchmark) | $1,055.86 | $55.86 (+5.59%) | - | 1 | - | -2.15% |
| 3 | XRP | Buy and hold (benchmark) | $1,042.05 | $42.05 (+4.21%) | - | 1 | - | -1.43% |
| 4 | SOL | Buy and hold (benchmark) | $1,034.96 | $34.96 (+3.50%) | - | 1 | - | -1.79% |
| 5 | XRP | Moving average 50/200 (slow) | $1,033.71 | $33.71 (+3.37%) | -0.83 pts | 3 | 0% of 1 | -1.44% |
| 6 | SOL | Moving average 50/200 (slow) | $1,030.07 | $30.07 (+3.01%) | -0.49 pts | 1 | - | -1.79% |
| 7 | BTC | Breakout | $1,027.12 | $27.12 (+2.71%) | -2.87 pts | 8 | 50% of 4 | -2.25% |
| 8 | BTC | Moving average 9/21 (fast) | $1,025.01 | $25.01 (+2.50%) | -3.08 pts | 22 | 27% of 11 | -1.92% |
| 9 | ETH | Buy and hold (benchmark) | $1,024.72 | $24.72 (+2.47%) | - | 1 | - | -1.66% |
| 10 | SOL | Breakout | $1,022.33 | $22.33 (+2.23%) | -1.26 pts | 6 | 67% of 3 | -1.56% |
| 11 | XRP | Breakout | $1,017.64 | $17.64 (+1.76%) | -2.44 pts | 7 | 0% of 3 | -1.43% |
| 12 | ETH | Moving average 50/200 (slow) | $1,015.95 | $15.95 (+1.59%) | -0.88 pts | 3 | 100% of 1 | -1.66% |
| 13 | SOL | RSI buy the dip | $1,013.53 | $13.53 (+1.35%) | -2.14 pts | 15 | 100% of 7 | -0.54% |
| 14 | BTC | RSI buy the dip | $1,005.67 | $5.67 (+0.57%) | -5.02 pts | 14 | 71% of 7 | -1.17% |
| 15 | ETH | RSI buy the dip | $1,005.22 | $5.22 (+0.52%) | -1.95 pts | 13 | 67% of 6 | -0.81% |
| 16 | XRP | RSI buy the dip | $999.73 | $-0.27 (-0.03%) | -4.23 pts | 11 | 80% of 5 | -0.94% |
| 17 | ETH | Breakout | $994.72 | $-5.28 (-0.53%) | -3.00 pts | 10 | 40% of 5 | -1.92% |
| 18 | ETH | Moving average 9/21 (fast) | $993.30 | $-6.70 (-0.67%) | -3.14 pts | 24 | 25% of 12 | -3.08% |
| 19 | SOL | Moving average 9/21 (fast) | $991.16 | $-8.84 (-0.88%) | -4.38 pts | 24 | 33% of 12 | -2.48% |
| 20 | XRP | Moving average 9/21 (fast) | $990.35 | $-9.65 (-0.96%) | -5.17 pts | 24 | 17% of 12 | -2.81% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
