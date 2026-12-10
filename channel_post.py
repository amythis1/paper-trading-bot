"""
Daily market post for the public Telegram channel: a chart image plus a short
market overview with what common indicators currently show for each coin.

The indicator lines describe what the numbers show (trend, RSI). They are not
personal buy/sell advice, and every post says so.
"""
import io
import json
import os
import urllib.request
import uuid
from datetime import datetime

COINS = ["BTC", "ETH", "SOL", "XRP", "BNB", "DOGE", "ADA"]
CHANNEL_HANDLE = os.environ.get("TELEGRAM_CHANNEL_ID", "@dailycryptomoves")
USER_AGENT = "paper-trading-bot/1.0"

# colours (dark card)
BG, PANEL = "#191919", "#232323"
TEXT, MUTED, GRID = "#efefef", "#9c9c9c", "#383838"
UP, DOWN, LINE = "#0aac23", "#e5484d", "#9c9c9c"


# ---------------------------------------------------------------- prices
def _get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode())


def hourly_closes(coin, hours=169):
    """Last `hours` finished 1-hour closes, oldest first. Tries several free sources."""
    tries = [
        lambda: [float(r[4]) for r in _get_json(
            f"https://data-api.binance.vision/api/v3/klines?symbol={coin}USDT&interval=1h&limit={hours + 1}")][:-1],
        lambda: [float(r[4]) for r in _get_json(
            f"https://api.binance.com/api/v3/klines?symbol={coin}USDT&interval=1h&limit={hours + 1}")][:-1],
        lambda: [float(r[4]) for r in sorted(_get_json(
            f"https://api.exchange.coinbase.com/products/{coin}-USD/candles?granularity=3600"))][:-1][-hours:],
    ]
    for t in tries:
        try:
            c = t()
            if len(c) >= 48:
                return c
        except Exception:
            pass
    return None


# ---------------------------------------------------------------- indicators
def sma(v, n):
    n = min(n, len(v))
    return sum(v[-n:]) / n


def rsi(v, n=14):
    ch = [v[i] - v[i - 1] for i in range(len(v) - n, len(v))]
    g = sum(c for c in ch if c > 0)
    l_ = -sum(c for c in ch if c < 0)
    return 100.0 if l_ == 0 else 100 - 100 / (1 + g / l_)


def analyse(coin, closes):
    p = closes[-1]
    d24 = (p / closes[-25] - 1) * 100
    d7 = (p / closes[0] - 1) * 100
    s24, s7 = sma(closes, 24), sma(closes, 168)
    r = rsi(closes)
    if r < 30:
        sig, icon = "Oversold (RSI {:.0f}), bounce watch".format(r), "🟡"
    elif r > 70:
        sig, icon = "Overbought (RSI {:.0f}), pullback risk".format(r), "🟠"
    elif p > s24 > s7:
        sig, icon = "Uptrend (RSI {:.0f})".format(r), "🟢"
    elif p < s24 < s7:
        sig, icon = "Downtrend (RSI {:.0f})".format(r), "🔴"
    else:
        sig, icon = "Sideways (RSI {:.0f})".format(r), "⚪"
    return {"coin": coin, "price": p, "d24": d24, "d7": d7, "rsi": r,
            "signal": sig, "icon": icon, "closes": closes}


def fmt_price(p):
    if p >= 1000:
        return f"${p:,.0f}"
    if p >= 1:
        return f"${p:,.2f}"
    return f"${p:,.4f}"


# ---------------------------------------------------------------- image
def render_card(rows, when, sample=False):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    n = len(rows)
    fig = plt.figure(figsize=(10.8, 2.6 + 1.05 * n), dpi=100, facecolor=BG)
    H = 2.6 + 1.05 * n

    def y(px):  # inches from top -> figure fraction
        return 1 - px / H

    fig.text(0.05, y(0.62), "Daily Crypto Moves", color=TEXT, fontsize=30, fontweight="bold", va="center")
    sub = when.strftime("%A %d %B %Y") + ("   ·   SAMPLE, illustrative prices" if sample else "")
    fig.text(0.05, y(1.12), sub, color=MUTED, fontsize=15, va="center")
    for x, label in ((0.05, "Coin"), (0.36, "Last 7 days"), (0.67, "24h"), (0.82, "7d")):
        fig.text(x, y(1.7), label, color=MUTED, fontsize=13, va="center")

    for i, r in enumerate(rows):
        top = 2.0 + 1.05 * i
        mid = top + 0.5
        fig.patches.append(plt.Rectangle((0.03, y(top + 0.95)), 0.94, 0.9 / H, transform=fig.transFigure,
                                         facecolor=PANEL, edgecolor="none", zorder=-5))
        fig.text(0.05, y(mid - 0.15), r["coin"], color=TEXT, fontsize=20, fontweight="bold", va="center")
        fig.text(0.05, y(mid + 0.25), fmt_price(r["price"]), color=MUTED, fontsize=14, va="center")
        ax = fig.add_axes([0.36, y(top + 0.82), 0.26, 0.64 / H], zorder=5)
        c = r["closes"]
        ax.plot(range(len(c)), c, color=LINE, linewidth=2)
        ax.plot([len(c) - 1], [c[-1]], marker="o", markersize=7,
                color=UP if r["d7"] >= 0 else DOWN, markeredgecolor=PANEL, markeredgewidth=2)
        ax.axis("off")
        ax.patch.set_alpha(0)
        for x, val in ((0.67, r["d24"]), (0.82, r["d7"])):
            col = UP if val >= 0 else DOWN
            fig.text(x, y(mid), ("▲ " if val >= 0 else "▼ ") , color=col, fontsize=14, va="center")
            fig.text(x + 0.025, y(mid), f"{val:+.1f}%", color=TEXT, fontsize=17, fontweight="bold", va="center")

    fig.text(0.05, y(H - 0.35), f"{CHANNEL_HANDLE}   ·   Not financial advice", color=MUTED, fontsize=12, va="center")
    buf = io.BytesIO()
    fig.savefig(buf, format="png", facecolor=BG)
    plt.close(fig)
    return buf.getvalue()


# ---------------------------------------------------------------- text
def caption(rows, leaderboard, when):
    up = sum(1 for r in rows if r["d24"] >= 0)
    best = max(rows, key=lambda r: r["d24"])
    worst = min(rows, key=lambda r: r["d24"])
    mood = "🟢 Green day" if up > len(rows) / 2 else "🔴 Red day" if up < len(rows) / 2 else "⚪ Mixed day"
    lines = [f"📈 Daily Crypto Moves · {when.strftime('%a %d %b')}", "",
             f"{mood}: {up} of {len(rows)} coins up in 24h.",
             (f"🚀 Top mover: {best['coin']} {best['d24']:+.1f}%" if best["d24"] >= 0
              else f"🛡️ Held up best: {best['coin']} {best['d24']:+.1f}%")
             + f"   📉 Weakest: {worst['coin']} {worst['d24']:+.1f}%", "",
             ]
    mood = _market_line()
    if mood:
        lines += [mood, ""]
    lines += ["What the indicators show (1-hour charts):"]
    for r in rows:
        lines.append(f"{r['icon']} {r['coin']} {fmt_price(r['price'])} ({r['d24']:+.1f}%): {r['signal']}")
    lines += ["", "⚠️ Indicators describe the market, they are not buy or sell advice. Not financial advice."]
    text = "\n".join(lines)
    return text if len(text) <= 1024 else text[:1020] + "..."


def _market_line():
    """Fear & Greed and total market change, saved by the bot's last round."""
    try:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "state.json")
        m = json.load(open(path)).get("market") or {}
    except Exception:
        return ""
    parts = []
    if m.get("fear_greed") is not None:
        fg = m["fear_greed"]
        face = "😱" if fg <= 25 else "😟" if fg < 45 else "😐" if fg <= 55 else "🙂" if fg < 75 else "🤑"
        parts.append(f"{face} Market mood: {m.get('fear_greed_label') or ''} ({fg}/100)")
    if m.get("mcap_24h") is not None:
        parts.append(f"total crypto market {m['mcap_24h']:+.1f}% in 24h")
    return " · ".join(parts)


# ---------------------------------------------------------------- send
def send_photo(token, chat_id, png, text):
    boundary = uuid.uuid4().hex
    parts = []
    for name, val in (("chat_id", chat_id), ("caption", text)):
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{val}\r\n'.encode())
    parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="photo"; filename="moves.png"\r\n'
                 f'Content-Type: image/png\r\n\r\n'.encode() + png + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    req = urllib.request.Request(f"https://api.telegram.org/bot{token}/sendPhoto", data=b"".join(parts),
                                 headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            res = json.loads(r.read().decode())
        return res["result"]["message_id"] if res.get("ok") else False
    except Exception as e:
        print(f"Telegram photo failed: {type(e).__name__}")
        return False


POLLS = [
    ("Where will Bitcoin be 24 hours from now? 🤔", ["📈 Higher", "📉 Lower", "➡️ About the same"]),
    ("Which coin are you watching most this week? 👀", ["BTC", "ETH", "SOL", "XRP", "Another one"]),
    ("How do you trade crypto? 💬", ["Long-term holding", "Day trading", "Just learning", "Not trading yet"]),
    ("Bitcoin today feels... 🌡️", ["🐂 Bullish", "🐻 Bearish", "😐 Unsure"]),
]


def send_poll(token, chat_id, when):
    """One question a day for followers, rotating through POLLS."""
    q, options = POLLS[when.toordinal() % len(POLLS)]
    data = json.dumps({"chat_id": chat_id, "question": q, "is_anonymous": True, "disable_notification": True,
                       "options": [{"text": o} for o in options]}).encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{token}/sendPoll", data=data,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            ok = json.loads(r.read().decode()).get("ok", False)
        print("Channel poll sent." if ok else "Telegram did not accept the poll.")
    except Exception as e:
        print(f"Channel poll failed: {type(e).__name__}")


def save_post_id(mid, when):
    """Remember the latest daily post (logs/channel_posts.json), so other features can link to it."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "channel_posts.json")
    try:
        data = json.load(open(path)) if os.path.exists(path) else {}
        handle = CHANNEL_HANDLE.lstrip("@")
        data.update(last_daily_post_id=mid, last_daily_post_date=when.strftime("%Y-%m-%d"),
                    last_daily_post_url=f"https://t.me/{handle}/{mid}")
        json.dump(data, open(path, "w"), indent=2)
    except Exception as e:
        print(f"Could not save post id: {type(e).__name__}")


def build(leaderboard, when):
    """Returns (png or None, caption) or None if no prices could be fetched."""
    rows = []
    for coin in COINS:
        c = hourly_closes(coin)
        if c:
            rows.append(analyse(coin, c))
    if not rows:
        return None
    try:
        png = render_card(rows, when)
    except Exception as e:  # matplotlib missing etc.: text only
        print(f"Chart skipped: {type(e).__name__}")
        png = None
    return png, caption(rows, leaderboard, when)


def post(token, chat_id, leaderboard, when=None):
    when = when or datetime.now()
    built = build(leaderboard, when)
    if not built:
        return False
    png, text = built
    mid = send_photo(token, chat_id, png, text) if png else False
    if mid:
        print("Channel post sent.")
        save_post_id(mid, when)
        try:
            import candles
            candles.post(token, chat_id, when)
        except Exception as e:
            print(f"Candle charts skipped: {type(e).__name__}")
        send_poll(token, chat_id, when)
        return True
    return None  # caller falls back to a plain text message
