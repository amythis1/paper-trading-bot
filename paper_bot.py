#!/usr/bin/env python3
"""
Paper-trading bot: a PRACTICE bot that uses FAKE money only.

- It reads public market prices (no account, no API keys).
- It runs one simple strategy: a moving-average crossover on BTC/USDT.
- It pretends to buy and sell with a fake starting balance, charging a 0.1% fee
  on every trade, and writes everything to CSV files in the "logs" folder.

It has NO code that can place a real order, and it never asks for exchange keys.
This is an educational tool, not financial advice.

Needs only Python 3.8+ (no extra installs).

Examples:
    python3 paper_bot.py                 # trade live, checking once a minute
    python3 paper_bot.py --backtest      # replay the last ~1000 minutes instantly
    python3 paper_bot.py --cloud         # one catch-up run, for a schedule
    python3 paper_bot.py --help          # all options
"""

import argparse
import csv
import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone

# ---------------------------------------------------------------------------
# Settings (you can also change these from the command line, see --help)
# ---------------------------------------------------------------------------
DEFAULT_BALANCE = 1000.0   # fake US dollars (USDT) you start with
FEE_RATE = 0.001           # 0.1% fee per trade, typical for big exchanges
FAST = 9                   # fast moving average: average of the last 9 candles
SLOW = 21                  # slow moving average: average of the last 21 candles
INTERVAL_SECONDS = 60      # 1-minute candles

USER_AGENT = "paper-trading-bot/1.0"


# ---------------------------------------------------------------------------
# Price data: public, read-only endpoints. Tried in order until one works.
# Each returns a list of (timestamp_seconds, close_price) for FINISHED candles,
# oldest first.
# ---------------------------------------------------------------------------
def _get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _binance(host, limit):
    url = f"https://{host}/api/v3/klines?symbol=BTCUSDT&interval=1m&limit={limit + 1}"
    rows = _get_json(url)
    # row = [open_time_ms, open, high, low, close, volume, close_time_ms, ...]
    candles = [(int(r[0]) // 1000, float(r[4])) for r in rows]
    return candles[:-1]  # the last candle is still forming, drop it


def from_binance(limit):
    return _binance("api.binance.com", limit)


def from_binance_data(limit):
    return _binance("data-api.binance.vision", limit)


def from_coinbase(limit):
    limit = min(limit, 299)
    url = "https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=60"
    rows = _get_json(url)
    # row = [time, low, high, open, close, volume], newest first
    candles = sorted((int(r[0]), float(r[4])) for r in rows)
    return candles[:-1][-limit:]


def from_kraken(limit):
    url = "https://api.kraken.com/0/public/OHLC?pair=XBTUSD&interval=1"
    data = _get_json(url)
    if data.get("error"):
        raise RuntimeError(data["error"])
    key = next(k for k in data["result"] if k != "last")
    rows = data["result"][key]
    # row = [time, open, high, low, close, vwap, volume, count], oldest first
    candles = [(int(r[0]), float(r[4])) for r in rows]
    return candles[:-1][-limit:]


SOURCES = [
    ("Binance", from_binance),
    ("Binance (data mirror)", from_binance_data),
    ("Coinbase", from_coinbase),
    ("Kraken", from_kraken),
]


def get_candles(limit, preferred=None):
    """Return (source_name, candles). Tries each source until one works."""
    order = SOURCES
    if preferred:
        order = [s for s in SOURCES if s[0] == preferred] + [s for s in SOURCES if s[0] != preferred]
    errors = []
    for name, fn in order:
        try:
            candles = fn(limit)
            if len(candles) >= 2:
                return name, candles
            errors.append(f"{name}: not enough data")
        except Exception as e:  # network error, blocked in your country, etc.
            errors.append(f"{name}: {e}")
    raise RuntimeError("Could not get prices from any source:\n  " + "\n  ".join(errors))


# ---------------------------------------------------------------------------
# Strategy: moving-average crossover
#   When the short-term average rises ABOVE the long-term average, momentum is
#   turning up -> BUY. When it falls BELOW -> SELL. That's all.
# ---------------------------------------------------------------------------
def sma(values, n):
    return sum(values[-n:]) / n


def signal(closes, fast, slow):
    """Return 'BUY', 'SELL' or None, based on the last two finished candles."""
    if len(closes) < slow + 1:
        return None
    fast_now, slow_now = sma(closes, fast), sma(closes, slow)
    fast_prev, slow_prev = sma(closes[:-1], fast), sma(closes[:-1], slow)
    if fast_prev <= slow_prev and fast_now > slow_now:
        return "BUY"
    if fast_prev >= slow_prev and fast_now < slow_now:
        return "SELL"
    return None


# ---------------------------------------------------------------------------
# Fake wallet
# ---------------------------------------------------------------------------
class PaperWallet:
    def __init__(self, balance, fee_rate):
        self.start = balance
        self.cash = balance
        self.btc = 0.0
        self.fee_rate = fee_rate
        self.fees_paid = 0.0
        self.trades = 0
        self.wins = 0
        self.losses = 0
        self.entry_cost = 0.0  # what the current position cost, incl. fee

    def equity(self, price):
        return self.cash + self.btc * price

    def buy_all(self, price):
        fee = self.cash * self.fee_rate
        qty = (self.cash - fee) / price
        self.entry_cost = self.cash
        self.btc, self.cash = qty, 0.0
        self.fees_paid += fee
        self.trades += 1
        return qty, fee, None

    def sell_all(self, price):
        gross = self.btc * price
        fee = gross * self.fee_rate
        qty = self.btc
        self.cash, self.btc = gross - fee, 0.0
        self.fees_paid += fee
        self.trades += 1
        profit = self.cash - self.entry_cost
        if profit > 0:
            self.wins += 1
        else:
            self.losses += 1
        return qty, fee, profit


# ---------------------------------------------------------------------------
# CSV logging
# ---------------------------------------------------------------------------
TRADE_FIELDS = ["time_utc", "action", "price", "btc_amount", "fee_usd",
                "trade_profit_usd", "cash_usd", "btc_held", "equity_usd",
                "total_pnl_usd", "total_pnl_pct"]
EQUITY_FIELDS = ["time_utc", "price", "fast_ma", "slow_ma", "position",
                 "equity_usd", "total_pnl_usd", "total_pnl_pct"]


class Logger:
    def __init__(self, folder, tag, stamp=None):
        os.makedirs(folder, exist_ok=True)
        if stamp is None:
            stamp = datetime.now().strftime("_%Y%m%d_%H%M%S")
        self.trades_path = os.path.join(folder, f"{tag}_trades{stamp}.csv")
        self.equity_path = os.path.join(folder, f"{tag}_equity{stamp}.csv")
        for path, fields in ((self.trades_path, TRADE_FIELDS), (self.equity_path, EQUITY_FIELDS)):
            if not os.path.exists(path):  # cloud mode keeps adding to the same files
                with open(path, "w", newline="") as f:
                    csv.writer(f).writerow(fields)

    @staticmethod
    def _append(path, row):
        with open(path, "a", newline="") as f:
            csv.writer(f).writerow(row)

    def trade(self, row):
        self._append(self.trades_path, row)

    def equity(self, row):
        self._append(self.equity_path, row)


def ts(seconds):
    return datetime.fromtimestamp(seconds, tz=timezone.utc).strftime("%Y-%m-%d %H:%M")


def money(x):
    return f"${x:,.2f}"


# ---------------------------------------------------------------------------
# One step: look at the latest finished candle and act on the signal
# ---------------------------------------------------------------------------
def step(wallet, log, closes, t, args, quiet=False):
    price = closes[-1]
    sig = signal(closes, args.fast, args.slow)
    action = None
    if sig == "BUY" and wallet.cash > 0:
        qty, fee, profit = wallet.buy_all(price)
        action = "BUY"
    elif sig == "SELL" and wallet.btc > 0:
        qty, fee, profit = wallet.sell_all(price)
        action = "SELL"

    eq = wallet.equity(price)
    pnl = eq - wallet.start
    pnl_pct = pnl / wallet.start * 100

    if action:
        log.trade([ts(t), action, f"{price:.2f}", f"{qty:.8f}", f"{fee:.4f}",
                   "" if profit is None else f"{profit:.4f}",
                   f"{wallet.cash:.4f}", f"{wallet.btc:.8f}", f"{eq:.4f}",
                   f"{pnl:.4f}", f"{pnl_pct:.4f}"])
        extra = "" if profit is None else f"  trade result {money(profit)}"
        print(f"[{ts(t)}] {action:4} {qty:.6f} BTC at {money(price)} "
              f"(fee {money(fee)}){extra}  | total P&L {money(pnl)} ({pnl_pct:+.2f}%)")

    if len(closes) >= args.slow:
        f_ma, s_ma = sma(closes, args.fast), sma(closes, args.slow)
        log.equity([ts(t), f"{price:.2f}", f"{f_ma:.2f}", f"{s_ma:.2f}",
                    "BTC" if wallet.btc > 0 else "cash", f"{eq:.4f}",
                    f"{pnl:.4f}", f"{pnl_pct:.4f}"])
        if not quiet and not action:
            trend = "fast above slow" if f_ma > s_ma else "fast below slow"
            print(f"[{ts(t)}] BTC {money(price)} | {trend} | holding "
                  f"{'BTC' if wallet.btc > 0 else 'cash'} | P&L {money(pnl)} ({pnl_pct:+.2f}%)")


def summary(wallet, last_price, first_price, log, source):
    eq = wallet.equity(last_price)
    pnl = eq - wallet.start
    hold = (last_price / first_price - 1) * 100 if first_price else 0.0
    closed = wallet.wins + wallet.losses
    print("\n" + "=" * 60)
    print("SUMMARY (paper trading, fake money)")
    print("=" * 60)
    print(f"Price source:       {source}")
    print(f"Starting balance:   {money(wallet.start)}")
    print(f"Ending value:       {money(eq)}" + ("  (still holding BTC)" if wallet.btc > 0 else ""))
    print(f"Profit / loss:      {money(pnl)} ({pnl / wallet.start * 100:+.2f}%)")
    print(f"Trades:             {wallet.trades}  (fees paid {money(wallet.fees_paid)})")
    if closed:
        print(f"Round trips:        {closed}  ({wallet.wins} won, {wallet.losses} lost, "
              f"win rate {wallet.wins / closed * 100:.0f}%)")
    print(f"Just holding BTC:   {hold:+.2f}% over the same period (for comparison)")
    print(f"Trade log:          {log.trades_path}")
    print(f"P&L every minute:   {log.equity_path}")
    print("\nReminder: this is a learning tool, not financial advice. Results on")
    print("fake money and past prices do not predict real results.")


# ---------------------------------------------------------------------------
# Modes
# ---------------------------------------------------------------------------
def run_backtest(args):
    source, candles = get_candles(1000, args.source)
    print(f"Backtest on {len(candles)} one-minute candles from {source} "
          f"({ts(candles[0][0])} to {ts(candles[-1][0])} UTC)\n")
    wallet = PaperWallet(args.balance, args.fee)
    log = Logger(args.logs, "backtest")
    closes = []
    for t, c in candles:
        closes.append(c)
        step(wallet, log, closes, t, args, quiet=True)
    summary(wallet, closes[-1], closes[args.slow - 1] if len(closes) >= args.slow else closes[0],
            log, source)


def run_live(args):
    wallet = PaperWallet(args.balance, args.fee)
    log = Logger(args.logs, "live")
    source, candles = get_candles(args.slow + 5, args.source)
    closes = [c for _, c in candles]
    last_t = candles[-1][0]
    first_price = closes[-1]
    print(f"Live paper trading on BTC/USDT, prices from {source}.")
    print(f"Fake balance {money(args.balance)}, fee {args.fee * 100:.2f}% per trade, "
          f"MA {args.fast}/{args.slow} on 1-minute candles.")
    print("Checking once a minute. Press Ctrl+C to stop and see the summary.\n")
    print(f"[{ts(last_t)}] Starting price {money(first_price)}. Waiting for a crossover...")
    try:
        while True:
            time.sleep(max(5, INTERVAL_SECONDS - (time.time() % INTERVAL_SECONDS) + 3))
            try:
                source, candles = get_candles(args.slow + 5, source)
            except RuntimeError as e:
                print(f"Could not fetch prices this minute, will retry. ({e})")
                continue
            for t, c in candles:
                if t > last_t:  # only new finished candles
                    closes.append(c)
                    closes = closes[-500:]
                    last_t = t
                    step(wallet, log, closes, t, args)
    except KeyboardInterrupt:
        pass
    summary(wallet, closes[-1], first_price, log, source)


# ---------------------------------------------------------------------------
# Cloud mode: for running on a schedule (e.g. GitHub Actions every 30 minutes).
# Each run picks up where the last one stopped: it remembers the fake wallet in
# logs/state.json and processes every 1-minute candle it hasn't seen yet, so the
# results are the same as if it had checked every single minute.
# ---------------------------------------------------------------------------
WALLET_FIELDS = ["start", "cash", "btc", "fee_rate", "fees_paid", "trades",
                 "wins", "losses", "entry_cost"]


def run_cloud(args):
    state_path = os.path.join(args.logs, "state.json")
    state = {}
    if os.path.exists(state_path):
        with open(state_path) as f:
            state = json.load(f)
    wallet = PaperWallet(args.balance, args.fee)
    for k in WALLET_FIELDS:
        if k in state.get("wallet", {}):
            setattr(wallet, k, state["wallet"][k])
    source, candles = get_candles(1000, args.source)
    last_t = state.get("last_t", 0)
    first_price = state.get("first_price")
    if not first_price:
        # first run ever: start fresh from now, don't trade on old candles
        first_price, last_t = candles[-1][1], candles[-1][0]
        print(f"First run. Fake wallet {money(wallet.start)}, starting at BTC {money(first_price)}.")
    log = Logger(args.logs, "cloud", stamp="")
    closes, new = [], 0
    for t, c in candles:
        closes.append(c)
        if t > last_t:
            step(wallet, log, closes, t, args, quiet=True)
            last_t, new = t, new + 1
    print(f"Processed {new} new one-minute candles from {source}.")
    state = {"wallet": {k: getattr(wallet, k) for k in WALLET_FIELDS},
             "last_t": last_t, "first_price": first_price,
             "started": state.get("started", ts(time.time())), "source": source}
    with open(state_path, "w") as f:
        json.dump(state, f, indent=2)

    price = closes[-1]
    eq = wallet.equity(price)
    pnl = eq - wallet.start
    closed = wallet.wins + wallet.losses
    hold = (price / first_price - 1) * 100
    lines = [
        "# Paper-trading bot: latest results",
        "",
        "**Fake money only. Not financial advice.**",
        "",
        f"| | |", "|---|---|",
        f"| Running since | {state['started']} UTC |",
        f"| Last update | {ts(last_t)} UTC |",
        f"| BTC price | {money(price)} ({source}) |",
        f"| Holding | {'BTC' if wallet.btc > 0 else 'cash'} |",
        f"| Starting balance | {money(wallet.start)} |",
        f"| Value now | {money(eq)} |",
        f"| Profit / loss | {money(pnl)} ({pnl / wallet.start * 100:+.2f}%) |",
        f"| Trades | {wallet.trades} (fees paid {money(wallet.fees_paid)}) |",
        f"| Round trips | {closed} ({wallet.wins} won, {wallet.losses} lost) |",
        f"| Just holding BTC instead | {hold:+.2f}% |",
        "",
        "Every trade: [cloud_trades.csv](cloud_trades.csv). P&L every minute: [cloud_equity.csv](cloud_equity.csv).",
    ]
    with open(os.path.join(args.logs, "SUMMARY.md"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


def main():
    p = argparse.ArgumentParser(description="Paper-trading bot (fake money only). Not financial advice.")
    p.add_argument("--backtest", action="store_true", help="replay the last ~1000 minutes instead of waiting for live prices")
    p.add_argument("--cloud", action="store_true", help="one catch-up run that remembers its wallet between runs (for scheduled cloud use)")
    p.add_argument("--balance", type=float, default=DEFAULT_BALANCE, help="fake starting balance in USD (default 1000)")
    p.add_argument("--fee", type=float, default=FEE_RATE, help="fee per trade as a fraction (default 0.001 = 0.1%%)")
    p.add_argument("--fast", type=int, default=FAST, help="fast moving average length in minutes (default 9)")
    p.add_argument("--slow", type=int, default=SLOW, help="slow moving average length in minutes (default 21)")
    p.add_argument("--source", choices=[s[0] for s in SOURCES], help="preferred price source")
    p.add_argument("--logs", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs"),
                   help="folder for the CSV logs")
    args = p.parse_args()
    if not 1 < args.fast < args.slow:
        p.error("--fast must be bigger than 1 and smaller than --slow")
    print("PAPER TRADING ONLY: fake money, no real orders. Not financial advice.\n")
    try:
        run_cloud(args) if args.cloud else run_backtest(args) if args.backtest else run_live(args)
    except RuntimeError as e:
        print(e)
        sys.exit(1)


if __name__ == "__main__":
    main()
