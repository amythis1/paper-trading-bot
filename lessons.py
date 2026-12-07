"""
Free beginner course for the Daily Crypto Moves channel, posted in order by community.py
(Mon, Wed and Fri evenings by default). Plain language, no promises, no product pushing.
Each lesson: (title, body). Keep every lesson under ~1,500 characters.
"""

LESSONS = [
    ("What is a crypto exchange?",
     "An exchange is a website or app where you buy and sell crypto with euros or dollars, like a currency "
     "exchange office but online and open 24/7.\n\n"
     "Two main kinds:\n"
     "• Centralized exchanges (a company holds your coins while they're on the platform). Easy to start, "
     "but you must trust the company.\n"
     "• Decentralized exchanges (you trade from your own wallet). More control, more responsibility.\n\n"
     "What to check before you sign up:\n"
     "1. Is it licensed or registered in your country? In the EU, look for a MiCA licence.\n"
     "2. What are the fees per trade and to withdraw?\n"
     "3. Does it offer two-factor login (2FA)?\n\n"
     "Tip: start with a small amount you're fine losing while you learn how everything works."),

    ("Trading fees: the silent cost",
     "Every trade costs a fee, usually 0.1% to 0.6% on big exchanges, sometimes more in simple 'buy' apps.\n\n"
     "Example with a 0.1% fee:\n"
     "• Buy $1,000 of BTC: $1 fee\n"
     "• Sell it again: about $1 more\n"
     "So a round trip costs about 0.2%. The price must rise at least 0.2% before you make anything.\n\n"
     "Now imagine 5 round trips a day: that's about 1% a day in fees. That's why many fast strategies lose "
     "money even when their idea is right.\n\n"
     "Also watch out for:\n"
     "• The spread: the gap between the buy and sell price\n"
     "• Withdrawal fees when you move coins out\n\n"
     "Rule of thumb: the more often you trade, the more fees matter."),

    ("Market, limit and stop orders",
     "Three order types cover almost everything:\n\n"
     "🟢 Market order: buy or sell now at the best available price. Fast, but the price can slip a little.\n\n"
     "🟡 Limit order: buy or sell only at your price or better. Example: 'buy BTC only if it drops to $60,000'. "
     "It may never fill if the price never gets there. Often cheaper fees (maker fee).\n\n"
     "🔴 Stop-loss order: sells automatically if the price falls to a level you set, to limit a loss. "
     "Example: you buy at $100 and set a stop at $92, so the most you plan to lose is about 8%.\n\n"
     "Beginners often use market orders for everything. Learning limit and stop orders is one of the "
     "easiest ways to trade more calmly."),

    ("Risk management: the 1% rule",
     "Professional traders care more about how much they can lose than how much they can win.\n\n"
     "The 1% rule: don't risk more than 1 to 2% of your trading money on a single trade.\n\n"
     "Example: you have $500.\n"
     "• 1% = $5 maximum loss per trade\n"
     "• If you buy at $100 with a stop-loss at $95 (5% away), your position should be about $100, "
     "not all $500.\n\n"
     "Why? Even good strategies have losing streaks. With 1% risk, 10 losses in a row cost about 10%. "
     "With 'all in' trades, 2 or 3 bad trades can wipe out the account.\n\n"
     "Other basics:\n"
     "• Only use money you can afford to lose\n"
     "• Avoid leverage while learning\n"
     "• Decide your exit before you enter"),

    ("How to read a candlestick chart",
     "Most crypto charts use candles. Each candle shows one time period (for example 1 hour or 1 day).\n\n"
     "• Body: from the opening price to the closing price\n"
     "• 🟢 Green: it closed higher than it opened\n"
     "• 🔴 Red: it closed lower than it opened\n"
     "• Wicks (thin lines): the highest and lowest price in that period\n\n"
     "What to look at first:\n"
     "1. The trend: are the candles mostly going up, down or sideways?\n"
     "2. Long wicks: the price tried to go somewhere and got pushed back\n"
     "3. The time frame: a 5-minute chart is mostly noise; daily charts show the bigger picture\n\n"
     "Practice: open a daily BTC chart and describe the last 10 candles in your own words."),

    ("Moving averages explained",
     "A moving average (MA) is the average price over the last N periods. It smooths out the noise so you "
     "can see the trend.\n\n"
     "• MA 9 or 21: fast, follows the price closely\n"
     "• MA 50 or 200: slow, shows the long-term trend\n\n"
     "Common signals traders watch:\n"
     "• Price above the MA 200: long-term uptrend\n"
     "• Fast MA crosses above slow MA: a 'golden cross', often read as bullish\n"
     "• Fast MA crosses below slow MA: a 'death cross', often read as bearish\n\n"
     "The catch: moving averages are always late, because they use past prices. In sideways markets they "
     "give many false signals, and each one costs fees.\n\n"
     "In our daily post you can see how MA strategies are actually doing, losses included."),

    ("RSI: overbought and oversold",
     "RSI (Relative Strength Index) scores how strongly the price moved recently, from 0 to 100.\n\n"
     "• Above 70: 'overbought', the price rose fast\n"
     "• Below 30: 'oversold', the price fell fast\n"
     "• Around 50: neutral\n\n"
     "A classic idea: buy when RSI drops under 30, sell when it goes over 70.\n\n"
     "Careful: in a strong trend RSI can stay over 70 or under 30 for a long time. 'Oversold' can get "
     "much more oversold. That's why many traders only use RSI together with the trend (for example, "
     "only buying RSI dips when the price is above its MA 200).\n\n"
     "RSI is a thermometer, not a crystal ball."),

    ("Support and resistance",
     "Support is a price level where buyers often step in and the fall stops. Resistance is a level where "
     "sellers often appear and the rise stalls.\n\n"
     "How to find them:\n"
     "• Look for prices where the chart turned around several times\n"
     "• Round numbers (like $100,000 BTC) often act as support or resistance\n\n"
     "What traders do with them:\n"
     "• Place stop-losses just below support\n"
     "• Take profits near resistance\n"
     "• Watch for a 'breakout': when the price closes clearly above resistance, that level often turns into "
     "new support\n\n"
     "These are zones, not exact lines. Give them some room."),

    ("Spotting crypto scams",
     "Crypto attracts scammers because payments can't be reversed. Red flags:\n\n"
     "🚩 Guaranteed profits or 'risk-free' returns\n"
     "🚩 Someone messages you first offering to trade for you or 'recover' lost funds\n"
     "🚩 Pressure to act now ('only 2 spots left')\n"
     "🚩 Requests for your seed phrase, password or 2FA code. Nobody legit ever needs these.\n"
     "🚩 Fake support accounts and look-alike websites\n"
     "🚩 Paid 'VIP signal' groups showing screenshots of huge wins\n\n"
     "Simple habits:\n"
     "• Type exchange addresses yourself, don't click links in DMs\n"
     "• Turn on 2FA everywhere\n"
     "• If it sounds too good to be true, it is\n\n"
     "This channel will never DM you asking for money or offer paid signals."),

    ("Wallets and keeping your coins safe",
     "A wallet holds the keys that control your crypto.\n\n"
     "• Exchange account: the exchange holds the keys. Convenient, but if the exchange fails or is hacked, "
     "your coins can be at risk. 'Not your keys, not your coins.'\n"
     "• Software wallet: an app on your phone or computer. You hold the keys.\n"
     "• Hardware wallet: a small device that keeps keys offline. Safest for larger, long-term amounts.\n\n"
     "Your seed phrase (12 or 24 words) is the master key:\n"
     "• Write it on paper, keep it offline\n"
     "• Never type it into a website or share it with anyone\n"
     "• Anyone with it can take everything\n\n"
     "Many people keep small trading amounts on an exchange and the rest in their own wallet."),

    ("Volatility: why crypto moves so much",
     "Volatility means how much the price swings. Crypto is far more volatile than stocks: moves of 5 to 10% "
     "in a day are normal for many coins, and smaller coins can move much more.\n\n"
     "Why?\n"
     "• Trading never stops, 24/7\n"
     "• Smaller markets, so big orders move the price\n"
     "• News, social media and leverage amplify moves\n\n"
     "What it means for you:\n"
     "• Big possible gains come with big possible losses\n"
     "• Use smaller positions on more volatile coins\n"
     "• Wider stop-losses are needed, otherwise normal noise stops you out\n\n"
     "In our daily post, compare the 24h moves of BTC and DOGE: you'll see the difference."),

    ("Trend following vs. buy the dip",
     "Two opposite ideas, both popular:\n\n"
     "📈 Trend following: buy when the price is already rising (breakouts, MA crossovers), sell when the "
     "trend breaks. Works well in strong trends, gets chopped up in sideways markets.\n\n"
     "📉 Mean reversion / buy the dip: buy after a sharp fall (for example RSI under 30), sell when the "
     "price bounces back. Works in ranges, can be painful in a crash.\n\n"
     "No strategy wins in every market. That's why we track several side by side and always compare them "
     "with simply buying and holding.\n\n"
     "Question to ask about any strategy: does it beat buy and hold after fees, over months?"),

    ("Why most day traders lose money",
     "Studies from several countries keep finding the same thing: most people who day-trade lose money over "
     "time. Common reasons:\n\n"
     "• Fees and spreads eat small gains\n"
     "• Overtrading out of boredom or excitement\n"
     "• Cutting winners early and holding losers too long\n"
     "• Revenge trading after a loss\n"
     "• Leverage turning small mistakes into big ones\n\n"
     "What helps:\n"
     "• A written plan: entry, exit, stop-loss, position size\n"
     "• A trading journal, including the losses\n"
     "• Testing a strategy with simulated money before using real money\n"
     "• Fewer, better trades\n\n"
     "Being honest about the odds is the first step to beating them."),

    ("Your trading plan in 5 lines",
     "Before any trade, write down:\n\n"
     "1. Why: what's the reason for this trade? (e.g. 'price broke above resistance')\n"
     "2. Entry: at what price do I buy?\n"
     "3. Stop-loss: where am I wrong, and do I sell?\n"
     "4. Target: where do I take profit?\n"
     "5. Size: how much, so that hitting the stop costs at most 1 to 2% of my account?\n\n"
     "If you can't fill in all 5, don't take the trade.\n\n"
     "After the trade, note the result and one lesson. After 20 trades, read your notes: patterns "
     "will jump out."),

    ("Crypto and taxes: the basics",
     "Crypto profits are usually taxable, and rules differ a lot by country.\n\n"
     "Example, Germany (private individuals, rules may change):\n"
     "• Coins held longer than 1 year: gains are generally tax-free\n"
     "• Sold within 1 year: gains count as private sales income; total yearly gains under €1,000 are tax-free\n\n"
     "Everywhere:\n"
     "• Keep records of every buy, sell, date and price\n"
     "• Swapping one coin for another can count as a sale\n"
     "• Most exchanges let you export your trade history\n\n"
     "This is general information, not tax advice. Check your country's rules or ask a tax advisor."),

    ("Course recap: 10 rules to remember",
     "1. Only use money you can afford to lose\n"
     "2. Fees matter more the more you trade\n"
     "3. Use limit orders and stop-losses\n"
     "4. Risk 1 to 2% per trade, not your whole account\n"
     "5. Read the trend on a higher time frame first\n"
     "6. Indicators are thermometers, not crystal balls\n"
     "7. Nobody legit asks for your seed phrase\n"
     "8. Guaranteed profits = scam\n"
     "9. Always compare with simply buying and holding\n"
     "10. Keep a journal and learn from losses\n\n"
     "That's the end of the beginner course. It starts again from lesson 1 for new members, so feel free to "
     "share the channel with a friend who's starting out."),
]
