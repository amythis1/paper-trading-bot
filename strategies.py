"""
The strategies the cloud bot tests side by side. Each one looks at the list of
1-minute closing prices (oldest first) and answers "BUY", "SELL" or None.
Each gets its own fake $1,000 wallet and pays the same 0.1% fee per trade.
"""


def sma(values, n):
    return sum(values[-n:]) / n


def ma_cross(closes, fast, slow):
    """Moving-average crossover: buy when the fast average crosses above the
    slow one, sell when it crosses below."""
    if len(closes) < slow + 1:
        return None
    now = sma(closes, fast) - sma(closes, slow)
    prev = sma(closes[:-1], fast) - sma(closes[:-1], slow)
    if prev <= 0 < now:
        return "BUY"
    if prev >= 0 > now:
        return "SELL"
    return None


def rsi(closes, n=14):
    """RSI from 0 to 100: low means the price fell hard recently, high means it rose hard."""
    if len(closes) < n + 1:
        return None
    changes = [closes[i] - closes[i - 1] for i in range(len(closes) - n, len(closes))]
    gains = sum(c for c in changes if c > 0)
    losses = -sum(c for c in changes if c < 0)
    if losses == 0:
        return 100.0
    return 100 - 100 / (1 + gains / losses)


def rsi_dip(closes):
    """Buy the dip: buy when RSI drops below 30 (oversold), sell when it rises above 70."""
    r = rsi(closes)
    if r is None:
        return None
    if r < 30:
        return "BUY"
    if r > 70:
        return "SELL"
    return None


def breakout(closes, up=60, down=30):
    """Breakout: buy when the price beats its highest close of the last hour,
    sell when it drops below its lowest close of the last 30 minutes."""
    if len(closes) < up + 1:
        return None
    price = closes[-1]
    if price > max(closes[-up - 1:-1]):
        return "BUY"
    if price < min(closes[-down - 1:-1]):
        return "SELL"
    return None


def buy_and_hold(closes):
    """Benchmark: buy once at the start and never sell."""
    return "BUY"


# key: (name shown in reports, signal function, one-line explanation)
STRATEGIES = {
    "ma_9_21": ("Moving average 9/21 (fast)", lambda c: ma_cross(c, 9, 21),
                "buys when the 9-minute average crosses above the 21-minute one"),
    "ma_50_200": ("Moving average 50/200 (slow)", lambda c: ma_cross(c, 50, 200),
                  "same idea with 50 and 200 minutes, so fewer, longer trades"),
    "rsi_dip": ("RSI buy the dip", rsi_dip,
                "buys after a sharp drop (RSI under 30), sells after a sharp rise (over 70)"),
    "breakout": ("Breakout", breakout,
                 "buys when the price beats its 1-hour high, sells below its 30-minute low"),
    "buy_hold": ("Buy and hold (benchmark)", buy_and_hold,
                 "buys once and holds; the others should beat this to be worth it"),
}


# ---------------------------------------------------------------------------
# Newer strategies (added 7 Dec 2026, each with its own start date).
# These also get `ctx`: hourly closes, whether we hold, entry price, the highest
# price since entry, the time, and the cash left. They use longer timeframes,
# a trend filter, and stop-losses, which usually means fewer, better trades.
# ---------------------------------------------------------------------------
def trend_1h(closes, ctx):
    """Trend follower: hold while the price is above its 50-hour average and the
    20-hour average is above the 50-hour one. Exit 1% below the 50-hour average,
    or after a 5% drop from the best price since buying."""
    h = ctx["hourly"]
    if len(h) < 50:
        return None
    price, s20, s50 = closes[-1], sma(h, 20), sma(h, 50)
    if not ctx["holding"] and price > s50 and s20 > s50:
        return "BUY"
    if ctx["holding"] and (price < s50 * 0.99 or price < ctx["peak"] * 0.95):
        return "SELL"
    return None


def ma_filter_trail(closes, ctx):
    """Fast 9/21 crossover, but only buys when the bigger 50-hour trend is up,
    and sells on a cross down or if the price falls 2% from its best since buying."""
    h = ctx["hourly"]
    if len(h) < 50:
        return None
    cross = ma_cross(closes, 9, 21)
    if not ctx["holding"] and cross == "BUY" and closes[-1] > sma(h, 50):
        return "BUY"
    if ctx["holding"] and (cross == "SELL" or closes[-1] < ctx["peak"] * 0.98):
        return "SELL"
    return None


def breakout_stop(closes, ctx):
    """Buys when the price beats its 24-hour high. Sells at a 3% stop-loss, a 5%
    trailing stop, or below the 12-hour low."""
    h = ctx["hourly"][:-1]  # finished hours only (the last entry is the current price)
    if len(h) < 24:
        return None
    price = closes[-1]
    if not ctx["holding"] and price > max(h[-24:]):
        return "BUY"
    if ctx["holding"] and (price < ctx["entry"] * 0.97 or price < ctx["peak"] * 0.95
                           or price < min(h[-12:])):
        return "SELL"
    return None


DCA_DAYS = 14


def dca_daily(closes, ctx):
    """Dollar-cost averaging: buys 1/14 of the starting money every day at 08:00 UTC,
    whatever the price, and never sells."""
    if ctx["t"] % 86400 == 8 * 3600 and ctx["cash"] > 1:
        return ("BUY_USD", min(ctx["cash"], ctx["start"] / DCA_DAYS))
    return None


# key: (name, signal function taking (closes, ctx), explanation, "ctx")
STRATEGIES.update({
    "trend_1h": ("Trend follower (1-hour)", trend_1h,
                 "holds while the price is above its 50-hour average and the trend points up, 5% trailing stop", "ctx"),
    "ma_trail": ("MA 9/21 + trend filter + 2% trailing stop", ma_filter_trail,
                 "fast crossover, only in an uptrend, with a 2% trailing stop", "ctx"),
    "breakout_stop": ("Breakout 24h + stop-loss", breakout_stop,
                      "buys a new 24-hour high, exits at -3% or a 5% drop from its best", "ctx"),
    "dca_daily": ("Daily DCA", dca_daily,
                  "buys a fixed slice every day for 14 days and holds", "ctx"),
})


# ---------------------------------------------------------------------------
# Real-fee copies (added 7 Dec 2026): the same strategies, but paying Kraken's
# fee for small accounts (0.80% per trade, the taker fee) instead of 0.1%.
# They show what would really be left after fees on a $500 account.
# ---------------------------------------------------------------------------
KRAKEN_FEE = 0.008
FEE_OVERRIDE = {}
for _k in ["ma_50_200", "breakout", "trend_1h", "ma_trail", "breakout_stop", "dca_daily"]:
    _spec = STRATEGIES[_k]
    STRATEGIES["kr_" + _k] = (_spec[0] + " (Kraken fees)", _spec[1],
                              _spec[2] + ", paying Kraken's real 0.8% fee per trade", *_spec[3:])
    FEE_OVERRIDE["kr_" + _k] = KRAKEN_FEE


# ---------------------------------------------------------------------------
# Market-mood strategies (added 7 Dec 2026). They also look at the whole crypto
# market, fetched once per round (market.py): the total market cap's 24h change
# (CoinGecko) and the Fear & Greed index (0 = extreme fear, 100 = extreme greed).
# Both pay Kraken's real 0.8% fee. With no market data they do nothing new.
# ---------------------------------------------------------------------------
def regime_trend(closes, ctx):
    """The 1-hour trend follower, but it only buys when the whole market is calm or
    rising and not euphoric, and it exits early if the whole market drops hard."""
    m = ctx.get("market") or {}
    mc, fg = m.get("mcap_24h"), m.get("fear_greed")
    if ctx["holding"] and mc is not None and mc < -4:
        return "SELL"
    sig = trend_1h(closes, ctx)
    if sig == "BUY" and (mc is None or fg is None or mc < -1 or fg > 80):
        return None
    return sig


def fear_dip(closes, ctx):
    """Buys when the market is fearful (Fear & Greed 25 or lower) and the coin has
    stopped falling (price back above its 24-hour average). Sells when the mood
    recovers (55 or higher) or after an 8% drop from its best."""
    m = ctx.get("market") or {}
    fg = m.get("fear_greed")
    h = ctx["hourly"]
    if fg is None or len(h) < 25:
        return None
    price = closes[-1]
    if not ctx["holding"] and fg <= 25 and price > sma(h, 24):
        return "BUY"
    if ctx["holding"] and (fg >= 55 or price < ctx["peak"] * 0.92):
        return "SELL"
    return None


STRATEGIES.update({
    "kr_regime_trend": ("Trend follower + market mood filter (Kraken fees)", regime_trend,
                        "1-hour trend, only when the whole market isn't falling or euphoric; 0.8% fee", "ctx"),
    "kr_fear_dip": ("Buy the fear (Kraken fees)", fear_dip,
                    "buys when the market is fearful and the coin stops falling, sells when the mood recovers; 0.8% fee", "ctx"),
})
FEE_OVERRIDE.update({"kr_regime_trend": KRAKEN_FEE, "kr_fear_dip": KRAKEN_FEE})


# ---------------------------------------------------------------------------
# Revolut X copies (added 8 Dec 2026): the same strategies, but paying Revolut X's
# fee (0.09% per trade, its taker fee; maker orders are 0%). Revolut X is
# MiCA-licensed for Germany and was the cheapest exchange with an API we found.
# Compare each rx_ wallet with its kr_ twin to see how much the fee matters.
# ---------------------------------------------------------------------------
REVOLUT_X_FEE = 0.0009
for _k in ["ma_50_200", "breakout", "trend_1h", "ma_trail", "breakout_stop", "dca_daily"]:
    _spec = STRATEGIES[_k]
    STRATEGIES["rx_" + _k] = (_spec[0] + " (Revolut X fees)", _spec[1],
                              _spec[2] + ", paying Revolut X's real 0.09% fee per trade", *_spec[3:])
    FEE_OVERRIDE["rx_" + _k] = REVOLUT_X_FEE
STRATEGIES.update({
    "rx_regime_trend": ("Trend follower + market mood filter (Revolut X fees)", regime_trend,
                        "1-hour trend, only when the whole market isn't falling or euphoric; 0.09% fee", "ctx"),
    "rx_fear_dip": ("Buy the fear (Revolut X fees)", fear_dip,
                    "buys when the market is fearful and the coin stops falling, sells when the mood recovers; 0.09% fee", "ctx"),
})
FEE_OVERRIDE.update({"rx_regime_trend": REVOLUT_X_FEE, "rx_fear_dip": REVOLUT_X_FEE})


# ---------------------------------------------------------------------------
# Low-trade strategies (added 9 Dec 2026). The first week showed that fees eat
# strategies that trade a lot, and that simply holding was hard to beat. These
# trade rarely, all at Revolut X's 0.09% fee, and each tries to keep most of
# holding's gains while cutting the losses in a crash.
# ---------------------------------------------------------------------------
def hold_stop(closes, ctx):
    """Hold with a safety net: buys right away and holds. Sells only after a 10%
    drop from the best price since buying, then buys back once the price is above
    its 48-hour average again."""
    h = ctx["hourly"]
    if len(h) < 48:
        return None
    price = closes[-1]
    if not ctx["holding"] and (ctx.get("trades", 1) == 0 or price > sma(h, 48)):
        return "BUY"
    if ctx["holding"] and price < ctx["peak"] * 0.90:
        return "SELL"
    return None


def smart_dca(closes, ctx):
    """Smart DCA: buys once a day at 08:00 UTC like the plain DCA, but buys 1.5x
    the normal slice when the price is below its 7-day average and 0.5x when it is
    above. Never sells."""
    h = ctx["hourly"]
    if ctx["t"] % 86400 != 8 * 3600 or ctx["cash"] <= 1 or len(h) < 168:
        return None
    slice_ = ctx["start"] / DCA_DAYS * (1.5 if closes[-1] < sma(h, 168) else 0.5)
    return ("BUY_USD", min(ctx["cash"], slice_))


REBALANCE_BAND = 2.5  # percentage points either side of 50%


def rebalance_50(closes, ctx):
    """Half and half: keeps 50% in the coin and 50% in cash. When a price move
    pushes the coin's share above 52.5% it sells some back to 50% (taking profit),
    and below 47.5% it buys back to 50% (buying the dip)."""
    price, coin, cash = closes[-1], ctx["coin"], ctx["cash"]
    value = cash + coin * price
    share = coin * price / value * 100
    if coin == 0 or share < 50 - REBALANCE_BAND:
        return ("BUY_USD", value / 2 - coin * price)
    if share > 50 + REBALANCE_BAND:
        return ("SELL_COIN", (coin * price - value / 2) / price)
    return None


def trend_7d(closes, ctx):
    """Weekly trend: holds while the price is above its 7-day average, and moves
    to cash when it falls 2% below it. Buys back when it is above the average again."""
    h = ctx["hourly"]
    if len(h) < 168:
        return None
    price, avg = closes[-1], sma(h, 168)
    if not ctx["holding"] and price > avg:
        return "BUY"
    if ctx["holding"] and price < avg * 0.98:
        return "SELL"
    return None


STRATEGIES.update({
    "rx_hold_stop": ("Hold with 10% safety net (Revolut X fees)", hold_stop,
                     "holds, sells only after a 10% drop from the best price, buys back above the 48-hour average; 0.09% fee", "ctx"),
    "rx_smart_dca": ("Smart DCA, buys more on dips (Revolut X fees)", smart_dca,
                     "buys daily, more when the price is under its 7-day average, less when above; 0.09% fee", "ctx"),
    "rx_rebalance": ("50/50 coin and cash, rebalanced (Revolut X fees)", rebalance_50,
                     "keeps half in the coin, sells a bit after rises and buys a bit after drops; 0.09% fee", "ctx"),
    "rx_trend_7d": ("Weekly trend (Revolut X fees)", trend_7d,
                    "holds while the price is above its 7-day average, cash when 2% below it; 0.09% fee", "ctx"),
})
FEE_OVERRIDE.update({k: REVOLUT_X_FEE for k in
                     ["rx_hold_stop", "rx_smart_dca", "rx_rebalance", "rx_trend_7d"]})


# Plain copies for stocks and currencies (added 10 Dec 2026). Their fee is set per
# asset in stocks.py, so the names carry no exchange. Crypto keeps the rx_ ones.
STRATEGIES.update({
    "hold_stop": ("Hold with 10% safety net", hold_stop,
                  "holds, sells only after a 10% drop from the best price, buys back above the 48-hour average", "ctx"),
    "trend_7d": ("Long trend (168-hour average)", trend_7d,
                 "holds while the price is above its last-168-hours average, cash when 2% below it", "ctx"),
    "rebalance": ("50/50 rebalanced", rebalance_50,
                  "keeps half in the asset and half in cash, sells a bit after rises and buys a bit after drops", "ctx"),
})
NOT_FOR_CRYPTO = {"hold_stop", "trend_7d", "rebalance"}


# ---------------------------------------------------------------------------
# Day-trading strategies for stocks (added 14 Dec 2026). They only trade during
# the regular US session (14:30 to 21:00 UTC, Monday to Friday, i.e. 15:30 to
# 22:00 Berlin; this ignores US holidays and summer time, when it is 13:30-20:00)
# and are always back in cash by 20:55 UTC, so they never hold overnight. Each
# makes at most 2 entries a day to keep fees down. ctx["mem"] is their notebook
# for the day (opening range, session average, entries).
# ---------------------------------------------------------------------------
US_SESSION = {"open": 14 * 3600 + 1800, "or_end": 15 * 3600, "last_entry": 20 * 3600, "flat": 20 * 3600 + 3300}
# Currencies trade 24 hours on weekdays; their busiest hours are London plus the
# New York overlap, so their day-trading copies use 07:00 to 16:00 UTC.
FX_SESSION = {"open": 7 * 3600, "or_end": 7 * 3600 + 1800, "last_entry": 15 * 3600, "flat": 15 * 3600 + 3300}
MAX_ENTRIES = 2


def _session(ctx):
    """Seconds since midnight UTC if it is a weekday, else None. Resets the
    day's notebook when a new day starts."""
    t = ctx["t"]
    if (t // 86400 + 3) % 7 >= 5:  # 1 Jan 1970 was a Thursday; 5, 6 = Sat, Sun
        return None
    mem = ctx["mem"]
    day = t // 86400
    if mem.get("day") != day:
        mem.clear()
        mem.update(day=day, entries=0, sum=0.0, n=0)
    return t % 86400


def _day_exit(ctx, sec, S):
    return ctx["holding"] and not S["open"] <= sec < S["flat"]


def _entry_ok(ctx, sec, S):
    return (not ctx["holding"] and S["or_end"] <= sec < S["last_entry"]
            and ctx["mem"]["entries"] < MAX_ENTRIES)


def _enter(ctx):
    ctx["mem"]["entries"] += 1
    return "BUY"


def opening_range(closes, ctx, S=US_SESSION):
    """Opening-range breakout: notes the high and low of the first 30 minutes,
    buys if the price breaks above that high, sells if it falls back to the
    middle of the range, a 2% trailing stop, or the close."""
    sec = _session(ctx)
    if sec is None:
        return "SELL" if ctx["holding"] else None
    mem, price = ctx["mem"], closes[-1]
    if S["open"] <= sec < S["or_end"]:
        mem["hi"] = max(mem.get("hi", price), price)
        mem["lo"] = min(mem.get("lo", price), price)
        return None
    if _day_exit(ctx, sec, S):
        return "SELL"
    if "hi" not in mem:
        return None
    if _entry_ok(ctx, sec, S) and price > mem["hi"]:
        return _enter(ctx)
    if ctx["holding"] and (price < (mem["hi"] + mem["lo"]) / 2 or price < ctx["peak"] * 0.98):
        return "SELL"
    return None


def intraday_dip(closes, ctx, S=US_SESSION):
    """Intraday buy the dip: buys when the 15-minute RSI-style reading is very low
    (under 20) during the session, sells when it recovers above 55, at a 1% loss,
    or at the close."""
    sec = _session(ctx)
    if sec is None:
        return "SELL" if ctx["holding"] else None
    if _day_exit(ctx, sec, S):
        return "SELL"
    r = rsi(closes, 15)
    if r is None:
        return None
    if _entry_ok(ctx, sec, S) and r < 20:
        return _enter(ctx)
    if ctx["holding"] and (r > 55 or closes[-1] < ctx["entry"] * 0.99):
        return "SELL"
    return None


def session_trend(closes, ctx, S=US_SESSION):
    """VWAP-style trend: keeps the average price since the open (without volume,
    since the free data has none), buys when the price is 0.2% above it after the
    first 30 minutes, sells when it drops below it or at the close."""
    sec = _session(ctx)
    if sec is None:
        return "SELL" if ctx["holding"] else None
    mem, price = ctx["mem"], closes[-1]
    if S["open"] <= sec < S["flat"]:
        mem["sum"] += price
        mem["n"] += 1
    if _day_exit(ctx, sec, S):
        return "SELL"
    if mem["n"] < 20:
        return None
    avg = mem["sum"] / mem["n"]
    if _entry_ok(ctx, sec, S) and price > avg * 1.002:
        return _enter(ctx)
    if ctx["holding"] and price < avg:
        return "SELL"
    return None


STRATEGIES.update({
    "day_orb": ("Day trade: opening-range breakout", opening_range,
                "buys a break above the first 30 minutes' high, out by the close, max 2 trades a day", "ctx"),
    "day_dip": ("Day trade: intraday buy the dip", intraday_dip,
                "buys sharp intraday drops (RSI under 20), sells on the bounce, 1% stop, out by the close", "ctx"),
    "day_trend": ("Day trade: session-average trend (VWAP-style)", session_trend,
                  "holds while the price is above its average since the open, out by the close", "ctx"),
    "fx_day_orb": ("Day trade (FX hours): opening-range breakout",
                   lambda c, x: opening_range(c, x, FX_SESSION),
                   "same, in currency hours 07:00-16:00 UTC", "ctx"),
    "fx_day_dip": ("Day trade (FX hours): intraday buy the dip",
                   lambda c, x: intraday_dip(c, x, FX_SESSION),
                   "same, in currency hours 07:00-16:00 UTC", "ctx"),
    "fx_day_trend": ("Day trade (FX hours): session-average trend",
                     lambda c, x: session_trend(c, x, FX_SESSION),
                     "same, in currency hours 07:00-16:00 UTC", "ctx"),
})
NOT_FOR_CRYPTO |= {"day_orb", "day_dip", "day_trend", "fx_day_orb", "fx_day_dip", "fx_day_trend"}


# Retired 14 Dec 2026: clear losers after 8 days (fast strategies that traded
# hundreds of times, and the Kraken-fee copies the 0.8% fee wiped out). They stop
# trading; their last values stay in state.json and the reports, frozen.
RETIRED = {"ma_9_21", "rsi_dip", "breakout", "ma_trail", "kr_breakout", "kr_ma_trail", "kr_ma_50_200",
           "rx_breakout", "rx_ma_trail",  # retired 16 Dec 2026 (-30% each)
           # retired 26 Dec 2026: the last Kraken-fee trading copies (-$2,345 together)
           # and the two weakest stock day trades (intraday dip -$490, session trend -$255)
           "kr_trend_1h", "kr_regime_trend", "kr_breakout_stop", "kr_fear_dip", "day_dip", "day_trend"}


# ---------------------------------------------------------------------------
# Support / resistance + candle patterns (added 14 Dec 2026). They build
# 15-minute candles from the 1-minute prices, find support and resistance the
# same way as the channel's candle charts (candles.levels: swing highs and lows,
# merged when close together), and only look for entries when a 15-minute candle
# has just finished. Crypto copies pay Revolut X's 0.09%; stock copies only trade
# in the US session, max 2 entries a day, and are in cash by the close.
# ---------------------------------------------------------------------------
BAR = 15  # minutes per candle


def bars_15m(closes, n=64):
    """15-minute candles (t, open, high, low, close) from the last n*15 one-minute
    closes, the newest ending at the current minute. t is just an index."""
    c = closes[-n * BAR:]
    c = c[len(c) % BAR:]
    out = []
    for i in range(0, len(c), BAR):
        chunk = c[i:i + BAR]
        out.append((i, chunk[0], max(chunk), min(chunk), chunk[-1]))
    return out


def hammer(b):
    _, o, h, lo, c = b
    body = abs(c - o)
    rng = h - lo
    return rng > 0 and (min(o, c) - lo) >= 2 * max(body, rng * 0.05) and (h - max(o, c)) <= max(body, rng * 0.15)


def bullish_engulfing(prev, b):
    return prev[4] < prev[1] and b[4] > b[1] and b[4] >= prev[1] and b[1] <= prev[4]


def _sr(bars):
    from candles import levels
    sup, res = levels(bars, width=3, merge=0.003)
    return sup[0][0], res[0][0]


def sr_bounce(closes, ctx):
    """Support bounce: when a 15-minute candle finishes within 0.4% of support and
    it is a hammer or a bullish engulfing candle, buy. Sell at resistance, 0.5%
    below support (stop), or 2% below the entry."""
    mem, price = ctx["mem"], closes[-1]
    if ctx["holding"]:
        if price >= mem.get("target", 1e18) * 0.998 or price < mem.get("stop", 0) \
                or price < ctx["entry"] * 0.98:
            return "SELL"
        return None
    if ctx["t"] % (BAR * 60) != (BAR - 1) * 60 or len(closes) < 40 * BAR:
        return None
    bars = bars_15m(closes)
    sup, res = _sr(bars[:-1])
    b, prev = bars[-1], bars[-2]
    near = b[3] <= sup * 1.004 and b[4] > sup
    if near and (hammer(b) or bullish_engulfing(prev, b)) and res > price * 1.004:
        mem.update(target=res, stop=sup * 0.995)
        return "BUY"
    return None


def sr_breakout(closes, ctx):
    """Resistance breakout: when a 15-minute candle closes above resistance with a
    strong body (closing in the top 30% of its range), buy. Sell if the price falls
    0.5% back below the broken level, or 2% below its best since buying."""
    mem, price = ctx["mem"], closes[-1]
    if ctx["holding"]:
        if price < mem.get("stop", 0) or price < ctx["peak"] * 0.98:
            return "SELL"
        return None
    if ctx["t"] % (BAR * 60) != (BAR - 1) * 60 or len(closes) < 40 * BAR:
        return None
    bars = bars_15m(closes)
    _, res = _sr(bars[:-1])
    _, o, h, lo, c = bars[-1]
    strong = c > o and h > lo and (c - lo) / (h - lo) >= 0.7
    if strong and o <= res < c:
        mem.update(stop=res * 0.995)
        return "BUY"
    return None


def _day_wrap(fn, S=US_SESSION):
    """Stock version: same signal, but only in the session, max 2 entries a day,
    and back in cash by the close."""
    def wrapped(closes, ctx):
        sec = _session(ctx)
        if sec is None or _day_exit(ctx, sec, S):
            return "SELL" if ctx["holding"] else None
        if not ctx["holding"] and not _entry_ok(ctx, sec, S):
            return None
        sig = fn(closes, ctx)
        if sig == "BUY":
            ctx["mem"]["entries"] += 1
        return sig
    return wrapped


STRATEGIES.update({
    "rx_sr_bounce": ("Support bounce + candle pattern (Revolut X fees)", sr_bounce,
                     "buys a hammer or bullish engulfing candle at support, sells at resistance or below support; 0.09% fee", "ctx"),
    "rx_sr_breakout": ("Resistance breakout + strong candle (Revolut X fees)", sr_breakout,
                       "buys a strong 15-minute close above resistance, sells back below it or 2% off the best; 0.09% fee", "ctx"),
    "day_sr_bounce": ("Day trade: support bounce + candle pattern", _day_wrap(sr_bounce),
                      "same support bounce on 15-minute candles, only in the US session, out by the close", "ctx"),
    "day_sr_breakout": ("Day trade: resistance breakout + strong candle", _day_wrap(sr_breakout),
                        "same resistance breakout, only in the US session, out by the close", "ctx"),
})
FEE_OVERRIDE.update({"rx_sr_bounce": REVOLUT_X_FEE, "rx_sr_breakout": REVOLUT_X_FEE})
NOT_FOR_CRYPTO |= {"day_sr_bounce", "day_sr_breakout"}


# ---------------------------------------------------------------------------
# Platform test for stocks (added 14 Dec 2026). The plain day_* wallets pay
# 0.15% per trade, which is what Trading 212 costs with a euro account (0%
# commission + 0.15% currency fee on every buy and sell) and about what
# Interactive Brokers costs on a $250 order ($0.35 minimum = 0.14%).
# The kx_ copies run the same day trades at Kraken xStocks cost: 0% trading
# fee when paying with USD/USDG, plus the bid-ask gap (about 0.01% on SPY,
# QQQ, NVDA, TSLA on 14 Dec 2026), so 0.05% per trade with room for slippage.
# Compare each kx_ wallet with its day_ twin to see what the platform costs.
# ---------------------------------------------------------------------------
KRAKEN_XSTOCKS_FEE = 0.0005
for _k in ["day_orb", "day_dip", "day_trend", "day_sr_bounce", "day_sr_breakout"]:
    _spec = STRATEGIES[_k]
    STRATEGIES["kx_" + _k] = (_spec[0] + " (Kraken xStocks cost)", _spec[1],
                              _spec[2] + "; 0.05% per trade (Kraken xStocks, no fee + small spread)", *_spec[3:])
    FEE_OVERRIDE["kx_" + _k] = KRAKEN_XSTOCKS_FEE
    NOT_FOR_CRYPTO.add("kx_" + _k)
