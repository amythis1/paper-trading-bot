"""Whole-market mood, fetched once per round from free public APIs (no keys).
Returns {"mcap_24h": float or None, "btc_dominance": float or None,
"fear_greed": int or None, "fear_greed_label": str or None}."""
import json
import urllib.request

UA = {"User-Agent": "paper-trading-bot/1.0"}


def _get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=15) as r:
        return json.loads(r.read().decode())


def fetch():
    out = {"mcap_24h": None, "btc_dominance": None, "fear_greed": None, "fear_greed_label": None}
    try:
        d = _get("https://api.coingecko.com/api/v3/global")["data"]
        out["mcap_24h"] = float(d["market_cap_change_percentage_24h_usd"])
        out["btc_dominance"] = float(d["market_cap_percentage"]["btc"])
    except Exception as e:
        print(f"CoinGecko market data unavailable: {type(e).__name__}")
    try:
        d = _get("https://api.alternative.me/fng/?limit=1")["data"][0]
        out["fear_greed"], out["fear_greed_label"] = int(d["value"]), d["value_classification"]
    except Exception as e:
        print(f"Fear & Greed index unavailable: {type(e).__name__}")
    return out
