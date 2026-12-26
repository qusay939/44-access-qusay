
#!/usr/bin/env python3
import time
import requests

# 44numbers
LOGIN_URL = "https://44numbers.com/api/auth/login"
LIVE_URL = "https://44numbers.com/api/symphony/live"
EMAIL = "qusay@gmail.com"
PASSWORD = "qusay@gmail.com"

# Telegram
BOT_TOKEN = "9113029947:AAH1UMes_TWwsRGwiCC4ilqeKtkmdGEmnRU"
CHAT_ID = "-5413245863"

# Telegram proxies
PROXY_AUTH = "zlscvxxz:xo40uv3d9r0x"
PROXIES = [
    "45.38.107.97:6014",
    "198.46.161.42:5092",
    "38.154.185.97:6370",
    "64.137.10.153:5803",
]

TOP = 150
OUT_FILE = "top_apps.txt"
EVERY_MINUTES = 5

# Excluded applications
EXCLUDED = {
    name.strip().casefold()
    for name in """
tiktok
whatsapp
apple
Qsms
Weex
MyDisney
United States - OnNet (1240348XXXX)
NXCOMM
OnlyBets
betPawa
United Kingdom - Mobile - Others (44787307XXXX)
Edenred
Klarna
ONLYFANS
SIBWELLNESS
Payoneer
WorldFirst
Ourbit
GoFundMe
Lark
SMSAUTH
AliSMS
Sinch
Verify
Info
GRINDR
SinchVerify
WELTRADE
iATSMS
TWVerify
AUTHMSG
United Kingdom - Mobile - Vodafone (44778620XXXX)
Tencent
facebook
uber
Fastoo
DSH
Fjord Line
D&G
PZePUAP
InteractiveBrokers
PWC
Athena
POKERDOM
ONSLVE
Msport
MegaSpin
SpinClub
BONUSVIP
BIGWINS
EKEK
Microsoft
Prof01
WAVE
Shell Go
PUCBR
LUCKYWIN
VIPtipp1
RhineClub
IronLoop
GoldJack
DEI
OFBANK
Banque Misr
PGUVERCINI
XING
Vexo
Fantrie
Wheat
Yandex.Taxi
shein
SUN LIFE PH
ABM-TV RL
Parimatch
WowVip
Royal
ZARAONLINE
AUTOPILOT
SmartLife
WesternU
Simsinos
TAOVIP
IVI
Paysera
DE ALG
Finfrog
Junkbuster
iara
N1 Casino
Blizzard
iTwnty4
OpenTable
WELCOME
Netease
BFM
Tiger
fugufeng
CAMPER
Jooble
Jugabet
Sunday
Fuse Energy
CASHXPRESS
KuraimiBnk
Lusha
CIB
EasyPark
RollCasino
Xooloo
Lalamove
DUOSEC
Jaco
RedotPay
Getaround
ACS Courier
ALMA
Advanzia
AnnoAnno
PROFESOR
Mostbet
viber
yango
HSBC
1xbet
Samsung
ShopBack
MAILCHIMP
Faberlic
Wildberries
VK.COM
Megoogoo
Douyin
EZVIZ
Intent
THY OTP
SLEEPER
TK OTP
ParkMobile
AEROFLOT
DBS Bank
Yandex.Eda
Duolingo
Docusign
Vinted
RAZER
UPSPkgInfo
Agoda
MailRu
AnswerCoUk
ArabBank
Wise
SKRILL
LDM
jolgo.kg
bn.by
BoostWin
TravelInfo
Maxim
Lenovo
OZON.ru
SumSub
TKTMASTER
Garmin
Uphold EP
VERCEL
GRAVIRA
METAOTP
Yahoo
Yandex.Arm
CANBNK
Alibaba
Keeta
SUPERPROF
Air France
Vantage
FWD LIFE PH
Steam
SKILLZ
KrisFlyer
NewPort
VFS
SBIBNK
TK INFO
Etsy
Coinbase
Herbalife
nlstar.com
FedEx
OLX
SINSAY
Airlink
CloudOTP
FARFETCH
AvaTrade
huawei
1win
kakaotalk
temu
yandex
galaxy
max
melbet
amex
discord
tinder
gochat
indrive
transfast
google
ding
chatgpt
wechat
amazon
mocamoca
yandexgo
twitch
paypal
byteplus
pinduoduo
grab
msverify
snapchat
telegram
airbnb
binance
bolt
alipay
doctolib
tiktok ads
pin-up
maribank
shopee
spaylaterph
capcut
emirates
pegasus
imo
infosms
lazada
sporty
netflix
dola
bwsms
twilio
shopeepay
truecaller
foodpanda
yallaludo
bumble
openai
pinterest
xiaomi
ebay
datech
tranglo
glovo
xapp
didi
smsung
nekohealth
spaylater
atome
paripesa
signal
linebet
bereal
pinco
ajetinfo
bybit
honor
monopolygo
revolut
botim
bigo
fedbnk
badoo
pubgm
rednote
xbet.com
stripelink
jia
autodesk
bitget
stripe
dhl
bet
betwinner
spinjam
okx
adobe
qtrairways
sendwave
visa
hcloud
foodpandamm
koronapay
transfergo
mexc
remitly
booking
greengsm
ubereatsbd
win.team
t-bank
disneyplus
megapari
plntyoffish
okta
fortuna
heetch
tcellwifi
wix
casino&you
airfrance
bingx
exness
tkinfo
wolt
instagram
talabat
bip
paripulse
oppo
samsungmm
xcasino
alrajhibank
supercell
mastercard
tbauth
claude
linkedin
pinsms
monopoly go
ajet info
neko health
x app
22bet
1xbet.com
1win.team
Green GSM
1A-TRAVEL
WHATNOT
SMS
TANGO
Omnisend
Luckin MY
SPOTIFY
Bizbet
SLACK
QTR Airways
""".splitlines()
    if name.strip()
}


def fetch_top():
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

    active = [
        a for a in apps
        if a[3] > 0
        and a[1].strip().casefold() not in EXCLUDED
    ]

    active.sort(
        key=lambda a: (a[3], a[2]),
        reverse=True
    )

    return active[:TOP]


def telegram(method, **data):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/{method}"

    for address in PROXIES:
        proxy = f"socks5h://{PROXY_AUTH}@{address}"

        try:
            response = requests.post(
                url,
                json=data,
                proxies={"https": proxy},
                timeout=30
            )

            if not response.ok:
                print(f"[{address}] HTTP: {response.status_code}")
                print(f"Response: {response.text[:500]}")
                continue

            try:
                reply = response.json()
            except ValueError:
                print(f"[{address}] Invalid JSON")
                continue

        except requests.RequestException as e:
            print(f"[{address}] Connection error: {type(e).__name__}")
            continue

        if not reply.get("ok"):
            raise RuntimeError(
                f"Telegram {method} failed: {reply.get('description')}"
            )

        return reply["result"]

    raise RuntimeError("Telegram failed on all proxies")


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
        IndexError
    ) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
