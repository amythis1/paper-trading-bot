#!/usr/bin/env python3
"""Period report from the cloud bot's logs (used for the twice-weekly summaries).
Usage: python3 report.py [logs_folder] [days]
Prints, for every coin and strategy: the change over the last N days and since the start."""
import csv, json, os, sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from strategies import STRATEGIES

logs = sys.argv[1] if len(sys.argv) > 1 else "logs"
days = float(sys.argv[2]) if len(sys.argv) > 2 else 7
FMT = "%Y-%m-%d %H:%M"
state = json.load(open(os.path.join(logs, "state.json")))


def read(path):
    return list(csv.DictReader(open(path))) if os.path.exists(path) else []


def period(eq, trades, start_value):
    if not eq:
        return None
    v0, v1 = start_value, float(eq[-1]["equity_usd"])
    peak, dd = v0, 0.0
    for r in eq:
        v = float(r["equity_usd"]); peak = max(peak, v); dd = min(dd, v / peak - 1)
    sells = [t for t in trades if t["action"] == "SELL"]
    wins = sum(1 for t in sells if float(t["trade_profit_usd"]) > 0)
    return {"pct": (v1 / v0 - 1) * 100, "trades": len(trades), "rt": len(sells), "wins": wins,
            "dd": dd * 100, "value": v1}


print(f"Bot running since {state['started']} UTC. Report covers the last {days:g} days and since the start.\n")
rows = []
for coin, cs in state["coins"].items():
    end = datetime.strptime(datetime.fromtimestamp(cs["last_t"], timezone.utc).strftime(FMT), FMT)
    cut = end - timedelta(days=days)
    for key in [k for k in STRATEGIES if k in cs["strategies"]]:
        eq = read(os.path.join(logs, coin, f"equity_{key}.csv"))
        tr = read(os.path.join(logs, coin, f"trades_{key}.csv"))
        before = [r for r in eq if datetime.strptime(r["time_utc"], FMT) <= cut]
        start_p = float(before[-1]["equity_usd"]) if before else cs["strategies"][key]["wallet"]["start"]
        recent = [r for r in eq if datetime.strptime(r["time_utc"], FMT) > cut]
        p = period(recent, [t for t in tr if datetime.strptime(t["time_utc"], FMT) > cut], start_p)
        a = period(eq, tr, cs["strategies"][key]["wallet"]["start"])
        if p and a:
            rows.append((coin, key, p, a))

hold = {(c): (p["pct"], a["pct"]) for c, k, p, a in rows if k == "buy_hold"}
print(f"{'Coin':7}{'Strategy':31}{'Period':>9}{'vs hold':>9}{'Trades':>7}{'Win rate':>10}{'Worst drop':>11}"
      f"{'Since start':>12}{'Value':>11}")
for c, k, p, a in sorted(rows, key=lambda r: -r[3]["value"]):
    vs = "" if k == "buy_hold" else f"{p['pct'] - hold.get(c, (0, 0))[0]:+.2f}"
    wr = f"{p['wins']}/{p['rt']}" if p["rt"] else "-"
    print(f"{c:7}{STRATEGIES[k][0]:31}{p['pct']:>+8.2f}%{vs:>9}{p['trades']:>7}{wr:>10}{p['dd']:>10.2f}%"
          f"{a['pct']:>+11.2f}%{a['value']:>11,.2f}")
