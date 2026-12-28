"""
Stocks, ETFs and currency pairs for the fake-money test (added 10 Dec 2026).

Prices come first from Kraken's public market data (no account or key needed):
its xStocks (tokenized shares that follow the real stock price and trade 24/7,
available in the EU) and its EUR/USD and GBP/USD pairs. Yahoo Finance's public
chart data is the fallback (it often refuses GitHub's servers with "429").

Fees: stocks and ETFs pay 0.15% per trade, the currency-exchange fee a broker
like Trading 212 charges to buy US shares with euros (commission is 0%).
Currency pairs pay 0.1%, a typical spread for a plain (no-leverage) exchange.
"""
import json
import time
import urllib.request

# Kraken pair and whether it is an xStock (needs asset_class=tokenized_asset)
KRAKEN = {"SPY": ("SPYxUSD", True), "QQQ": ("QQQxUSD", True), "NVDA": ("NVDAxUSD", True),
          "AAPL": ("AAPLxUSD", True), "EURUSD": ("EURUSD", False), "GBPUSD": ("GBPUSD", False),
          "MSFT": ("MSFTxUSD", True), "TSLA": ("TSLAxUSD", True), "AMZN": ("AMZNxUSD", True),
          "META": ("METAxUSD", True), "GOOGL": ("GOOGLxUSD", True), "USDJPY": ("USDJPY", False),
          "GOLD": ("PAXGUSD", False)}

# name in reports: (Yahoo symbol, description, fee per trade)
ASSETS = {
    "SPY": ("SPY", "S&P 500 ETF (the 500 biggest US companies)", 0.0015),
    "QQQ": ("QQQ", "Nasdaq 100 ETF (the 100 biggest US tech companies)", 0.0015),
    "NVDA": ("NVDA", "Nvidia", 0.0015),
    "AAPL": ("AAPL", "Apple", 0.0015),
    "EURUSD": ("EURUSD=X", "Euro vs US dollar", 0.001),
    "GBPUSD": ("GBPUSD=X", "British pound vs US dollar", 0.001),
    # added 14 Dec 2026
    "MSFT": ("MSFT", "Microsoft", 0.0015),
    "TSLA": ("TSLA", "Tesla", 0.0015),
    "AMZN": ("AMZN", "Amazon", 0.0015),
    "META": ("META", "Meta (Facebook, Instagram)", 0.0015),
    "GOOGL": ("GOOGL", "Alphabet (Google)", 0.0015),
    "USDJPY": ("JPY=X", "US dollar vs Japanese yen", 0.001),
    "GOLD": ("GC=F", "Gold (Kraken's PAX Gold token, 1 token = 1 ounce)", 0.0015),
}

# Only the slow strategies that trade rarely: the crypto test showed that
# strategies that trade a lot lose to fees.
STRATEGY_KEYS = ["buy_hold", "ma_50_200", "hold_stop", "trend_7d", "rebalance"]
# Day-trading strategies (stocks only, in cash every night), added 14 Dec 2026.
DAY_KEYS = ["day_orb", "day_dip", "day_trend", "day_sr_bounce", "day_sr_breakout"]
DAY_ASSETS = {"SPY", "QQQ", "NVDA", "AAPL", "MSFT", "TSLA", "AMZN", "META", "GOOGL", "GOLD"}
FX_DAY_KEYS = ["fx_day_orb", "fx_day_dip", "fx_day_trend"]
FX_ASSETS = {"EURUSD", "GBPUSD", "USDJPY"}
# Platform test (14 Dec 2026): the same day trades at Kraken xStocks cost (0.05%)
# next to the plain ones (0.15%, Trading 212 / Interactive Brokers cost).
KX_DAY_KEYS = ["kx_" + k for k in DAY_KEYS]
KX_DAY_ASSETS = {"SPY", "QQQ", "NVDA", "TSLA"}


# Retired 20 Dec 2026: Kraken's currency pairs trade too thinly, so their 1-minute
# prices jump around and the results (e.g. USD/JPY MA 50/200 at -23% while the
# pair moved -1%) say more about the data than the strategies. Their last
# values stay in state.json, frozen. Stock MA 50/200 (1-minute) is retired too.
RETIRED_ASSETS = {"EURUSD", "GBPUSD", "USDJPY"}
STRATEGY_KEYS = [k for k in STRATEGY_KEYS if k != "ma_50_200"]


def keys_for(asset):
    from strategies import RETIRED
    return [k for k in _keys_for(asset) if k not in RETIRED]


def _keys_for(asset):
    if asset in FX_ASSETS:
        return STRATEGY_KEYS + FX_DAY_KEYS
    keys = STRATEGY_KEYS + (DAY_KEYS if asset in DAY_ASSETS else [])
    return keys + (KX_DAY_KEYS if asset in KX_DAY_ASSETS else [])

HOSTS = ["query1.finance.yahoo.com", "query2.finance.yahoo.com"]
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"


def _chart(symbol, interval, rng):
    errors = []
    for host in HOSTS:
        url = f"https://{host}/v8/finance/chart/{symbol}?interval={interval}&range={rng}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=20) as r:
                data = json.loads(r.read().decode("utf-8"))
            res = data["chart"]["result"][0]
            closes = res["indicators"]["quote"][0]["close"]
            return [(int(t), float(c)) for t, c in zip(res["timestamp"], closes) if c is not None]
        except Exception as e:
            errors.append(f"{host}: {e}")
    raise RuntimeError(f"Could not get {symbol} prices from Yahoo: " + "; ".join(errors))


def _kraken(asset, interval):
    pair, tokenized = KRAKEN[asset]
    url = f"https://api.kraken.com/0/public/OHLC?pair={pair}&interval={interval}"
    if tokenized:
        url += "&asset_class=tokenized_asset"
    req = urllib.request.Request(url, headers={"User-Agent": "paper-trading-bot/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode("utf-8"))
    if data.get("error"):
        raise RuntimeError(f"Kraken {pair}: {data['error']}")
    key = next(k for k in data["result"] if k != "last")
    return [(int(row[0]), float(row[4])) for row in data["result"][key]]


def _rows(asset, interval_min, yahoo_interval, yahoo_range):
    """(source, rows) from Kraken, else Yahoo."""
    errors = []
    try:
        rows = _kraken(asset, interval_min)
        if len(rows) >= 2:
            return "Kraken", rows
        errors.append("Kraken: not enough data")
    except Exception as e:
        errors.append(f"Kraken: {e}")
    try:
        return "Yahoo Finance", _chart(ASSETS[asset][0], yahoo_interval, yahoo_range)
    except Exception as e:
        errors.append(str(e))
    raise RuntimeError(f"Could not get {asset} prices: " + "; ".join(errors))


LAST_SOURCE = {}


def minute_candles(asset, limit=1000):
    """Finished 1-minute closes, oldest first (the current minute is dropped)."""
    LAST_SOURCE[asset], rows = _rows(asset, 1, "1m", "5d")
    now = int(time.time())
    rows = [(t - t % 60, c) for t, c in rows if t - t % 60 + 60 <= now]
    out = {}
    for t, c in rows:
        out[t] = c
    return sorted(out.items())[-limit:]


def hourly_closes(asset, n=200):
    """The last n hourly closes (finished hours only)."""
    _, rows = _rows(asset, 60, "1h", "3mo")
    now = int(time.time())
    return [c for t, c in rows if t + 3600 <= now][-n:]
