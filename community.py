"""
Community features for the public Telegram channel "Daily Crypto Moves".

  python community.py --listen 900   answer private chats for 900 seconds
                                     (/start onboarding, /help, /glossary, ...)
                                     and post the weekly poll when it is due
  python community.py --welcome      post the welcome message to the channel and pin it

Uses the same secrets as telegram_alerts.py (TELEGRAM_BOT_TOKEN, TELEGRAM_CHANNEL_ID).
Nothing about the people who write in is saved or printed: this repository and
its Actions logs are public. Only the week of the last poll is stored.

Optional repository variables:
  COMMUNITY_POLLS  "off" stops the weekly quiz
  POLL_DAY         weekday of the quiz, 0 = Monday ... 6 = Sunday (default 6)
  POLL_TIME        time of the poll, e.g. "18:00" (default), in RECAP_TZ
"""
import argparse
import html
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime

try:
    from zoneinfo import ZoneInfo
except ImportError:  # Python < 3.9
    ZoneInfo = None

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
CHANNEL_ID = os.environ.get("TELEGRAM_CHANNEL_ID", "").strip()
CHANNEL_URL = ("https://t.me/" + CHANNEL_ID.lstrip("@")) if CHANNEL_ID.startswith("@") \
    else "https://t.me/dailycryptomoves"
STATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "community.json")
DISCLAIMER = "⚠️ Not financial advice."


# ---------------------------------------------------------------- Telegram API

def api(method, _wait=20, **params):
    """Call one Telegram method. Returns the result, or None on any error."""
    if not TOKEN:
        return None
    data = {k: (json.dumps(v) if isinstance(v, (dict, list)) else v)
            for k, v in params.items() if v is not None}
    req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/{method}",
                                 data=urllib.parse.urlencode(data).encode())
    try:
        with urllib.request.urlopen(req, timeout=_wait) as r:
            body = json.loads(r.read().decode())
        return body.get("result") if body.get("ok") else None
    except Exception as e:  # never print the URL, it contains the token
        print(f"Telegram {method} failed: {type(e).__name__}")
        return None


def buttons(rows):
    """rows: list of rows, each a list of (text, callback_data or https URL)."""
    return {"inline_keyboard": [[
        {"text": t, "url": d} if d.startswith("https://") else {"text": t, "callback_data": d}
        for t, d in row] for row in rows]}


# ---------------------------------------------------------------- Texts

LEVELS = {
    "new": "🌱 Brand new",
    "mid": "📘 I know the basics",
    "pro": "📈 I already trade",
}

COINS = {
    "BTC": "Bitcoin (BTC) is the first and largest cryptocurrency. It often sets the mood for the whole market.",
    "ETH": "Ethereum (ETH) runs smart contracts and apps. It's the second largest coin and often moves with BTC, but more strongly.",
    "SOL": "Solana (SOL) is a fast, low-fee network popular for apps and trading. It usually swings more than BTC and ETH.",
    "XRP": "XRP is built for fast money transfers between banks and payment firms. It's known for sudden big moves on news.",
    "BNB": "BNB is the coin of the Binance exchange and its BNB Chain. It's used for trading fees and apps on that network.",
    "DOGE": "Dogecoin (DOGE) started as a joke and became one of the most traded coins. It moves a lot on hype and social media.",
    "ADA": "Cardano (ADA) is a smart-contract network built with a slow, research-first approach. It tends to follow the wider market.",
}

TIPS = {
    "new": ("Good place to start:\n"
            "• Read the daily post just for the prices and the 24h move at first.\n"
            "• Type /glossary any time to see what RSI, moving averages and the other terms mean.\n"
            "• Follow the free course (/lessons): short lessons on Monday, Wednesday and Friday evenings.\n"
            "• Never put in money you can't afford to lose."),
    "mid": ("You'll get the most out of:\n"
            "• The chart and per-coin overview in the daily post, to spot which coins are moving.\n"
            "• The indicator signals in the daily post: they show what popular indicators say, not what you should do.\n"
            "• /glossary if you want a quick refresher on any term."),
    "pro": ("What's useful for you:\n"
            "• The daily post shows RSI and moving-average readings for 7 coins at a glance.\n"
            "• Lessons later in the course cover volume, chart patterns, leverage and taking profits.\n"
            "• Treat the signals as market context, not as trade calls."),
}

GLOSSARY = (
    "📖 Quick glossary\n\n"
    "• Buy and hold: buy once and keep it. The benchmark every strategy must beat.\n"
    "• Moving average (MA): the average price over the last N hours. MA 9/21 means a fast and a slow average; "
    "when the fast one crosses above the slow one, many traders see that as a buy signal.\n"
    "• RSI: a 0 to 100 score of how fast the price moved recently. Under 30 is often called oversold, over 70 overbought.\n"
    "• Breakout: the price goes above its highest point of a recent period, e.g. the last 60 hours.\n"
    "• Fee: what the exchange charges per trade. 0.1% of $1,000 is $1, and it adds up quickly with many trades.\n"
    "• Volatility: how much the price swings. Higher volatility means bigger possible gains and bigger possible losses.\n"
    "• Stop-loss: an order that sells automatically if the price falls to a level you chose, to limit a loss."
)

ABOUT = (
    "ℹ️ About Daily Crypto Moves\n\n"
    "A free channel with a short daily update on BTC, ETH, SOL, XRP, BNB, DOGE and ADA: prices, 24h moves, what popular "
    "indicators show, plus a free beginner course, coin spotlights and quizzes.\n\n"
    "No paid signals, no profit promises.\n\n" + DISCLAIMER
)

HELP = (
    "Here's what I can help with:\n"
    "/start  personal starter guide (2 quick questions)\n"
    "/lessons  the free beginner course\n"
    "/glossary  crypto terms in plain words\n"
    "/coins  the coins we follow\n"
    "/about  what the channel is and how results work\n\n"
    f"The daily updates are in the channel: {CHANNEL_URL}"
)

WELCOME_POST = (
    "👋 Welcome to Daily Crypto Moves!\n\n"
    "Every day you get a short, clear update on 7 major coins, from Bitcoin to Cardano:\n"
    "📊 Prices and 24h moves\n"
    "📈 What the popular indicators are showing\n"
    "📚 A free beginner course: new lessons Mon, Wed and Fri\n"
    "🪙 Coin spotlights and myth-or-fact posts\n"
    "🗳 A daily poll and a weekly quiz to test your knowledge\n\n"
    "New to crypto? Tap \"Start here\" below. Answer 2 quick questions and get a personal starter guide "
    "with the key terms explained.\n\n"
    "Free. No paid signals, no profit promises.\n\n"
    + DISCLAIMER + " Crypto is risky: never invest money you can't afford to lose."
)

# Weekly quiz, picked by week number. (Daily opinion polls come from channel_post.py.)
POLLS = [
    {"q": "Quiz: What does an RSI under 30 usually mean?",
     "o": ["The coin is overbought", "The price fell fast recently (oversold)", "Trading volume is low"],
     "a": 1, "e": "RSI scores recent price moves from 0 to 100. Under 30 is often called oversold, over 70 overbought."},
    {"q": "Quiz: A 0.1% fee on a $1,000 trade costs...",
     "o": ["$0.10", "$1", "$10"],
     "a": 1, "e": "0.1% of $1,000 is $1. Buying and selling costs it twice, and many trades add up fast."},
    {"q": "Quiz: What is 'buy and hold'?",
     "o": ["Buying and selling every day", "Buying once and keeping it", "Only buying after a big drop"],
     "a": 1, "e": "Buy and hold means buying once and keeping it. Any active strategy has to beat it after fees to be worth it."},
    {"q": "Quiz: What is a stop-loss for?",
     "o": ["Selling automatically to limit a loss", "Stopping the exchange from charging fees", "Buying more when the price falls"],
     "a": 0, "e": "A stop-loss sells automatically if the price falls to a level you chose, so one bad trade can't grow too big."},
    {"q": "Quiz: What does 'volatility' mean?",
     "o": ["How much the price swings", "How many people own a coin", "How fast a network is"],
     "a": 0, "e": "Volatility is how much the price swings. More volatility means bigger possible gains and bigger possible losses."},
]


# ---------------------------------------------------------------- Onboarding

def coin_keyboard(level):
    names = list(COINS)
    return buttons([[(c, f"c:{level}:{c}") for c in names[:4]],
                    [(c, f"c:{level}:{c}") for c in names[4:]],
                    [("All of them", f"c:{level}:ALL")]])


def guide_text(level, coin):
    picked = list(COINS) if coin == "ALL" else [coin]
    coins = "\n".join("• " + COINS[c] for c in picked)
    return (f"✅ Here's your starter guide\n\n{TIPS[level]}\n\n"
            f"About {'the coins we follow' if coin == 'ALL' else coin}:\n{coins}\n\n"
            "📚 Free beginner course: type /lessons. New lessons Mon, Wed and Fri in the channel.\n"
            "Type /help any time to see what else I can do.\n\n" + DISCLAIMER)


def on_message(msg):
    chat = msg.get("chat", {})
    if chat.get("type") != "private":
        return  # only answer people in a private chat
    text = (msg.get("text") or "").strip()
    cmd = text.split()[0].split("@")[0].lower() if text.startswith("/") else ""
    cid = chat["id"]
    if cmd == "/start" and text.split()[-1] == "lessons":
        api("sendMessage", chat_id=cid, text=lessons_list(), disable_web_page_preview="true")
    elif cmd == "/start":
        api("sendMessage", chat_id=cid, text=(
            "👋 Welcome to Daily Crypto Moves!\n\n"
            "Two quick questions so I can point you to what's most useful.\n\n"
            "1/2: How much experience do you have with crypto?"),
            reply_markup=buttons([[(label, f"x:{key}")] for key, label in LEVELS.items()]))
    elif cmd == "/lessons":
        api("sendMessage", chat_id=cid, text=lessons_list(), disable_web_page_preview="true")
    elif cmd == "/glossary":
        api("sendMessage", chat_id=cid, text=GLOSSARY)
    elif cmd == "/coins":
        api("sendMessage", chat_id=cid, text="🪙 The coins we follow\n\n" + "\n\n".join(COINS.values()))
    elif cmd == "/about":
        api("sendMessage", chat_id=cid, text=ABOUT, disable_web_page_preview="true")
    else:
        api("sendMessage", chat_id=cid, text=HELP, disable_web_page_preview="true")


def on_callback(cb):
    data = cb.get("data") or ""
    msg = cb.get("message") or {}
    api("answerCallbackQuery", callback_query_id=cb["id"])
    if not msg:
        return
    where = {"chat_id": msg["chat"]["id"], "message_id": msg["message_id"]}
    parts = data.split(":")
    if parts[0] == "x" and len(parts) == 2 and parts[1] in LEVELS:
        api("editMessageText", **where,
            text=f"Got it: {LEVELS[parts[1]]}.\n\n2/2: Which coin are you most curious about?",
            reply_markup=coin_keyboard(parts[1]))
    elif parts[0] == "c" and len(parts) == 3 and parts[1] in LEVELS and (parts[2] in COINS or parts[2] == "ALL"):
        api("editMessageText", **where, text=guide_text(parts[1], parts[2]),
            disable_web_page_preview="true",
            reply_markup=buttons([[("📈 Open the channel", CHANNEL_URL)]]))


def setup_profile():
    """Command menu and the texts people see before pressing Start. Safe to repeat."""
    api("setMyCommands", commands=[
        {"command": "start", "description": "Personal starter guide"},
        {"command": "lessons", "description": "Free beginner trading course"},
        {"command": "glossary", "description": "Crypto terms in plain words"},
        {"command": "coins", "description": "The coins we follow"},
        {"command": "about", "description": "What Daily Crypto Moves is"},
        {"command": "help", "description": "What I can help with"},
    ])
    api("setMyShortDescription", short_description=(
        "Daily crypto updates on 7 major coins, made simple. Free. Not financial advice."))
    api("setMyDescription", description=(
        "Welcome to Daily Crypto Moves 👋\n\nPress Start, answer 2 quick questions and get a personal "
        "starter guide: key crypto terms explained, the coins we follow, and how to read the daily updates.\n\n"
        "Free. No paid signals. Not financial advice."))


# ---------------------------------------------------------------- Weekly poll

def load_state():
    try:
        return json.load(open(STATE))
    except Exception:
        return {}


def local_now():
    try:
        return datetime.now(ZoneInfo(os.environ.get("RECAP_TZ") or "Europe/Berlin"))
    except Exception:
        return datetime.now()


def save_state(state):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    json.dump(state, open(STATE, "w"), indent=1)


def due(now, days, at):
    hh, mm = at.split(":")
    return now.weekday() in days and (now.hour, now.minute) >= (int(hh), int(mm))


def _series_post(state_key, items, days, at, render, tags, silent=False):
    """Post the next item of a series on the given weekdays after `at` (once a day).
    render(i, item) returns (headline, body); both are plain text and get HTML-escaped here."""
    now = local_now()
    state = load_state()
    today = now.strftime("%Y-%m-%d")
    if state.get(f"last_{state_key}_date") == today or not due(now, days, at):
        return
    i = state.get(f"{state_key}_next", 0) % len(items)
    head, body = render(i, items[i])
    handle = CHANNEL_URL.rsplit("/", 1)[-1]
    text = (f"<b>{html.escape(head, quote=False)}</b>\n\n{html.escape(body, quote=False)}\n\n"
            f"🔁 <i>Know someone learning crypto? Forward this to them.</i>\n"
            f"📲 @{handle} · {tags}\n"
            "Not financial advice.")
    msg = api("sendMessage", chat_id=CHANNEL_ID, text=text, parse_mode="HTML",
              disable_web_page_preview="true", disable_notification="true" if silent else None)
    if msg:
        print(f"{state_key} {i + 1} posted.")
        state[f"last_{state_key}_date"] = today
        state[f"{state_key}_next"] = i + 1
        if state_key == "lesson":
            state.setdefault("lesson_posts", {})[str(i + 1)] = msg["message_id"]
        save_state(state)


def maybe_lesson():
    """Evening content mix (default 18:00): lessons Mon/Wed/Fri, coin profile Tue, myth vs fact Thu."""
    if not CHANNEL_ID or os.environ.get("LESSONS", "").lower() == "off":
        return
    from lessons import LESSONS, COIN_PROFILES, MYTHS
    at = os.environ.get("LESSON_TIME") or "18:00"
    days = [int(d) for d in (os.environ.get("LESSON_DAYS") or "0,2,4").split(",")]
    _series_post("lesson", LESSONS, days, at,
                 lambda i, x: (f"📚 Lesson {i + 1}/{len(LESSONS)} · {x[0]}", x[1]),
                 "#CryptoLesson")
    _series_post("coin", COIN_PROFILES, [1], at,
                 lambda i, x: (f"🪙 Coin spotlight · {x[0]}", x[1]), "#CoinSpotlight", silent=True)
    _series_post("myth", MYTHS, [3], at,
                 lambda i, x: ("🧐 Myth or fact?", f"❌ Myth: \"{x[0]}\"\n\n✅ Fact: {x[1]}"),
                 "#MythOrFact", silent=True)


SHARE_POSTS = [
    "🤝 Know someone who's curious about crypto?\n\nDaily Crypto Moves is free: daily market updates on 7 major coins, "
    "a free beginner course 3 times a week, and a weekly quiz.\n\nShare this link with them: {url}",
    "📚 New here? The free beginner course covers exchanges, fees, order types, risk, charts, indicators and scams, "
    "in plain words.\n\nType /lessons in a private chat with me to see every lesson so far: {start}\n\n"
    "Enjoying it? Forward this post to a friend: {url}",
]


def maybe_share_post():
    """Every Saturday at noon, a short invite post people can forward."""
    # Off by default since Dec 10: subscribers already follow the channel, so the "share" ask
    # now sits in the footer of every lesson instead. SHARE_POSTS=on brings it back.
    if not CHANNEL_ID or os.environ.get("SHARE_POSTS", "").lower() != "on":
        return
    now = local_now()
    state = load_state()
    year, week, _ = now.isocalendar()
    week_id = f"{year}-W{week:02d}"
    if state.get("last_share_week") == week_id or not due(now, [5], "12:00"):
        return
    me = api("getMe") or {}
    start = f"https://t.me/{me['username']}?start=lessons" if me.get("username") else CHANNEL_URL
    text = SHARE_POSTS[week % len(SHARE_POSTS)].format(url=CHANNEL_URL, start=start)
    if api("sendMessage", chat_id=CHANNEL_ID, text=text, disable_web_page_preview="true"):
        print("Share post sent.")
        state["last_share_week"] = week_id
        save_state(state)


CHANNEL_DESCRIPTION = (
    "Daily crypto market updates on Bitcoin, Ethereum, Solana, XRP, BNB, Dogecoin and Cardano: charts, "
    "indicators, a free beginner trading course and weekly quizzes. Free. Not financial advice."
)


def maybe_channel_description():
    state = load_state()
    if not CHANNEL_ID or state.get("description") == CHANNEL_DESCRIPTION:
        return
    if api("setChatDescription", chat_id=CHANNEL_ID, description=CHANNEL_DESCRIPTION) is not None:
        print("Channel description updated.")
        state["description"] = CHANNEL_DESCRIPTION
        save_state(state)


def lessons_list():
    from lessons import LESSONS
    posted = load_state().get("lesson_posts", {})
    lines = ["📚 Free crypto course", ""]
    for n, (title, _) in enumerate(LESSONS, 1):
        mid = posted.get(str(n))
        handle = CHANNEL_URL.rsplit("/", 1)[-1]
        lines.append(f"{n}. {title}" + (f": https://t.me/{handle}/{mid}" if mid else " (coming soon)"))
    lines += ["", "New lessons Monday, Wednesday and Friday evenings, coin spotlights on Tuesday, myth or fact on Thursday."]
    return "\n".join(lines)


GROUP_LOCK_VERSION = 1


def maybe_lock_group():
    """Only admins may write in the channel's linked discussion group (Angelos, Dec 8)."""
    state = load_state()
    if not CHANNEL_ID or state.get("group_lock") == GROUP_LOCK_VERSION:
        return
    group = (api("getChat", chat_id=CHANNEL_ID) or {}).get("linked_chat_id")
    if not group:
        return  # no discussion group linked
    perms = {k: False for k in (
        "can_send_messages", "can_send_audios", "can_send_documents", "can_send_photos", "can_send_videos",
        "can_send_video_notes", "can_send_voice_notes", "can_send_polls", "can_send_other_messages",
        "can_add_web_page_previews", "can_change_info", "can_invite_users", "can_pin_messages",
        "can_manage_topics")}
    if api("setChatPermissions", chat_id=group, permissions=perms,
           use_independent_chat_permissions="true") is not None:
        print("Discussion group locked: only admins can write.")
        state["group_lock"] = GROUP_LOCK_VERSION
        save_state(state)
    else:
        print("Could not lock the discussion group: the assistant needs admin rights there (Ban users).")


def record_members():
    """Save the channel's subscriber count (a number only) once an hour, to track growth."""
    state = load_state()
    hour = local_now().strftime("%Y-%m-%d %H:00")
    if not CHANNEL_ID or state.get("members_at") == hour:
        return
    n = api("getChatMemberCount", chat_id=CHANNEL_ID)
    if isinstance(n, int):
        print(f"Channel subscribers: {n}")
        history = state.setdefault("members_daily", {})
        history[hour[:10]] = n
        state.update(members=n, members_at=hour)
        save_state(state)


def maybe_weekly_poll():
    if not CHANNEL_ID or os.environ.get("COMMUNITY_POLLS", "").lower() == "off":
        return
    try:
        tz = ZoneInfo(os.environ.get("RECAP_TZ") or "Europe/Berlin")
    except Exception:
        tz = None
    now = datetime.now(tz)
    day = int(os.environ.get("POLL_DAY") or 6)
    hh, mm = (os.environ.get("POLL_TIME") or "18:00").split(":")
    year, week, _ = now.isocalendar()
    week_id = f"{year}-W{week:02d}"
    state = load_state()
    if state.get("last_poll_week") == week_id or now.weekday() != day \
            or (now.hour, now.minute) < (int(hh), int(mm)):
        return
    p = POLLS[week % len(POLLS)]
    extra = {"type": "quiz", "correct_option_id": p["a"], "explanation": p["e"]} if "a" in p else {}
    if api("sendPoll", chat_id=CHANNEL_ID, question=p["q"], options=[{"text": o} for o in p["o"]], is_anonymous="true",
           disable_notification="true", **extra):
        print("Weekly poll posted.")
        state["last_poll_week"] = week_id
        os.makedirs(os.path.dirname(STATE), exist_ok=True)
        json.dump(state, open(STATE, "w"), indent=1)


# ---------------------------------------------------------------- Modes

def listen(seconds):
    end = time.time() + seconds
    if not TOKEN:
        time.sleep(max(0, end - time.time()))
        return
    for job in (record_members, maybe_lock_group, maybe_update_welcome, maybe_weekly_poll, maybe_lesson, maybe_share_post, maybe_channel_description):
        try:
            job()
        except Exception as e:
            print(f"{job.__name__} failed: {type(e).__name__}")
    setup_profile()
    offset, handled = None, 0
    while (left := end - time.time()) > 1:
        wait = int(min(50, left))
        updates = api("getUpdates", _wait=wait + 10, offset=offset, timeout=wait,
                      allowed_updates=["message", "callback_query"])
        if updates is None:
            time.sleep(min(10, max(0, end - time.time())))
            continue
        for u in updates:
            offset = u["update_id"] + 1
            try:
                if "message" in u:
                    on_message(u["message"])
                elif "callback_query" in u:
                    on_callback(u["callback_query"])
                handled += 1
            except Exception as e:
                print(f"Could not answer one update: {type(e).__name__}")
    if offset is not None:  # tell Telegram these updates are done
        api("getUpdates", offset=offset, timeout=0)
    print(f"Answered {handled} chat updates.")


def set_photo(path):
    """Upload a new channel profile picture (needs the "Change channel info" admin right)."""
    if not (TOKEN and CHANNEL_ID):
        sys.exit("Missing TELEGRAM_BOT_TOKEN or TELEGRAM_CHANNEL_ID secret.")
    boundary = "----dcm" + str(int(time.time()))
    body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"chat_id\"\r\n\r\n{CHANNEL_ID}\r\n"
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"photo\"; filename=\"photo.png\"\r\n"
            "Content-Type: image/png\r\n\r\n").encode() + open(path, "rb").read() + f"\r\n--{boundary}--\r\n".encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/setChatPhoto", data=body,
                                 headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            ok = json.loads(r.read().decode()).get("ok")
    except Exception as e:
        ok = False
        print(f"Telegram setChatPhoto failed: {type(e).__name__}")
    print("Channel photo updated." if ok else
          "Channel photo NOT updated: give the admin the 'Change channel info' right, or set it by hand.")


WELCOME_VERSION = 2


def welcome_buttons():
    me = api("getMe") or {}
    u = me.get("username")
    if not u:
        return None
    return buttons([[("🚀 Start here", f"https://t.me/{u}?start=welcome")],
                    [("📚 Free course", f"https://t.me/{u}?start=lessons")]])


def maybe_update_welcome():
    """Bring the pinned welcome post up to date (text and buttons), once per WELCOME_VERSION."""
    state = load_state()
    if not CHANNEL_ID or state.get("welcome_version") == WELCOME_VERSION:
        return
    pinned = (api("getChat", chat_id=CHANNEL_ID) or {}).get("pinned_message") or {}
    markup = welcome_buttons()
    if not markup:
        return
    if (pinned.get("text") or "").strip() == WELCOME_POST.strip():
        ok = True  # already up to date
    elif (pinned.get("text") or "").startswith("👋 Welcome to Daily Crypto Moves"):
        ok = api("editMessageText", chat_id=CHANNEL_ID, message_id=pinned["message_id"], text=WELCOME_POST,
                 reply_markup=markup, disable_web_page_preview="true")
        print("Welcome post updated." if ok else "Could not update the welcome post.")
    else:
        msg = api("sendMessage", chat_id=CHANNEL_ID, text=WELCOME_POST, reply_markup=markup,
                  disable_web_page_preview="true")
        ok = bool(msg)
        if msg:
            print("Welcome post sent.")
            api("pinChatMessage", chat_id=CHANNEL_ID, message_id=msg["message_id"])
    if ok:
        state["welcome_version"] = WELCOME_VERSION
        save_state(state)


def welcome():
    if not (TOKEN and CHANNEL_ID):
        sys.exit("Missing TELEGRAM_BOT_TOKEN or TELEGRAM_CHANNEL_ID secret.")
    rows = welcome_buttons() or buttons([[("📚 Daily Crypto Moves", CHANNEL_URL)]])
    msg = api("sendMessage", chat_id=CHANNEL_ID, text=WELCOME_POST, reply_markup=rows,
              disable_web_page_preview="true")
    if not msg:
        sys.exit("The welcome post was not sent. Check that the channel admin rights include Post messages.")
    print("Welcome post sent.")
    if api("pinChatMessage", chat_id=CHANNEL_ID, message_id=msg["message_id"]) is None:
        print("Could not pin it: pin it by hand in Telegram (long-press the post, then Pin).")
    else:
        print("Welcome post pinned.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--listen", type=int, metavar="SECONDS")
    ap.add_argument("--welcome", action="store_true")
    ap.add_argument("--photo", metavar="PNG")
    args = ap.parse_args()
    if args.photo:
        set_photo(args.photo)
    elif args.welcome:
        welcome()
    elif args.listen:
        listen(args.listen)
    else:
        ap.print_help()
