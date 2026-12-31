
#!/usr/bin/env python3
import requests

# 44numbers
LOGIN_URL = "https://44numbers.com/api/auth/login"
LIVE_URL = "https://44numbers.com/api/symphony/live"
EMAIL = "qusay@gmail.com"
PASSWORD = "qusay@gmail.com"

# Telegram
BOT_TOKEN = "9113029947:AAH1UMes_TWwsRGwiCC4ilqeKtkmdGEmnRU"
CHAT_ID = "-5413245863"

TOP = 150
OUT_FILE = "top_apps.txt"
EXCLUDED_FILE = "excludedCLRs.txt"


def load_excluded():
    with open(EXCLUDED_FILE, "r", encoding="utf-8") as f:
        return {
            line.strip().casefold()
            for line in f
            if line.strip()
        }


def fetch_top():
    excluded = load_excluded()
    session = requests.Session()

    session.headers["User-Agent"] = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 Chrome/159.0.0.0 Safari/537.36"
    )

    r = session.post(
        LOGIN_URL,
        json={"email": EMAIL, "password": PASSWORD},
        timeout=30
    )

    if not r.ok:
        raise RuntimeError(
            f"Login failed: HTTP {r.status_code} {r.text[:300]}"
        )

    session.headers["Authorization"] = (
        f"Bearer {r.json()['data']['accessToken']}"
    )

    r = session.get(
        LIVE_URL,
        params={"after": 0},
        timeout=30
    )

    if not r.ok:
        raise RuntimeError(
            f"Fetch failed: HTTP {r.status_code} {r.text[:300]}"
        )

    apps = r.json()["apps"]

    # استبعاد التطبيقات غير النشطة والتطبيقات الموجودة في القائمة
    filtered = [
        a for a in apps
        if a[3] > 0
        and a[1].strip().casefold() not in excluded
    ]

    # ترتيب حسب نشاط آخر دقيقة ثم إجمالي اليوم
    filtered.sort(
        key=lambda a: (a[3], a[2]),
        reverse=True
    )

    return filtered[:TOP]


def telegram(method, **data):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/{method}"

    response = requests.post(
        url,
        json=data,
        timeout=30
    )

    if not response.ok:
        raise RuntimeError(
            f"Telegram HTTP {response.status_code}: {response.text[:500]}"
        )

    try:
        reply = response.json()
    except ValueError:
        raise RuntimeError("Telegram returned invalid JSON")

    if not reply.get("ok"):
        raise RuntimeError(
            f"Telegram {method} failed: {reply.get('description')}"
        )

    return reply["result"]


def find_chat_id():
    for update in reversed(telegram("getUpdates")):
        chat = update.get("message", {}).get("chat", {})

        if chat.get("type") == "private":
            return chat["id"]

    raise RuntimeError("No chat found: send /start to the bot")


def run(chat_id):
    text = "\n".join(
        f"{a[1]} {a[3]}"
        for a in fetch_top()
    ) or "No active apps"

    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write(text + "\n")

    telegram("sendMessage", chat_id=chat_id, text=text)
    print("Sent")


def main():
    chat_id = CHAT_ID or find_chat_id()

    try:
        run(chat_id)

    except (
        requests.RequestException,
        RuntimeError,
        ValueError,
        KeyError,
        IndexError,
        FileNotFoundError
    ) as e:
        print(f"Error: {e}")
        raise


if __name__ == "__main__":
    main()
