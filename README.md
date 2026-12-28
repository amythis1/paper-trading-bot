# Paper-trading bot (fake money only)

**This is a practice tool, not financial advice.** It uses pretend money. It has no code that can place a real order, and it never asks for exchange API keys or logins. If anyone (or any tool) ever asks you for exchange keys to "make it real", stop and think twice.

## What it does

1. Every minute it reads the latest Bitcoin price (BTC/USDT) from a free public source. It tries Binance first, then Binance's data mirror, Coinbase, and Kraken, so it still works if one is blocked where you live.
2. It runs one simple strategy, a **moving-average crossover**:
   - The *fast* average is the average price of the last 9 minutes. The *slow* average is the last 21 minutes.
   - When the fast average climbs **above** the slow one, prices are turning up, so the bot **buys** with all its fake cash.
   - When the fast average drops **below** the slow one, it **sells** everything back to cash.
3. It starts with a fake **$1,000** and charges a **0.1% fee** on every buy and sell, like a real exchange would.
4. It writes every trade and your running profit or loss to CSV files (open them in Excel or Google Sheets), and prints a summary when you stop it.

## How to run it

You need Python 3.8 or newer. Nothing else to install.

- **Windows:** install Python from python.org (tick "Add Python to PATH"). Open the folder with `paper_bot.py`, type `cmd` in the address bar, press Enter, then run `python paper_bot.py`.
- **Mac / Linux:** open Terminal in this folder and run `python3 paper_bot.py`.

Two ways to use it:

| Command | What happens |
|---|---|
| `python3 paper_bot.py --backtest` | Replays the last ~1,000 minutes (about 16 hours) of real prices in a few seconds. **Start here** to see how it behaves. |
| `python3 paper_bot.py` | Trades live, one check per minute. Leave it running. Press **Ctrl+C** to stop and see the summary. |

Handy options (add them to either command):

- `--balance 500` start with $500 of fake money
- `--fast 5 --slow 20` try different average lengths
- `--fee 0.002` try a 0.2% fee
- `--help` list everything

## Comparing strategies and coins

The cloud version tests **9 strategies on 4 coins (BTC, ETH, SOL, XRP)** at the same time (the last 4 were added on 7 Dec 2026 and started then). That makes 92 separate fake wallets (including the Kraken-fee and Revolut X-fee copies) of $1,000 each, all paying 0.1% fees:

- **Moving average 9/21 (fast)**: buys when the 9-minute average crosses above the 21-minute one, sells when it crosses back below.
- **Moving average 50/200 (slow)**: the same idea with 50 and 200 minutes, so fewer, longer trades.
- **RSI buy the dip**: buys after a sharp drop (RSI under 30) and sells after a sharp rise (RSI over 70).
- **Breakout**: buys when the price beats its highest point of the last hour, sells when it falls below its lowest point of the last 30 minutes.
- **Trend follower (1-hour)**: holds while the price is above its 50-hour average and that trend points up; exits below it or after a 5% drop from its best.
- **MA 9/21 + trend filter + 2% trailing stop**: the fast crossover, but only buys in an uptrend and sells after a 2% drop from its best.
- **Breakout 24h + stop-loss**: buys a new 24-hour high; exits at -3%, a 5% drop from its best, or below the 12-hour low.
- **Daily DCA**: buys an equal slice every day for 14 days and holds.
- **Buy and hold**: buys once and never sells.

Six of these also run a second copy marked **(Kraken fees)** that pays 0.8% per trade, Kraken's fee for small accounts, to show what would really be left on a real $500 account. It's the benchmark: a strategy is only worth it if it beats this.

Since 8 Dec 2026 those six, plus the two market-mood strategies, also run a copy marked **(Revolut X fees)** that pays 0.09% per trade (Revolut X's taker fee; its maker fee is 0%). Revolut X was the cheapest MiCA-licensed exchange with a trading API we found for Germany. Compare each Revolut X copy with its Kraken twin to see how much the fee alone changes the result.

Since 9 Dec 2026 four **low-trade strategies** also run at Revolut X fees, because the first week showed fees eat strategies that trade a lot and plain holding was hard to beat: **Hold with 10% safety net** (holds, sells only after a 10% drop from its best, buys back above the 48-hour average), **Smart DCA** (buys daily, 1.5x the slice under the 7-day average, 0.5x above), **50/50 rebalanced** (keeps half in the coin, half in cash, rebalances when it drifts 2.5 points) and **Weekly trend** (holds while above the 7-day average, cash when 2% below).

`logs/SUMMARY.md` shows the best strategy for each coin and a ranking of all 20. To try the same comparison on your own computer on the last ~16 hours of prices, run `python3 paper_bot.py --compare` (add `--coin ETH`, `SOL` or `XRP` for other coins).

## Run it in the cloud, all the time (free, with GitHub)

GitHub can run the bot for you every 15 minutes on its own computers, even when yours is off. Each run catches up on every minute it missed, so the results are the same as checking every minute. The results are saved in your GitHub repository, and `logs/SUMMARY.md` shows the latest numbers.

If Claude has access to your GitHub, Claude can set this up for you. To do it yourself:

1. Sign up or sign in at [github.com](https://github.com).
2. Click the **+** at the top right, then **New repository**. Name it `paper-trading-bot`, choose **Public**, tick **Add a README file**, and click **Create repository**.
3. Click **Add file > Upload files**, drag in `paper_bot.py`, `strategies.py`, `report.py` and `.gitignore`, and click **Commit changes**.
4. Click **Add file > Create new file**. In the name box type `.github/workflows/paper-bot.yml` (the slashes create folders). Paste in the contents of that file from this folder, and click **Commit changes**.
5. Click the **Actions** tab, then **Paper-trading bot** on the left, then **Run workflow > Run workflow**. That first run starts the fake wallets. Each run stays on for about 5.5 hours, then starts the next one by itself, so it keeps going.
6. To see results, open the `logs` folder in your repository and click `SUMMARY.md`.

To stop it: **Actions** tab > **Paper-trading bot** > the **...** button > **Disable workflow**, then open the run that is in progress and click **Cancel workflow**.

Notes: keep the repository **public**. Public repositories get unlimited free GitHub Actions minutes, while this runs around the clock and would use up a private repository's 2,000 free minutes in about two days. There is nothing secret in it, only fake trades. GitHub's computers are in the US, where Binance blocks access, so the bot automatically uses Coinbase or Kraken there. Each round catches up on every minute since the last one, so small delays don't change the results.

## Telegram alerts (optional)

The cloud bot can message you on Telegram: a daily update that says plainly whether the fake money is up or down, plus a recap with prices, 24-hour moves and the leaderboard. It can also post the recap to a public Telegram channel. The messages only go *to* you; nothing can be ordered through them.

1. In Telegram, search for **@BotFather** (blue tick), open it and tap **Start**.
2. Send `/newbot`. Give it any name (e.g. `My Paper Bot`), then a username that ends in `bot` (e.g. `angelos_paper_bot`).
3. BotFather replies with a **token**, a long code like `123456789:ABC...`. Copy it. Keep it private.
4. Tap the link BotFather gives you (t.me/your_bot_name) and press **Start**. Your bot can only message you after this.
5. Search for **@userinfobot**, tap **Start**. It replies with your **Id**, a number. Copy it.
6. On GitHub, open your repository > **Settings** > **Secrets and variables** > **Actions** > **New repository secret**. Add `TELEGRAM_BOT_TOKEN` with the token, then `TELEGRAM_CHAT_ID` with your Id.
7. The next run picks them up (within about 5.5 hours, or right away if you click **Run workflow** after cancelling the running one).

**Public channel (optional).** To also post the daily recap to a public channel (trade alerts stay private to you):

1. In Telegram, tap the pencil / new message button > **New Channel**, name it (e.g. *Daily Crypto Moves*), choose **Public** and pick a link such as `t.me/dailycryptomoves`.
2. Open the channel > its name > **Administrators** > **Add Admin**, search for your bot's username, and allow **Post Messages**.
3. Add a third repository secret, `TELEGRAM_CHANNEL_ID`, with the channel's username including the `@`, e.g. `@dailycryptomoves`.

The channel post shows prices, 24-hour moves and the top 5 of the paper test, and always says the results are simulated and not financial advice.

Optional, in the same page under the **Variables** tab: `RECAP_TIME` (default `09:00`), `RECAP_TZ` (default `Europe/Berlin`), and `TELEGRAM_ALERTS` set to `trades` if you also want a message for every round with trades.

## Where the results go

A `logs` folder appears next to the script, with two files per run:

- `..._trades_....csv` has one row per buy or sell: price, amount, fee, the profit on that round trip, and your total P&L.
- `..._equity_....csv` has one row per minute: price, both averages, whether you hold BTC or cash, and your total P&L.

## How to read the summary

- **Profit / loss** is how your fake $1,000 did, after fees.
- **Win rate** is how many buy-then-sell round trips made money.
- **Just holding BTC** shows what you would have made by simply buying at the start and doing nothing. If the bot can't beat that, the strategy isn't adding value.

## Honest notes for a beginner

- Crossover strategies on 1-minute charts often **lose money** after fees, because prices wiggle back and forth and trigger lots of small losing trades. That's normal, and it is exactly the lesson paper trading is for.
- Fees matter a lot: every round trip costs about 0.2%. Small daily profit targets can be eaten entirely by fees.
- Real trading also has *slippage* (getting a slightly worse price than you saw), which this bot doesn't model, so real results would be a bit worse.
- Run it for days, not hours, before drawing any conclusions. A good backtest does not predict future results.
- Rules and taxes on crypto trading depend on your country. Check them before using real money.

## Troubleshooting

- **"Could not get prices from any source"**: check your internet connection. Some sources are blocked in some countries; the bot tries all four automatically.
- **Mac error about "certificate verify failed"**: open Finder > Applications > your Python folder and double-click `Install Certificates.command`, then try again.

## Stocks and currencies (since 10 Dec 2026)

The cloud bot also tests **SPY** (S&P 500 ETF), **QQQ** (Nasdaq 100 ETF), **NVDA** (Nvidia), **AAPL** (Apple), **EUR/USD** and **GBP/USD** with fake money (`stocks.py`, prices from Kraken's public data, no key: its xStocks, tokenized shares that follow the real stock and trade 24/7, and its EUR/USD and GBP/USD pairs; Yahoo Finance is the fallback). Only the slow strategies run there: buy and hold, MA 50/200, hold with a 10% safety net, a long trend (above its last-168-hours average) and 50/50 rebalanced. Stocks pay 0.15% per trade (the euro-to-dollar fee a zero-commission broker like Trading 212 charges), currencies 0.1%. If Kraken fails and Yahoo is used, stock prices only move on weekdays, 15:30 to 22:00 Berlin time.

**Day trading (since 14 Dec 2026):** SPY, QQQ, NVDA and AAPL also run three day-trading strategies that only trade in the regular US session (14:30 to 21:00 UTC on weekdays) and are always back in cash by 20:55 UTC, with at most 2 entries a day: an **opening-range breakout** (buys a break above the first 30 minutes' high), an **intraday buy the dip** (RSI under 20, sells on the bounce, 1% stop) and a **session-average trend** (VWAP-style, holds while above the average price since the open). They pay the same 0.15% per trade, so the question is whether any of them beats simply holding after fees.

**More markets (since 14 Dec 2026):** Microsoft, Tesla, Amazon, Meta, Alphabet (Google) and gold (Kraken's PAX Gold token) join the stocks, with the same slow strategies and the three day-trading ones. USD/JPY joins EUR/USD and GBP/USD, and all three currencies get day-trading copies that trade in currency hours (07:00 to 16:00 UTC, London plus the New York overlap) and are in cash by 15:55 UTC.

**Retired (14 Dec 2026):** MA 9/21, RSI buy the dip, Breakout, MA 9/21 + trailing stop, and the Kraken-fee copies of Breakout, MA trail and MA 50/200 stopped trading. They were the clear losers after 8 days (hundreds of trades, losses up to 95%). Their final values stay in `state.json` and the reports.

**Support / resistance + candle patterns (since 14 Dec 2026):** the bot builds 15-minute candles from the 1-minute prices and finds support and resistance like the channel's charts (`candles.levels`). **Support bounce** buys a hammer or bullish engulfing candle at support and sells at resistance (stop 0.5% under support, or -2%); **Resistance breakout** buys a strong 15-minute close above resistance and sells back under it or 2% off its best. They run on BTC, ETH, SOL, XRP at Revolut X fees, and as day trades (US session, out by the close) on the stocks and gold.

## Live adapter (dry run only, since 14 Dec 2026)

**Platform test for stocks (since 14 Dec 2026):** the plain day-trade wallets pay 0.15% per trade, the real cost at Trading 212 with a euro account (0% commission + 0.15% currency fee each way) and about the same as Interactive Brokers on a $250 order ($0.35 minimum). The `kx_` copies run the same five day trades on SPY, QQQ, NVDA and TSLA at Kraken xStocks cost (0% fee with USD, ~0.01% spread, modelled as 0.05%). Comparing each `kx_` wallet with its `day_` twin shows how much the platform choice changes the result. Crypto platforms are compared by the `rx_` (Revolut X, 0.09%) and `kr_` (Kraken, 0.8%) copies.

`live_adapter.py` follows the strategies listed in `live_plan.json` and writes the real orders it **would** place to `logs/live_orders.csv` (pretend balance in `logs/live_dryrun.json`): crypto on Revolut X, stocks on Trading 212. It applies the go-live safety limits ($100 budget, $50 per trade, 4 trades a day, $15 daily loss stop, $75 total loss kill switch, 3% stop on day trades). It places no orders, has no API keys and talks to no exchange; real trading is not built.

**Retired (20 Dec 2026):** EUR/USD, GBP/USD and USD/JPY stopped (Kraken's currency pairs trade too thinly, so the 1-minute prices jump and the results reflect the data, not the strategies), and so did the 1-minute MA 50/200 on stocks (-5% to -7% from fees). Their final values stay in `state.json`.

**Retired (26 Dec 2026):** the last Kraken-fee trading copies (1-hour trend, trend + market mood, breakout 24h + stop, buy the fear; -$2,345 together) and the two weakest stock day trades (intraday buy the dip, session-average trend). From now on a retired wallet's coins are sold once at the current price (with its fee) and its final value keeps counting in SUMMARY.md (marked "retired") and in the daily total, so pruning a loser never looks like a gain.
