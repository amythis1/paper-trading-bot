# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $45,067.63 | Moving average 50/200 (slow) | $25.57 (+2.56%) | +2.27% | 2026-12-06 11:13 |
| ETH | $1,411.02 | RSI buy the dip | $11.17 (+1.12%) | +1.22% | 2026-12-06 11:13 |
| SOL | $59.94 | RSI buy the dip | $13.47 (+1.35%) | +1.68% | 2026-12-06 11:13 |
| XRP | $0.7489 | Moving average 50/200 (slow) | $-0.46 (-0.05%) | +0.76% | 2026-12-06 11:13 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 50/200 (slow) | $1,025.57 | $25.57 (+2.56%) | +0.28 pts | 1 | - | -0.76% |
| 2 | BTC | Buy and hold (benchmark) | $1,022.73 | $22.73 (+2.27%) | - | 1 | - | -1.47% |
| 3 | SOL | Buy and hold (benchmark) | $1,016.81 | $16.81 (+1.68%) | - | 1 | - | -1.29% |
| 4 | SOL | RSI buy the dip | $1,013.47 | $13.47 (+1.35%) | -0.33 pts | 12 | 100% of 6 | -0.54% |
| 5 | ETH | Buy and hold (benchmark) | $1,012.19 | $12.19 (+1.22%) | - | 1 | - | -1.37% |
| 6 | SOL | Moving average 50/200 (slow) | $1,012.00 | $12.00 (+1.20%) | -0.48 pts | 1 | - | -1.29% |
| 7 | BTC | Breakout | $1,011.58 | $11.58 (+1.16%) | -1.11 pts | 5 | 0% of 2 | -1.23% |
| 8 | ETH | RSI buy the dip | $1,011.17 | $11.17 (+1.12%) | -0.10 pts | 8 | 75% of 4 | -0.65% |
| 9 | ETH | Moving average 50/200 (slow) | $1,010.48 | $10.48 (+1.05%) | -0.17 pts | 1 | - | -1.37% |
| 10 | SOL | Breakout | $1,010.32 | $10.32 (+1.03%) | -0.65 pts | 3 | 0% of 1 | -1.32% |
| 11 | XRP | Buy and hold (benchmark) | $1,007.61 | $7.61 (+0.76%) | - | 1 | - | -1.43% |
| 12 | BTC | RSI buy the dip | $1,002.35 | $2.35 (+0.24%) | -2.04 pts | 8 | 75% of 4 | -1.17% |
| 13 | BTC | Moving average 9/21 (fast) | $1,000.18 | $0.18 (+0.02%) | -2.25 pts | 13 | 17% of 6 | -1.92% |
| 14 | XRP | Moving average 50/200 (slow) | $999.54 | $-0.46 (-0.05%) | -0.81 pts | 3 | 0% of 1 | -1.44% |
| 15 | XRP | RSI buy the dip | $997.93 | $-2.07 (-0.21%) | -0.97 pts | 6 | 67% of 3 | -0.94% |
| 16 | XRP | Breakout | $992.17 | $-7.83 (-0.78%) | -1.54 pts | 5 | 0% of 2 | -1.25% |
| 17 | ETH | Breakout | $988.90 | $-11.10 (-1.11%) | -2.33 pts | 7 | 33% of 3 | -1.39% |
| 18 | SOL | Moving average 9/21 (fast) | $986.87 | $-13.13 (-1.31%) | -2.99 pts | 15 | 43% of 7 | -1.97% |
| 19 | XRP | Moving average 9/21 (fast) | $979.17 | $-20.83 (-2.08%) | -2.84 pts | 17 | 12% of 8 | -2.14% |
| 20 | ETH | Moving average 9/21 (fast) | $975.87 | $-24.13 (-2.41%) | -3.63 pts | 19 | 22% of 9 | -2.93% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
