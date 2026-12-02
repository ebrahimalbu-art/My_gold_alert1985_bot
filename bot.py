import os
import json
import requests

TOKEN = os.environ["BOT_TOKEN"]
CHAT = os.environ["CHAT_ID"]
UP_PCT = 1.0      # هشدار با افزایش ۱ درصد
DOWN_PCT = 1.0    # هشدار با کاهش ۱ درصد
STATE = "state.json"


def get_price():
    r = requests.get("https://api.gold-api.com/price/XAU", timeout=20)
    r.raise_for_status()
    return float(r.json()["price"])


def send(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": CHAT, "text": text}, timeout=20)


def save(price):
    with open(STATE, "w") as f:
        json.dump({"base": price}, f)


def main():
    price = get_price()
    if not os.path.exists(STATE):
        save(price)
        send(f"ربات فعال شد ✅\nقیمت مبنا: {price:,.2f}")
        return
    base = json.load(open(STATE))["base"]
    change = (price - base) / base * 100
    if change >= UP_PCT:
        send(f"📈 افزایش {change:.2f}٪\nمبنا: {base:,.2f}\nفعلی: {price:,.2f}")
        save(price)
    elif change <= -DOWN_PCT:
        send(f"📉 کاهش {abs(change):.2f}٪\nمبنا: {base:,.2f}\nفعلی: {price:,.2f}")
        save(price)


main()
