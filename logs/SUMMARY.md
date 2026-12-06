# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $46,419.30 | Moving average 50/200 (slow) | $41.61 (+4.16%) | +5.34% | 2026-12-06 16:00 |
| ETH | $1,437.04 | Moving average 50/200 (slow) | $16.55 (+1.66%) | +3.09% | 2026-12-06 16:00 |
| SOL | $61.66 | Moving average 50/200 (slow) | $35.55 (+3.55%) | +4.60% | 2026-12-06 16:00 |
| XRP | $0.7781 | Moving average 50/200 (slow) | $38.51 (+3.85%) | +4.69% | 2026-12-06 16:00 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Buy and hold (benchmark) | $1,053.40 | $53.40 (+5.34%) | - | 1 | - | -3.15% |
| 2 | XRP | Buy and hold (benchmark) | $1,046.90 | $46.90 (+4.69%) | - | 1 | - | -2.41% |
| 3 | SOL | Buy and hold (benchmark) | $1,045.99 | $45.99 (+4.60%) | - | 1 | - | -2.93% |
| 4 | BTC | Moving average 50/200 (slow) | $1,041.61 | $41.61 (+4.16%) | -1.18 pts | 3 | 100% of 1 | -3.29% |
| 5 | XRP | Moving average 50/200 (slow) | $1,038.51 | $38.51 (+3.85%) | -0.84 pts | 3 | 0% of 1 | -2.41% |
| 6 | SOL | Moving average 50/200 (slow) | $1,035.55 | $35.55 (+3.55%) | -1.04 pts | 3 | 100% of 1 | -2.93% |
| 7 | ETH | Buy and hold (benchmark) | $1,030.86 | $30.86 (+3.09%) | - | 1 | - | -2.87% |
| 8 | SOL | Breakout | $1,017.90 | $17.90 (+1.79%) | -2.81 pts | 9 | 50% of 4 | -2.51% |
| 9 | ETH | Moving average 50/200 (slow) | $1,016.55 | $16.55 (+1.66%) | -1.43 pts | 5 | 100% of 2 | -2.87% |
| 10 | SOL | RSI buy the dip | $1,015.78 | $15.78 (+1.58%) | -3.02 pts | 18 | 89% of 9 | -1.67% |
| 11 | BTC | Moving average 9/21 (fast) | $1,007.81 | $7.81 (+0.78%) | -4.56 pts | 32 | 25% of 16 | -3.90% |
| 12 | BTC | RSI buy the dip | $1,007.75 | $7.75 (+0.77%) | -4.57 pts | 19 | 78% of 9 | -1.17% |
| 13 | BTC | Breakout | $1,006.34 | $6.34 (+0.63%) | -4.71 pts | 12 | 33% of 6 | -4.23% |
| 14 | ETH | Moving average 9/21 (fast) | $1,002.26 | $2.26 (+0.23%) | -2.86 pts | 28 | 36% of 14 | -3.08% |
| 15 | XRP | RSI buy the dip | $998.54 | $-1.46 (-0.15%) | -4.84 pts | 17 | 62% of 8 | -1.79% |
| 16 | ETH | RSI buy the dip | $997.73 | $-2.27 (-0.23%) | -3.31 pts | 17 | 50% of 8 | -2.05% |
| 17 | XRP | Breakout | $996.19 | $-3.81 (-0.38%) | -5.07 pts | 12 | 17% of 6 | -3.21% |
| 18 | SOL | Moving average 9/21 (fast) | $995.87 | $-4.13 (-0.41%) | -5.01 pts | 30 | 33% of 15 | -2.60% |
| 19 | XRP | Moving average 9/21 (fast) | $982.91 | $-17.09 (-1.71%) | -6.40 pts | 32 | 19% of 16 | -4.01% |
| 20 | ETH | Breakout | $980.62 | $-19.38 (-1.94%) | -5.02 pts | 14 | 29% of 7 | -3.08% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
