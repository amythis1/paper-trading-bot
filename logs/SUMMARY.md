# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $45,105.57 | Moving average 50/200 (slow) | $26.43 (+2.64%) | +2.36% | 2026-12-06 11:43 |
| ETH | $1,407.63 | RSI buy the dip | $9.24 (+0.92%) | +0.98% | 2026-12-06 11:43 |
| SOL | $60.22 | RSI buy the dip | $17.69 (+1.77%) | +2.16% | 2026-12-06 11:43 |
| XRP | $0.7490 | Moving average 50/200 (slow) | $-0.33 (-0.03%) | +0.77% | 2026-12-06 11:43 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,026.43 | $26.43 (+2.64%) | +0.28 pts | 1 | - | -0.91% |
| 2 | BTC | Buy and hold (benchmark) | $1,023.59 | $23.59 (+2.36%) | - | 1 | - | -1.47% |
| 3 | SOL | Buy and hold (benchmark) | $1,021.56 | $21.56 (+2.16%) | - | 1 | - | -1.29% |
| 4 | SOL | RSI buy the dip | $1,017.69 | $17.69 (+1.77%) | -0.39 pts | 13 | 100% of 6 | -0.54% |
| 5 | SOL | Moving average 50/200 (slow) | $1,016.73 | $16.73 (+1.67%) | -0.48 pts | 1 | - | -1.29% |
| 6 | SOL | Breakout | $1,015.04 | $15.04 (+1.50%) | -0.65 pts | 3 | 0% of 1 | -1.32% |
| 7 | ETH | Buy and hold (benchmark) | $1,009.76 | $9.76 (+0.98%) | - | 1 | - | -1.37% |
| 8 | ETH | RSI buy the dip | $1,009.24 | $9.24 (+0.92%) | -0.05 pts | 9 | 75% of 4 | -0.65% |
| 9 | BTC | Breakout | $1,008.46 | $8.46 (+0.85%) | -1.51 pts | 6 | 33% of 3 | -1.23% |
| 10 | ETH | Moving average 50/200 (slow) | $1,008.05 | $8.05 (+0.81%) | -0.17 pts | 1 | - | -1.37% |
| 11 | XRP | Buy and hold (benchmark) | $1,007.75 | $7.75 (+0.77%) | - | 1 | - | -1.43% |
| 12 | BTC | RSI buy the dip | $1,003.33 | $3.33 (+0.33%) | -2.03 pts | 9 | 75% of 4 | -1.17% |
| 13 | XRP | Moving average 50/200 (slow) | $999.67 | $-0.33 (-0.03%) | -0.81 pts | 3 | 0% of 1 | -1.44% |
| 14 | BTC | Moving average 9/21 (fast) | $999.12 | $-0.88 (-0.09%) | -2.45 pts | 16 | 25% of 8 | -1.92% |
| 15 | XRP | RSI buy the dip | $998.53 | $-1.47 (-0.15%) | -0.92 pts | 7 | 67% of 3 | -0.94% |
| 16 | XRP | Breakout | $989.73 | $-10.27 (-1.03%) | -1.80 pts | 6 | 0% of 3 | -1.25% |
| 17 | ETH | Breakout | $986.43 | $-13.57 (-1.36%) | -2.33 pts | 8 | 25% of 4 | -1.64% |
| 18 | SOL | Moving average 9/21 (fast) | $984.24 | $-15.76 (-1.58%) | -3.73 pts | 18 | 33% of 9 | -1.97% |
| 19 | XRP | Moving average 9/21 (fast) | $979.37 | $-20.63 (-2.06%) | -2.84 pts | 18 | 11% of 9 | -2.14% |
| 20 | ETH | Moving average 9/21 (fast) | $975.09 | $-24.91 (-2.49%) | -3.47 pts | 20 | 20% of 10 | -2.93% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
