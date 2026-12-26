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
    python3 paper_bot.py --compare       # backtest all strategies side by side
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


def _binance(host, limit, coin):
    url = f"https://{host}/api/v3/klines?symbol={coin}USDT&interval=1m&limit={limit + 1}"
    rows = _get_json(url)
    # row = [open_time_ms, open, high, low, close, volume, close_time_ms, ...]
    candles = [(int(r[0]) // 1000, float(r[4])) for r in rows]
    return candles[:-1]  # the last candle is still forming, drop it


def from_binance(limit, coin="BTC"):
    return _binance("api.binance.com", limit, coin)


def from_binance_data(limit, coin="BTC"):
    return _binance("data-api.binance.vision", limit, coin)


def from_coinbase(limit, coin="BTC"):
    limit = min(limit, 299)
    url = f"https://api.exchange.coinbase.com/products/{coin}-USD/candles?granularity=60"
    rows = _get_json(url)
    # row = [time, low, high, open, close, volume], newest first
    candles = sorted((int(r[0]), float(r[4])) for r in rows)
    return candles[:-1][-limit:]


def from_kraken(limit, coin="BTC"):
    pair = "XBT" if coin == "BTC" else coin
    url = f"https://api.kraken.com/0/public/OHLC?pair={pair}USD&interval=1"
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


def get_candles(limit, preferred=None, coin="BTC"):
    """Return (source_name, candles). Tries each source until one works."""
    order = SOURCES
    if preferred:
        order = [s for s in SOURCES if s[0] == preferred] + [s for s in SOURCES if s[0] != preferred]
    errors = []
    for name, fn in order:
        try:
            candles = fn(limit, coin)
            if len(candles) >= 2:
                return name, candles
            errors.append(f"{name}: not enough data")
        except Exception as e:  # network error, blocked in your country, etc.
            errors.append(f"{name}: {e}")
    raise RuntimeError(f"Could not get {coin} prices from any source:\n  " + "\n  ".join(errors))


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

    def buy_usd(self, amount, price):
        """Buy for a fixed dollar amount (used by DCA)."""
        amount = min(amount, self.cash)
        fee = amount * self.fee_rate
        qty = (amount - fee) / price
        self.cash -= amount
        self.btc += qty
        self.entry_cost += amount
        self.fees_paid += fee
        self.trades += 1
        return qty, fee, None

    def sell_qty(self, qty, price):
        """Sell part of the coins (used by rebalancing). Counts as a win or loss
        against the matching share of what the position cost."""
        qty = min(qty, self.btc)
        if qty >= self.btc:
            return self.sell_all(price)
        cost_share = self.entry_cost * qty / self.btc
        gross = qty * price
        fee = gross * self.fee_rate
        self.btc -= qty
        self.cash += gross - fee
        self.entry_cost -= cost_share
        self.fees_paid += fee
        self.trades += 1
        profit = gross - fee - cost_share
        if profit > 0:
            self.wins += 1
        else:
            self.losses += 1
        return qty, fee, profit

    def sell_all(self, price):
        gross = self.btc * price
        fee = gross * self.fee_rate
        qty = self.btc
        self.cash, self.btc = self.cash + gross - fee, 0.0  # += : a wallet may hold cash too (DCA, 50/50)
        self.fees_paid += fee
        self.trades += 1
        profit = gross - fee - self.entry_cost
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
# Cloud mode: for running on a schedule (GitHub Actions every 30 minutes).
# It tests every strategy in strategies.py side by side, each with its own fake
# wallet. Each run picks up where the last one stopped (logs/state.json) and
# processes every 1-minute candle it hasn't seen yet, so the results are the
# same as checking every single minute.
# ---------------------------------------------------------------------------
from strategies import STRATEGIES, FEE_OVERRIDE, NOT_FOR_CRYPTO, RETIRED  # noqa: E402

WALLET_FIELDS = ["start", "cash", "btc", "fee_rate", "fees_paid", "trades",
                 "wins", "losses", "entry_cost"]
CLOUD_TRADE_FIELDS = ["time_utc", "action", "price", "btc_amount", "fee_usd",
                      "trade_profit_usd", "cash_usd", "btc_held", "equity_usd",
                      "total_pnl_usd", "total_pnl_pct"]
CLOUD_EQUITY_FIELDS = ["time_utc", "price", "position", "equity_usd", "total_pnl_usd", "total_pnl_pct"]
EQUITY_EVERY = 300  # write a P&L row every 5 minutes (and on every trade)


def _append_csv(path, fields, row):
    new = not os.path.exists(path)
    with open(path, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(fields)
        w.writerow(row)


def cloud_step(key, wallet, track, closes, t, folder, hourly=None, mood=None):
    """Run one strategy on one new candle. track holds peak value and worst drawdown,
    plus the entry price and best price since entry for strategies with stops."""
    price = closes[-1]
    spec = STRATEGIES[key]
    if len(spec) > 3:
        holding = wallet.btc > 0
        if holding:
            track["pos_peak"] = max(track.get("pos_peak", price), price)
        ctx = {"hourly": (hourly or []) + [price], "holding": holding, "t": t,
               "entry": track.get("entry_price", price), "peak": track.get("pos_peak", price),
               "cash": wallet.cash, "start": wallet.start, "market": mood or {},
               "coin": wallet.btc, "price": price, "trades": wallet.trades,
               "mem": track.setdefault("mem", {})}
        sig = spec[1](closes, ctx)
    else:
        sig = spec[1](closes)
    action = None
    if isinstance(sig, tuple) and sig[0] == "BUY_USD" and wallet.cash > 0:
        qty, fee, profit = wallet.buy_usd(sig[1], price)
        action = "BUY"
    elif isinstance(sig, tuple) and sig[0] == "SELL_COIN" and wallet.btc > 0:
        qty, fee, profit = wallet.sell_qty(sig[1], price)
        action = "SELL"
        if wallet.btc <= 0:
            track.pop("entry_price", None)
            track.pop("pos_peak", None)
    elif sig == "BUY" and wallet.cash > 0:
        qty, fee, profit = wallet.buy_all(price)
        action = "BUY"
        track["entry_price"], track["pos_peak"] = price, price
    elif sig == "SELL" and wallet.btc > 0:
        qty, fee, profit = wallet.sell_all(price)
        action = "SELL"
        track.pop("entry_price", None)
        track.pop("pos_peak", None)
    eq = wallet.equity(price)
    pnl = eq - wallet.start
    pct = pnl / wallet.start * 100
    track["peak"] = max(track.get("peak", wallet.start), eq)
    track["max_dd"] = min(track.get("max_dd", 0.0), (eq / track["peak"] - 1) * 100)
    if action:
        _append_csv(os.path.join(folder, f"trades_{key}.csv"), CLOUD_TRADE_FIELDS,
                    [ts(t), action, f"{price:.2f}", f"{qty:.8f}", f"{fee:.4f}",
                     "" if profit is None else f"{profit:.4f}", f"{wallet.cash:.4f}",
                     f"{wallet.btc:.8f}", f"{eq:.4f}", f"{pnl:.4f}", f"{pct:.4f}"])
    if action or t % EQUITY_EVERY == 0:
        _append_csv(os.path.join(folder, f"equity_{key}.csv"), CLOUD_EQUITY_FIELDS,
                    [ts(t), f"{price:.2f}", "BTC" if wallet.btc > 0 else "cash",
                     f"{eq:.4f}", f"{pnl:.4f}", f"{pct:.4f}"])
    if action:
        ev = {"key": key, "action": action, "price": price, "profit": profit, "time": t}
        if isinstance(sig, tuple):  # a partial buy or sell: how much of the fake $1,000
            ev["usd"] = sig[1] if sig[0] == "BUY_USD" else sig[1] * price
            ev["partial"] = True
        return ev
    return None


def ranking_rows(wallets, tracks, price):
    rows = []
    for key, w in wallets.items():
        eq = w.equity(price)
        closed = w.wins + w.losses
        sp = tracks[key].get("start_price")
        rows.append({
            "hold_pct": ((price / sp) * (1 - w.fee_rate) - 1) * 100 if sp else 0.0,
            "since": tracks[key].get("started", ""),
            "key": key, "name": STRATEGIES[key][0], "value": eq,
            "pnl": eq - w.start, "pct": (eq / w.start - 1) * 100, "trades": w.trades,
            "win": f"{w.wins / closed * 100:.0f}% of {closed}" if closed else "-",
            "dd": tracks[key].get("max_dd", 0.0), "fees": w.fees_paid,
            "holding": "BTC" if w.btc > 0 else "cash"})
    return sorted(rows, key=lambda r: -r["value"])


def retire_frozen(coin, cs, price, t, folder):
    """Retired wallets stop trading. The first time, any coins they still hold are
    sold at the current price (with their fee) and logged, so their final value is
    fixed cash and pruning a loser never looks like a gain. Returns (wallets, tracks)
    for the reports and the daily total."""
    wallets, tracks = {}, {}
    for key, saved in cs["strategies"].items():
        if key not in STRATEGIES:
            continue
        w = PaperWallet(saved["wallet"].get("start", DEFAULT_BALANCE), saved["wallet"].get("fee_rate", FEE_RATE))
        for f in WALLET_FIELDS:
            if f in saved["wallet"]:
                setattr(w, f, saved["wallet"][f])
        tr = saved.setdefault("track", {})
        if "retired_at" not in tr:
            if w.btc > 0:
                qty, fee, profit = w.sell_all(price)
                eq = w.equity(price)
                _append_csv(os.path.join(folder, f"trades_{key}.csv"), CLOUD_TRADE_FIELDS,
                            [ts(t), "SELL", f"{price:.2f}", f"{qty:.8f}", f"{fee:.4f}", f"{profit:.4f}",
                             f"{w.cash:.4f}", "0.00000000", f"{eq:.4f}", f"{eq - w.start:.4f}",
                             f"{(eq / w.start - 1) * 100:.4f}"])
                saved["wallet"] = {f: getattr(w, f) for f in WALLET_FIELDS}
            tr["retired_at"] = ts(t)
        wallets[key], tracks[key] = w, tr
    return wallets, tracks


COINS = ["BTC", "ETH", "SOL", "XRP"]


def new_round(cs, t):  # noqa: ARG001
    """Only alert on trades from the last hour, so a long catch-up doesn't flood Telegram."""
    return t >= time.time() - 3600


def run_cloud(args):
    os.makedirs(args.logs, exist_ok=True)
    state_path = os.path.join(args.logs, "state.json")
    state = {}
    if os.path.exists(state_path):
        with open(state_path) as f:
            state = json.load(f)
    if state.get("version") != 3:
        state = {"version": 3, "started": ts(time.time()), "coins": {}}
    results, problems, events = {}, [], []
    try:
        import market
        mood = market.fetch()
    except Exception:
        mood = {}
    if any(v is not None for v in mood.values()):
        state["market"] = dict(mood, time=ts(time.time()))
        print(f"Market mood: {mood}")
    import stocks
    for coin in COINS + [a for a in stocks.ASSETS if a not in stocks.RETIRED_ASSETS]:
        other = coin in stocks.ASSETS
        keys = stocks.keys_for(coin) if other else [k for k in STRATEGIES if k not in NOT_FOR_CRYPTO | RETIRED]
        try:
            if other:
                candles = stocks.minute_candles(coin, 1000)
                source = stocks.LAST_SOURCE.get(coin, "?")
                if len(candles) < 2:
                    raise RuntimeError(f"{coin}: not enough prices")
            else:
                source, candles = get_candles(1000, args.source, coin)
        except Exception as e:
            problems.append(str(e))
            continue
        cs = state["coins"].get(coin)
        if not cs:
            cs = {"started": ts(time.time()), "first_price": candles[-1][1],
                  "last_t": candles[-1][0], "strategies": {}}
            print(f"{coin}: first run, every strategy gets a fake {money(args.balance)}.")
        folder = os.path.join(args.logs, coin)
        os.makedirs(folder, exist_ok=True)
        if "hourly" not in cs:
            try:
                if other:
                    cs["hourly"] = stocks.hourly_closes(coin, 200)
                else:
                    from channel_post import hourly_closes
                    cs["hourly"] = (hourly_closes(coin, 200) or [])[-200:]
            except Exception:
                cs["hourly"] = []
        wallets, tracks = {}, {}
        for key in keys:
            saved = cs["strategies"].get(key, {})
            if not saved:
                saved = {"track": {"started": ts(time.time()), "start_price": candles[-1][1]}}
                if key in ("ma_9_21", "ma_50_200", "rsi_dip", "breakout", "buy_hold") and cs.get("first_price") \
                    and not other:
                    saved = {}
                else:
                    print(f"{coin}: new strategy {key} starts now with a fake {money(args.balance)}.")
            saved.setdefault("track", {}).setdefault("started", cs.get("started", ts(time.time())))
            saved["track"].setdefault("start_price", cs.get("first_price", candles[-1][1]))
            w = PaperWallet(args.balance, stocks.ASSETS[coin][2] if other else FEE_OVERRIDE.get(key, args.fee))
            for k in WALLET_FIELDS:
                if k in saved.get("wallet", {}):
                    setattr(w, k, saved["wallet"][k])
            wallets[key], tracks[key] = w, saved.get("track", {})
        last_t, closes, new = cs["last_t"], [], 0
        for t, c in candles:
            closes.append(c)
            if t > last_t:
                for key in keys:
                    ev = cloud_step(key, wallets[key], tracks[key], closes, t, folder, cs["hourly"], mood)
                    if ev and new_round(cs, t):
                        events.append(dict(ev, coin=coin))
                last_t, new = t, new + 1
                if (t + 60) % 3600 == 0:  # an hour just finished
                    cs["hourly"] = (cs["hourly"] + [c])[-200:]
        print(f"{coin}: processed {new} new one-minute candles from {source}.")
        cs.update(last_t=last_t, source=source, last_price=closes[-1])
        frozen = {k: v for k, v in cs["strategies"].items() if k not in keys}  # retired: kept as they were
        fw, ft = retire_frozen(coin, {"strategies": frozen}, closes[-1], last_t, folder)
        cs["strategies"] = dict(frozen, **{k: {"wallet": {f: getattr(w, f) for f in WALLET_FIELDS},
                                               "track": tracks[k]} for k, w in wallets.items()})
        state["coins"][coin] = cs
        rows = ranking_rows(wallets, tracks, closes[-1])
        rows += [dict(r, retired=True) for r in ranking_rows(fw, ft, closes[-1])]
        results[coin] = (sorted(rows, key=lambda r: -r["value"]), cs)
    for coin in stocks.RETIRED_ASSETS:  # whole markets that stopped: final values still count
        cs = state["coins"].get(coin)
        if cs and cs.get("last_price"):
            fw, ft = retire_frozen(coin, cs, cs["last_price"], cs["last_t"], os.path.join(args.logs, coin))
            hold = [dict(r) for r in ranking_rows(fw, ft, cs["last_price"]) if r["key"] == "buy_hold"]
            rows = hold + [dict(r, retired=True) for r in ranking_rows(fw, ft, cs["last_price"]) if r["key"] != "buy_hold"]
            results[coin] = (sorted(rows, key=lambda r: -r["value"]), cs)
    write_summary(args, state, results, problems)
    try:  # dry run only: logs the real orders the bot WOULD place, places none
        import live_adapter
        live_adapter.process(events, {c: cs["last_price"] for c, (_, cs) in results.items()}, args.logs)
    except Exception as e:
        print(f"Live adapter (dry run) problem: {e}")
    import telegram_alerts
    if telegram_alerts.enabled():
        telegram_alerts.trade_alert(events)
        telegram_alerts.maybe_recap(state, results, args.logs)
    with open(state_path, "w") as f:
        json.dump(state, f, indent=2)
    if problems and not results:
        raise RuntimeError("\n".join(problems))


def _fmt_price(p):
    return money(p) if p >= 1 else f"${p:,.4f}"


def write_summary(args, state, results, problems):
    lines = [
        "# Paper-trading bot: strategy comparison",
        "",
        f"**Fake money only. Not financial advice.** Every strategy on every coin started with "
        f"{money(args.balance)} of fake money and pays a {args.fee * 100:.1f}% fee per trade.",
        "",
        f"Running since {state['started']} UTC.",
        "",
        "## Best strategy per coin",
        "",
        "| Coin | Price now | Best strategy | Its profit / loss | Buy and hold did | Last update (UTC) |",
        "|---|---|---|---|---|---|",
    ]
    overall = []
    for coin, (rows, cs) in results.items():
        hold = next(r for r in rows if r["key"] == "buy_hold")
        best = next((r for r in rows if r["key"] != "buy_hold" and not r.get("retired")), None)
        if best is not None:
            lines.append(f"| {coin} | {_fmt_price(cs['last_price'])} | {best['name']} | "
                         f"{money(best['pnl'])} ({best['pct']:+.2f}%) | {hold['pct']:+.2f}% | {ts(cs['last_t'])} |")
        for r in rows:
            overall.append(dict(r, coin=coin, vs=r["pct"] - r["hold_pct"]))
    lines += ["", "## Overall ranking (all coins, all strategies)", "",
              "| Rank | Coin | Strategy | Value now | Profit / loss | vs buy and hold | Trades | Win rate | Worst drop |",
              "|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(sorted(overall, key=lambda r: -r["value"]), 1):
        vs = "-" if r["key"] == "buy_hold" else f"{r['vs']:+.2f} pts"
        lines.append(f"| {i} | {r['coin']} | {r['name']}{' (retired)' if r.get('retired') else ''} | {money(r['value'])} | {money(r['pnl'])} "
                     f"({r['pct']:+.2f}%) | {vs} | {r['trades']} | {r['win']} | {r['dd']:.2f}% |")
    if problems:
        lines += ["", "**Price problems this run:** " + "; ".join(p.splitlines()[0] for p in problems)]
    lines += ["", "**How to read this:** *vs buy and hold* compares a strategy with simply buying that coin "
              "at the start and holding it. *Win rate* is the share of buy-then-sell round trips that made money. "
              "*Worst drop* is the biggest fall from a high point, the pain you would have sat through. "
              "A strategy is only worth it if it beats buy and hold after fees.", "",
              "## The strategies", ""]
    lines += [f"- **{STRATEGIES[k][0]}**: {STRATEGIES[k][2]}." for k in STRATEGIES]
    lines += ["", "Each coin has a folder here with `trades_<strategy>.csv` (every trade) "
              "and `equity_<strategy>.csv` (value every 5 minutes)."]
    with open(os.path.join(args.logs, "SUMMARY.md"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


def run_compare(args):
    """Backtest every strategy on the last ~1000 minutes, side by side."""
    source, candles = get_candles(1000, args.source, args.coin)
    print(f"Comparing strategies on {args.coin}, {len(candles)} one-minute candles from {source} "
          f"({ts(candles[0][0])} to {ts(candles[-1][0])} UTC)\n")
    import tempfile
    folder = tempfile.mkdtemp()
    wallets = {k: PaperWallet(args.balance, args.fee) for k in STRATEGIES}
    tracks = {k: {} for k in STRATEGIES}
    closes = []
    for t, c in candles:
        closes.append(c)
        for k in STRATEGIES:
            cloud_step(k, wallets[k], tracks[k], closes, t, folder)
    print(f"{'Strategy':32} {'Value':>11} {'P&L':>9} {'Trades':>7} {'Worst drop':>11}")
    for r in ranking_rows(wallets, tracks, closes[-1]):
        print(f"{r['name']:32} {money(r['value']):>11} {r['pct']:>+8.2f}% {r['trades']:>7} {r['dd']:>10.2f}%")
    print("\nNot financial advice. Past prices do not predict future results.")


def main():
    p = argparse.ArgumentParser(description="Paper-trading bot (fake money only). Not financial advice.")
    p.add_argument("--backtest", action="store_true", help="replay the last ~1000 minutes instead of waiting for live prices")
    p.add_argument("--cloud", action="store_true", help="one catch-up run of all strategies that remembers wallets between runs (for scheduled cloud use)")
    p.add_argument("--compare", action="store_true", help="backtest every strategy side by side on the last ~1000 minutes")
    p.add_argument("--coin", default="BTC", choices=["BTC", "ETH", "SOL", "XRP"], help="coin for --compare (default BTC)")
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
        run_cloud(args) if args.cloud else run_compare(args) if args.compare else run_backtest(args) if args.backtest else run_live(args)
    except RuntimeError as e:
        print(e)
        sys.exit(1)


if __name__ == "__main__":
    main()
