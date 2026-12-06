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
