# Paper-trading bot: strategy comparison

**Fake money only. Not financial advice.** Every strategy on every coin started with $1,000.00 of fake money and pays a 0.1% fee per trade.

Running since 2026-12-06 06:06 UTC.

## Best strategy per coin

| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |
|---|---|---|---|---|---|
| BTC | $43,997.88 | Moving average 9/21 (fast) | $0.00 (+0.00%) | +0.00% | 2026-12-06 06:05 |
| ETH | $1,390.27 | Moving average 9/21 (fast) | $0.00 (+0.00%) | +0.00% | 2026-12-06 06:05 |
| SOL | $58.89 | Moving average 9/21 (fast) | $0.00 (+0.00%) | +0.00% | 2026-12-06 06:05 |
| XRP | $0.7419 | Moving average 9/21 (fast) | $0.00 (+0.00%) | +0.00% | 2026-12-06 06:05 |

## Overall ranking (all coins, all strategies)

| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | Moving average 9/21 (fast) | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 2 | BTC | Moving average 50/200 (slow) | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 3 | BTC | RSI buy the dip | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 4 | BTC | Breakout | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 5 | BTC | Buy and hold (benchmark) | $1,000.00 | $0.00 (+0.00%) | - | 0 | - | 0.00% |
| 6 | ETH | Moving average 9/21 (fast) | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 7 | ETH | Moving average 50/200 (slow) | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 8 | ETH | RSI buy the dip | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 9 | ETH | Breakout | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 10 | ETH | Buy and hold (benchmark) | $1,000.00 | $0.00 (+0.00%) | - | 0 | - | 0.00% |
| 11 | SOL | Moving average 9/21 (fast) | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 12 | SOL | Moving average 50/200 (slow) | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 13 | SOL | RSI buy the dip | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 14 | SOL | Breakout | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 15 | SOL | Buy and hold (benchmark) | $1,000.00 | $0.00 (+0.00%) | - | 0 | - | 0.00% |
| 16 | XRP | Moving average 9/21 (fast) | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 17 | XRP | Moving average 50/200 (slow) | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 18 | XRP | RSI buy the dip | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 19 | XRP | Breakout | $1,000.00 | $0.00 (+0.00%) | +0.00 pts | 0 | - | 0.00% |
| 20 | XRP | Buy and hold (benchmark) | $1,000.00 | $0.00 (+0.00%) | - | 0 | - | 0.00% |

**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. *Worst drop* is the biggest fall from a high point, the pain you would have sat through. A strategy is only worth it if it beats buy and hold after fees.

## The strategies

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one.
- **Moving average 50/200 (slow)**: same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70).
- **Breakout**: buys when the price beats its 1-hour high, sells below its 30-minute low.
- **Buy and hold (benchmark)**: buys once and holds; the others should beat this to be worth it.

Each coin has a folder here with `trades_<strategy>.csv` (every trade) and `equity_<strategy>.csv` (value every 5 minutes).
