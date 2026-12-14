"""
Live adapter, DRY RUN ONLY (added 14 Dec 2026).

It follows the fake-money strategies listed in live_plan.json and writes the
real orders it WOULD place to logs/live_orders.csv, with the safety limits from
the go-live checklist. It places no orders, holds no API keys and talks to no
exchange or broker. Its pretend balance is kept in logs/live_dryrun.json.

Real trading is not built. Even with mode "live" in live_plan.json or
LIVE_TRADING=on, this file only logs; sending real orders needs new code that
is only written after Angelos explicitly says go.

Safety limits (live_plan.json "limits"):
- budget: the whole real account (trial $100), never more
- max per trade, max trades per day (sells to close a position always allowed)
- daily loss limit: no new buys for the rest of that UTC day
- total loss limit: kill switch, sells everything and stops for good
- stop-loss % on day-trade positions (long-term ones ride out dips)
"""
import csv
import json
import os
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
PLAN_PATH = os.path.join(HERE, "live_plan.json")
FIELDS = ["time_utc", "mode", "venue", "asset", "symbol", "side", "usd", "qty", "est_price",
          "est_fee_usd", "strategy", "reason", "status"]
PAPER_START = 1000.0  # every fake wallet starts with $1,000


def _ts(t):
    return datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%d %H:%M")


def load_plan(path=PLAN_PATH):
    with open(path) as f:
        return json.load(f)


def _load_state(path, budget):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {"cash": budget, "positions": {}, "day": None, "trades_today": 0,
            "day_start_equity": budget, "halted": None, "halted_day": None}


def _equity(st, prices):
    return st["cash"] + sum(p["qty"] * prices.get(a, p["entry"]) for a, p in st["positions"].items())


class Adapter:
    def __init__(self, plan, logs, now=None):
        self.plan, self.logs = plan, logs
        self.lim = plan["limits"]
        self.now = now or time.time()
        self.state_path = os.path.join(logs, "live_dryrun.json")
        self.orders_path = os.path.join(logs, "live_orders.csv")
        self.st = _load_state(self.state_path, plan["budget_usd"])
        self.mode = "DRY RUN"
        if plan.get("mode") != "dry_run" or os.environ.get("LIVE_TRADING") == "on":
            print("Live adapter: real trading is not built, still logging only (DRY RUN).")
        self.rows = []

    def _log(self, f, side, usd, qty, price, reason, status):
        venue = self.plan["venues"][f["venue"]]
        self.rows.append([_ts(self.now), self.mode, f["venue"], f["asset"], f["symbol"], side,
                          f"{usd:.2f}", f"{qty:.8f}", f"{price:.4f}", f"{usd * venue['fee']:.4f}",
                          f["strategy"], reason, status])

    def _buy(self, f, usd, price, reason):
        st, lim = self.st, self.lim
        if st["halted"]:
            return self._log(f, "BUY", usd, 0, price, reason, f"BLOCKED: {st['halted']}")
        if st["halted_day"] == st["day"]:
            return self._log(f, "BUY", usd, 0, price, reason, "BLOCKED: daily loss limit hit")
        if st["trades_today"] >= lim["max_trades_per_day"]:
            return self._log(f, "BUY", usd, 0, price, reason, "BLOCKED: max trades per day")
        held = st["positions"].get(f["asset"])
        room = f["allocation_usd"] - (held["cost"] if held else 0)
        usd = min(usd, lim["max_per_trade_usd"], st["cash"], room)
        if usd < 1:
            return self._log(f, "BUY", 0, 0, price, reason, "SKIPPED: no budget left for this asset")
        fee = usd * self.plan["venues"][f["venue"]]["fee"]
        qty = (usd - fee) / price
        st["cash"] -= usd
        if held:
            held["entry"] = (held["cost"] + usd) / (held["qty"] + qty)
            held["qty"] += qty
            held["cost"] += usd
        else:
            st["positions"][f["asset"]] = {"qty": qty, "cost": usd, "entry": price, "strategy": f["strategy"]}
        st["trades_today"] += 1
        self._log(f, "BUY", usd, qty, price, reason, "WOULD PLACE (market order)")

    def _sell(self, f, price, reason, fraction=1.0):
        st = self.st
        held = st["positions"].get(f["asset"])
        if not held:
            return
        qty = held["qty"] * min(fraction, 1.0)
        gross = qty * price
        fee = gross * self.plan["venues"][f["venue"]]["fee"]
        st["cash"] += gross - fee
        if fraction >= 0.999:
            del st["positions"][f["asset"]]
        else:
            held["qty"] -= qty
            held["cost"] *= 1 - fraction
        st["trades_today"] += 1
        self._log(f, "SELL", gross, qty, price, reason, "WOULD PLACE (market order)")

    def run(self, events, prices):
        st, lim, follow = self.st, self.lim, self.plan["follow"]
        day = int(self.now // 86400)
        if st["day"] != day:
            st.update(day=day, trades_today=0, day_start_equity=_equity(st, prices))
        by_asset = {f["asset"]: f for f in follow}
        # 1. kill switch and daily loss limit
        eq = _equity(st, prices)
        if not st["halted"] and eq - self.plan["budget_usd"] <= -lim["max_total_loss_usd"]:
            st["halted"] = f"total loss limit hit (${eq - self.plan['budget_usd']:.2f})"
            for a in list(st["positions"]):
                if a in by_asset:
                    self._sell(by_asset[a], prices.get(a, st["positions"][a]["entry"]), "kill switch")
        if st["halted_day"] != day and eq - st["day_start_equity"] <= -lim["max_daily_loss_usd"]:
            st["halted_day"] = day
        # 2. stop-loss on day-trade positions
        for a, pos in list(st["positions"].items()):
            f = by_asset.get(a)
            if f and f["style"] == "day trade" and a in prices \
                    and prices[a] <= pos["entry"] * (1 - lim["stop_loss_pct"] / 100):
                self._sell(f, prices[a], f"{lim['stop_loss_pct']}% stop-loss")
        # 3. copy the strategies' own signals
        for ev in sorted(events, key=lambda e: e["time"]):
            f = by_asset.get(ev["coin"])
            if not f or ev["key"] != f["strategy"]:
                continue
            scale = f["allocation_usd"] / PAPER_START
            if ev["action"] == "BUY":
                usd = ev["usd"] * scale if ev.get("partial") else f["allocation_usd"]
                self._buy(f, usd, ev["price"], "strategy signal")
            elif ev["action"] == "SELL":
                held = st["positions"].get(f["asset"])
                if held and ev.get("partial"):
                    frac = ev["usd"] * scale / max(held["qty"] * ev["price"], 1e-9)
                    self._sell(f, ev["price"], "strategy signal (partial)", frac)
                else:
                    self._sell(f, ev["price"], "strategy signal")
        self._save(prices)

    def _save(self, prices):
        os.makedirs(self.logs, exist_ok=True)
        self.st["equity"] = round(_equity(self.st, prices), 4)
        self.st["updated"] = _ts(self.now)
        with open(self.state_path, "w") as f:
            json.dump(self.st, f, indent=2)
        if self.rows:
            new = not os.path.exists(self.orders_path)
            with open(self.orders_path, "a", newline="") as f:
                w = csv.writer(f)
                if new:
                    w.writerow(FIELDS)
                w.writerows(self.rows)
            for r in self.rows:
                print("Live adapter (dry run): " + " ".join(r[2:7]) + f" @ {r[8]} -> {r[12]}")


def process(events, prices, logs, now=None):
    a = Adapter(load_plan(), logs, now)
    a.run(events, prices)
    return a
