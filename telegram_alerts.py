"""
Optional Telegram messages for the cloud bot. Turned on only when the GitHub
secrets TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID exist. They only SEND messages
to you; nothing can be ordered or traded through them.

Settings (GitHub repository variables, all optional):
  TELEGRAM_ALERTS  "trades" (default): one message per 15-minute round that had trades
                   "off": no trade alerts, only the daily recap
  RECAP_TIME       time of the daily recap, e.g. "09:00" (default)
  RECAP_TZ         time zone for RECAP_TIME, e.g. "Europe/Berlin" (default)
"""
import csv
import json
import os
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

try:
    from zoneinfo import ZoneInfo
except ImportError:  # Python < 3.9
    ZoneInfo = None

from strategies import STRATEGIES

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
FMT = "%Y-%m-%d %H:%M"


def enabled():
    return bool(TOKEN and CHAT_ID)


def send(text):
    """Send one Telegram message. Never raises: an alert must not stop the bot."""
    if not enabled():
        return False
    data = urllib.parse.urlencode({"chat_id": CHAT_ID, "text": text[:4000],
                                   "disable_web_page_preview": "true"}).encode()
    try:
        req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data=data)
        with urllib.request.urlopen(req, timeout=15) as r:
            ok = json.loads(r.read().decode()).get("ok", False)
        print("Telegram message sent." if ok else "Telegram did not accept the message.")
        return ok
    except Exception as e:  # don't print the URL, it contains the token
        print(f"Telegram message failed: {type(e).__name__}")
        return False


def price(p):
    return f"${p:,.2f}" if p >= 1 else f"${p:,.4f}"


def trade_alert(events):
    """events: list of dicts with coin, key, action, price, profit, time."""
    if not events or os.environ.get("TELEGRAM_ALERTS", "trades").lower() == "off":
        return
    events = [e for e in events if e["key"] != "buy_hold"] or events
    lines = [f"🔔 New paper trades ({len(events)}). Fake money only."]
    for e in events[:25]:
        icon = "🟢 BUY " if e["action"] == "BUY" else "🔴 SELL"
        extra = "" if e["profit"] is None else f" ({'+' if e['profit'] >= 0 else '-'}${abs(e['profit']):.2f} on this trade)"
        lines.append(f"{icon} {e['coin']} · {STRATEGIES[e['key']][0]} at {price(e['price'])}{extra}")
    if len(events) > 25:
        lines.append(f"...and {len(events) - 25} more.")
    send("\n".join(lines))


def _change_24h(logs, coin, now_price, last_t):
    path = os.path.join(logs, coin, "equity_buy_hold.csv")
    if not os.path.exists(path):
        return None, ""
    rows = list(csv.DictReader(open(path)))
    if not rows:
        return None, ""
    cut = datetime.fromtimestamp(last_t, timezone.utc).replace(tzinfo=None) - timedelta(hours=24)
    older = [r for r in rows if datetime.strptime(r["time_utc"], FMT) <= cut]
    base = older[-1] if older else rows[0]
    label = "24h" if older else "since start"
    return (now_price / float(base["price"]) - 1) * 100, label


def maybe_recap(state, results, logs):
    """Send the daily recap once a day, at or after RECAP_TIME in RECAP_TZ."""
    if not enabled() or not results:
        return
    tz_name = os.environ.get("RECAP_TZ") or "Europe/Berlin"
    try:
        tz = ZoneInfo(tz_name) if ZoneInfo else timezone.utc
    except Exception:
        tz, tz_name = timezone.utc, "UTC"
    hh, mm = (os.environ.get("RECAP_TIME") or "09:00").split(":")
    now = datetime.now(tz)
    if (now.hour, now.minute) < (int(hh), int(mm)) or state.get("last_recap") == now.strftime("%Y-%m-%d"):
        return
    lines = [f"📊 Daily recap, {now.strftime('%a %d %b %H:%M')} ({tz_name})",
             f"Paper trading since {state['started']} UTC. Fake money only, not financial advice.", "",
             "Prices:"]
    overall = []
    for coin, (rows, cs) in results.items():
        ch, label = _change_24h(logs, coin, cs["last_price"], cs["last_t"])
        move = f" ({ch:+.2f}% {label})" if ch is not None else ""
        lines.append(f"• {coin} {price(cs['last_price'])}{move}")
        hold = next(r for r in rows if r["key"] == "buy_hold")
        for r in rows:
            overall.append(dict(r, coin=coin, vs=r["pct"] - hold["pct"]))
    overall.sort(key=lambda r: -r["value"])
    lines += ["", "Leaderboard (each started with $1,000):"]
    for i, r in enumerate(overall[:5], 1):
        lines.append(f"{i}. {r['coin']} · {r['name']}: ${r['value']:,.2f} ({r['pct']:+.2f}%)")
    w = overall[-1]
    lines.append(f"Last: {w['coin']} · {w['name']}: ${w['value']:,.2f} ({w['pct']:+.2f}%)")
    beat = [r for r in overall if r["key"] != "buy_hold" and r["vs"] > 0]
    lines += ["", f"Beating buy and hold after fees: {len(beat)} of {len(overall) - len(results)} strategies."]
    lines.append("Full table: https://github.com/amythis1/paper-trading-bot/blob/main/logs/SUMMARY.md")
    if send("\n".join(lines)):
        state["last_recap"] = now.strftime("%Y-%m-%d")
