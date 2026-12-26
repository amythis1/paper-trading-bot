"""
Optional Telegram messages for the cloud bot. Turned on only when the GitHub
secrets TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID exist. They only SEND messages
to you; nothing can be ordered or traded through them.

Settings (GitHub repository variables, all optional):
  TELEGRAM_ALERTS  "off" (default): no trade alerts, only the daily update
                   "trades": also one message per 15-minute round that had trades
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
# Optional public channel (e.g. "@dailycryptomoves") that gets the daily recap only.
CHANNEL_ID = os.environ.get("TELEGRAM_CHANNEL_ID", "").strip()
FMT = "%Y-%m-%d %H:%M"


def enabled():
    return bool(TOKEN and (CHAT_ID or CHANNEL_ID))


def send(text, chat_id=None):
    """Send one Telegram message. Never raises: an alert must not stop the bot."""
    chat_id = chat_id or CHAT_ID
    if not (TOKEN and chat_id):
        return False
    data = urllib.parse.urlencode({"chat_id": chat_id, "text": text[:4000],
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
    if not CHAT_ID or not events or (os.environ.get("TELEGRAM_ALERTS") or "off").lower() != "trades":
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
    # RECAP_NOW=1 (manual run option) posts one recap right away, without
    # counting as the day's scheduled recap. A marker file stops repeats.
    marker = "/tmp/paper_bot_recap_now_done"
    forced = os.environ.get("RECAP_NOW") == "1" and not os.path.exists(marker)
    if forced:
        open(marker, "w").close()
    elif (now.hour, now.minute) < (int(hh), int(mm)) or state.get("last_recap") == now.strftime("%Y-%m-%d"):
        return
    prices, overall = [], []
    for coin, (rows, cs) in results.items():
        ch, label = _change_24h(logs, coin, cs["last_price"], cs["last_t"])
        move = f" ({ch:+.2f}% {label})" if ch is not None else ""
        prices.append(f"• {coin} {price(cs['last_price'])}{move}")
        hold = next(r for r in rows if r["key"] == "buy_hold")
        for r in rows:
            overall.append(dict(r, coin=coin, vs=r["pct"] - r.get("hold_pct", hold["pct"])))
    overall.sort(key=lambda r: -r["value"])
    board = [f"{i}. {r['coin']} · {r['name']}: ${r['value']:,.2f} ({r['pct']:+.2f}%)"
             for i, r in enumerate(overall[:5], 1)]
    w = overall[-1]
    beat = [r for r in overall if r["key"] != "buy_hold" and r["vs"] > 0]
    beat_line = f"Beating buy and hold after fees: {len(beat)} of {len(overall) - len(results)} strategies."
    link = "Full table: https://github.com/amythis1/paper-trading-bot/blob/main/logs/SUMMARY.md"
    day = now.strftime("%a %d %b")

    sent = False
    if CHAT_ID and not forced:
        strat = [r for r in overall if r["key"] != "buy_hold"]
        holds = [r for r in overall if r["key"] == "buy_hold"]
        total = sum(r["value"] for r in strat)
        start_total = 1000.0 * len(strat)
        prev = state.get("last_recap_total") if state.get("last_recap_n") == len(strat) else None
        day_ch = total - prev if prev else None
        verdict = "🟢 WE ARE UP" if total >= start_total else "🔴 WE ARE DOWN"
        best, worst = strat[0], strat[-1]
        strat_avg = (total / start_total - 1) * 100
        hold_avg = sum(r.get("hold_pct", 0.0) for r in strat) / len(strat)  # holding over each one's own period
        headline = [
            f"{verdict} {'+' if total >= start_total else '-'}${abs(total - start_total):,.2f} "
            f"({strat_avg:+.2f}%) on the fake money in total.",
            (f"Since yesterday: {'+' if day_ch >= 0 else '-'}${abs(day_ch):,.2f}."
             if day_ch is not None else ("This is the first daily update, so no change since yesterday yet."
                                         if state.get("last_recap_total") is None else
                                         "Since yesterday: not comparable today (the set of wallets changed).")),
            f"Best: {best['coin']} {best['name']} {best['pct']:+.2f}%. Worst: {worst['coin']} {worst['name']} {worst['pct']:+.2f}%.",
            f"Simply holding the coins did {hold_avg:+.2f}% on average, so the strategies are "
            f"{'LEVEL WITH' if abs(strat_avg - hold_avg) < 0.01 else 'BEATING' if strat_avg > hold_avg else 'LOSING TO'} plain holding.",
            f"({len(strat)} strategy wallets, each started with $1,000 of fake money; "
            f"{sum(1 for r in strat if r.get('retired'))} of them are retired losers, kept at their final value.)",
        ]
        state["last_recap_total"], state["last_recap_n"] = round(total, 2), len(strat)
        mine = ([f"📊 Your daily paper-money update, {day} {now.strftime('%H:%M')} ({tz_name})", ""] + headline +
                ["", f"Running since {state['started']} UTC. Fake money only, not financial advice.", "",
                 "Prices:"] + prices + ["", "Leaderboard (each started with $1,000):"] + board +
                [f"Last: {w['coin']} · {w['name']}: ${w['value']:,.2f} ({w['pct']:+.2f}%)", "", beat_line, link])
        sent = send("\n".join(mine)) or sent
    ok = False
    if CHANNEL_ID:
        try:  # chart image + market overview; falls back to the plain text below
            import channel_post
            ok = channel_post.post(TOKEN, CHANNEL_ID, [f"{r['coin']} · {r['name']}: ${r['value']:,.2f} ({r['pct']:+.2f}%)"
                                                      for r in overall[:3]], now)
        except Exception as e:
            print(f"Channel post failed: {type(e).__name__}")
        sent = sent or bool(ok)
    if CHANNEL_ID and not ok:
        public = ([f"📈 Daily Crypto Moves · {day}", ""] + prices +
                  ["", "⚠️ Not financial advice."])
        sent = send("\n".join(public), CHANNEL_ID) or sent
    if sent and not forced:
        state["last_recap"] = now.strftime("%Y-%m-%d")


if __name__ == "__main__":
    # `python telegram_alerts.py` sends one test message, to check the setup.
    if not enabled():
        print("Telegram is not set up: TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID secrets are missing.")
    else:
        msg = ("✅ Your paper-trading bot is connected to Telegram.\n"
               "You'll get a message when strategies trade, and a daily recap. "
               "Fake money only, not financial advice.")
        if CHAT_ID and not send(msg):
            raise SystemExit("Telegram test message failed: check the token, the chat id, "
                             "and that you pressed Start in your bot's chat.")
        if CHANNEL_ID:
            print("Channel is set too; it will get the daily recap.")
