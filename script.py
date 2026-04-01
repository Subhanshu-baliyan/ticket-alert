import requests
import time
import os
from bs4 import BeautifulSoup

URL = "https://shop.royalchallengers.com/ticket"

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

MODE = os.getenv("MODE", "once")  # loop (local) / once (render)
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "30"))

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

UNAVAILABLE = ["sold out", "not available", "coming soon"]
AVAILABLE_HINTS = ["buy", "book", "tickets", "select seats", "csk"]


def send_telegram(msg):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": msg
    }
    requests.post(url, data=data)


def check_ticket():
    r = requests.get(URL, headers=HEADERS, timeout=15)
    text = r.text.lower()
    if any(x in text for x in UNAVAILABLE):
        return False

    return any(x in text for x in AVAILABLE_HINTS)


def run_once():
    print("Checking...")
    if check_ticket():
        msg = f"""🔥 RCB Match Tickets Are Live!

Book now:
{URL}
"""
        send_telegram(msg)
        print("Notification sent!")
        return True
    print("Not live yet")
    return False


def main():
    if MODE == "loop":
        while True:
            try:
                if run_once():
                    break
            except Exception as e:
                print("Error:", e)
            time.sleep(CHECK_INTERVAL)
    else:
        run_once()


if __name__ == "__main__":
    main()
