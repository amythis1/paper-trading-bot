"""
Candlestick charts with support and resistance levels for the daily channel post.

Levels come from "swing points": places where the price turned around (a high
with lower highs on both sides, or a low with higher lows on both sides). Nearby
swing points are merged into one level. The analysis only describes where the
levels are; it never says to buy or sell.
"""
import io
import json
import urllib.request
import uuid

CHART_COINS = ["BTC", "ETH", "SOL", "XRP"]
USER_AGENT = "paper-trading-bot/1.0"

BG, PANEL = "#191919", "#191919"
TEXT, MUTED, GRID = "#efefef", "#9c9c9c", "#2e2e2e"
UP, DOWN = "#0aac23", "#e5484d"
SUP, RES = "#3fa7ff", "#f5a623"   # support / resistance lines (blue / amber)


def _get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode())


def ohlc(coin, n=180):
    """Last n finished 4-hour candles as (time, open, high, low, close), oldest first."""
    tries = [
        lambda h: [(int(r[0]) // 1000, float(r[1]), float(r[2]), float(r[3]), float(r[4]))
                   for r in _get_json(f"https://{h}/api/v3/klines?symbol={coin}USDT&interval=4h&limit={n + 1}")][:-1],
    ]
    for host in ("data-api.binance.vision", "api.binance.com"):
        try:
            c = tries[0](host)
            if len(c) >= 60:
                return c, "4-hour"
        except Exception:
            pass
    try:  # Coinbase has 6-hour candles: [time, low, high, open, close, volume], newest first
        rows = sorted(_get_json(f"https://api.exchange.coinbase.com/products/{coin}-USD/candles?granularity=21600"))
        c = [(int(r[0]), float(r[3]), float(r[2]), float(r[1]), float(r[4])) for r in rows][:-1][-int(n * 2 / 3):]
        if len(c) >= 60:
            return c, "6-hour"
    except Exception:
        pass
    return None, None


def levels(candles, width=5, merge=0.012):
    """Return (supports below price, resistances above price), nearest first, max 2 each."""
    highs = [c[2] for c in candles]
    lows = [c[3] for c in candles]
    price = candles[-1][4]
    pts = []
    for i in range(width, len(candles) - width):
        if highs[i] == max(highs[i - width:i + width + 1]):
            pts.append(highs[i])
        if lows[i] == min(lows[i - width:i + width + 1]):
            pts.append(lows[i])
    pts.sort()
    clusters = []  # (level, touches)
    for p in pts:
        if clusters and abs(p / clusters[-1][0] - 1) < merge:
            lvl, n = clusters[-1]
            clusters[-1] = ((lvl * n + p) / (n + 1), n + 1)
        else:
            clusters.append((p, 1))
    sup = sorted([c for c in clusters if c[0] < price * 0.997], key=lambda c: -c[0])[:2]
    res = sorted([c for c in clusters if c[0] > price * 1.003], key=lambda c: c[0])[:2]
    # fall back to the period's low / high so every chart has at least one of each
    if not sup:
        sup = [(min(lows), 1)]
    if not res:
        res = [(max(highs), 1)]
    return sup, res


def fmt(p):
    return f"${p:,.0f}" if p >= 1000 else f"${p:,.2f}" if p >= 1 else f"${p:,.4f}"


def describe(coin, candles, sup, res, tf):
    price = candles[-1][4]
    first = candles[0][4]
    ch = (price / first - 1) * 100
    days = round((candles[-1][0] - candles[0][0]) / 86400)
    trend = "uptrend" if ch > 3 else "downtrend" if ch < -3 else "range"
    s, r = sup[0][0], res[0][0]
    to_s, to_r = (price / s - 1) * 100, (r / price - 1) * 100
    where = ("closer to support" if to_s < to_r else "closer to resistance")
    return (f"{coin} {fmt(price)} · {days}d {ch:+.1f}% ({trend})\n"
            f"   Support {fmt(s)} ({to_s:.1f}% below) · Resistance {fmt(r)} ({to_r:.1f}% above), {where}")


def render(coin, candles, sup, res, tf, when):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle

    fig, ax = plt.subplots(figsize=(10.8, 7.2), dpi=100, facecolor=BG)
    ax.set_facecolor(PANEL)
    w = 0.6
    for i, (_, o, h, l, c) in enumerate(candles):
        col = UP if c >= o else DOWN
        ax.plot([i, i], [l, h], color=col, linewidth=1, zorder=2)
        ax.add_patch(Rectangle((i - w / 2, min(o, c)), w, max(abs(c - o), (h - l) * 0.002 + 1e-12),
                               facecolor=col, edgecolor=col, linewidth=0, zorder=3))
    n = len(candles)
    lo = min(min(x[3] for x in candles), min(s[0] for s in sup))
    hi = max(max(x[2] for x in candles), max(r[0] for r in res))
    pad = (hi - lo) * 0.06
    ax.set_ylim(lo - pad, hi + pad)
    ax.set_xlim(-1, n + n * 0.16)
    for lst, col, name in ((res, RES, "Resistance"), (sup, SUP, "Support")):
        for k, (lvl, touches) in enumerate(lst):
            ax.axhline(lvl, color=col, linewidth=2 if k == 0 else 1.2, linestyle="--" if k else "-",
                       alpha=1 if k == 0 else 0.7, zorder=1)
            ax.text(n + n * 0.01, lvl, f" {name} {fmt(lvl)}", color=TEXT, fontsize=12, va="center",
                    bbox=dict(boxstyle="round,pad=0.3", facecolor=BG, edgecolor=col, linewidth=1.5), zorder=4)
    last = candles[-1][4]
    ax.axhline(last, color=MUTED, linewidth=0.8, linestyle=":", zorder=1)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.tick_params(colors=MUTED, labelsize=11, length=0)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: fmt(v)))
    ax.set_xticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    days = round((candles[-1][0] - candles[0][0]) / 86400)
    fig.text(0.04, 0.95, f"{coin} / USD", color=TEXT, fontsize=24, fontweight="bold", va="center")
    fig.text(0.04, 0.905, f"{tf} candles, last {days} days · {when.strftime('%d %b %Y')} · now {fmt(last)}",
             color=MUTED, fontsize=13, va="center")
    fig.text(0.04, 0.03, "Daily Crypto Moves · Not financial advice", color=MUTED, fontsize=11, va="center")
    fig.subplots_adjust(left=0.1, right=0.87, top=0.86, bottom=0.07)
    buf = io.BytesIO()
    fig.savefig(buf, format="png", facecolor=BG)
    plt.close(fig)
    return buf.getvalue()


def build(when):
    """Returns (list of png bytes, caption) or None."""
    pngs, lines = [], []
    for coin in CHART_COINS:
        c, tf = ohlc(coin)
        if not c:
            continue
        sup, res = levels(c)
        try:
            pngs.append(render(coin, c, sup, res, tf, when))
        except Exception as e:
            print(f"{coin} candle chart skipped: {type(e).__name__}")
            continue
        lines.append(describe(coin, c, sup, res, tf))
    if not pngs:
        return None
    cap = "\n".join(["🕯️ Charts: support and resistance", ""] + lines +
                    ["", "Support = a price where buyers stepped in before. Resistance = where sellers did. "
                     "Levels can break. Not financial advice."])
    return pngs, cap[:1024]


def send_album(token, chat_id, pngs, caption):
    boundary = uuid.uuid4().hex
    media = [{"type": "photo", "media": f"attach://p{i}"} for i in range(len(pngs))]
    media[0]["caption"] = caption
    parts = [f'--{boundary}\r\nContent-Disposition: form-data; name="chat_id"\r\n\r\n{chat_id}\r\n'.encode(),
             f'--{boundary}\r\nContent-Disposition: form-data; name="disable_notification"\r\n\r\ntrue\r\n'.encode(),
             f'--{boundary}\r\nContent-Disposition: form-data; name="media"\r\n\r\n'.encode()
             + json.dumps(media).encode() + b"\r\n"]
    for i, png in enumerate(pngs):
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="p{i}"; filename="p{i}.png"\r\n'
                     f'Content-Type: image/png\r\n\r\n'.encode() + png + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    req = urllib.request.Request(f"https://api.telegram.org/bot{token}/sendMediaGroup", data=b"".join(parts),
                                 headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            ok = json.loads(r.read().decode()).get("ok", False)
        print("Candle charts sent." if ok else "Telegram did not accept the candle charts.")
        return ok
    except Exception as e:
        print(f"Candle charts failed: {type(e).__name__}")
        return False


def post(token, chat_id, when):
    built = build(when)
    if built:
        return send_album(token, chat_id, *built)
    return False


if __name__ == "__main__":
    # `python candles.py` posts the candle charts to the channel right away.
    import os
    from datetime import datetime
    tok, ch = os.environ.get("TELEGRAM_BOT_TOKEN", ""), os.environ.get("TELEGRAM_CHANNEL_ID", "")
    if tok and ch and not post(tok, ch, datetime.now()):
        raise SystemExit("Candle charts were not posted.")
