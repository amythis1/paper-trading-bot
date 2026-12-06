# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,738.42 | Moving average 50/200 (slow) | $48.78 (+4.88%) | +6.06% | 2026-12-06 15:45 |
| ETH | $1,438.87 | Moving average 50/200 (slow) | $17.85 (+1.78%) | +3.22% | 2026-12-06 15:45 |
| SOL | $61.79 | Moving average 50/200 (slow) | $37.73 (+3.77%) | +4.82% | 2026-12-06 15:45 |
| XRP | $0.7800 | Moving average 50/200 (slow) | $41.05 (+4.10%) | +4.95% | 2026-12-06 15:45 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,060.64 | $60.64 (+6.06%) | - | 1 | - | -3.15% |
| 2 | XRP | Buy and hold (benchmark) | $1,049.45 | $49.45 (+4.95%) | - | 1 | - | -2.41% |
| 3 | BTC | Moving average 50/200 (slow) | $1,048.78 | $48.78 (+4.88%) | -1.19 pts | 3 | 100% of 1 | -3.15% |
| 4 | SOL | Buy and hold (benchmark) | $1,048.20 | $48.20 (+4.82%) | - | 1 | - | -2.93% |
| 5 | XRP | Moving average 50/200 (slow) | $1,041.05 | $41.05 (+4.10%) | -0.84 pts | 3 | 0% of 1 | -2.41% |
| 6 | SOL | Moving average 50/200 (slow) | $1,037.73 | $37.73 (+3.77%) | -1.05 pts | 3 | 100% of 1 | -2.93% |
| 7 | ETH | Buy and hold (benchmark) | $1,032.17 | $32.17 (+3.22%) | - | 1 | - | -2.87% |
| 8 | SOL | Breakout | $1,020.04 | $20.04 (+2.00%) | -2.82 pts | 9 | 50% of 4 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,017.85 | $17.85 (+1.78%) | -1.43 pts | 5 | 100% of 2 | -2.87% |
| 10 | SOL | RSI buy the dip | $1,015.78 | $15.78 (+1.58%) | -3.24 pts | 18 | 89% of 9 | -1.67% |
| 11 | BTC | Breakout | $1,015.66 | $15.66 (+1.57%) | -4.50 pts | 11 | 40% of 5 | -3.69% |
| 12 | BTC | Moving average 9/21 (fast) | $1,012.21 | $12.21 (+1.22%) | -4.84 pts | 31 | 20% of 15 | -3.90% |
| 13 | BTC | RSI buy the dip | $1,010.65 | $10.65 (+1.07%) | -5.00 pts | 18 | 78% of 9 | -1.17% |
| 14 | ETH | Moving average 9/21 (fast) | $1,002.26 | $2.26 (+0.23%) | -2.99 pts | 28 | 36% of 14 | -3.08% |
| 15 | XRP | Breakout | $1,000.78 | $0.78 (+0.08%) | -4.87 pts | 11 | 20% of 5 | -3.01% |
| 16 | XRP | RSI buy the dip | $1,000.69 | $0.69 (+0.07%) | -4.88 pts | 16 | 62% of 8 | -1.79% |
| 17 | ETH | RSI buy the dip | $998.13 | $-1.87 (-0.19%) | -3.40 pts | 16 | 50% of 8 | -2.05% |
| 18 | SOL | Moving average 9/21 (fast) | $995.87 | $-4.13 (-0.41%) | -5.23 pts | 30 | 33% of 15 | -2.60% |
| 19 | ETH | Breakout | $984.79 | $-15.21 (-1.52%) | -4.74 pts | 13 | 33% of 6 | -2.71% |
| 20 | XRP | Moving average 9/21 (fast) | $982.91 | $-17.09 (-1.71%) | -6.65 pts | 32 | 19% of 16 | -4.01% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
