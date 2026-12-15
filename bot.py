import os
import time
import threading
import requests
from flask import Flask
import telebot
from telebot import types

TOKEN = os.environ.get("BOT_TOKEN", "9120155639:AAEg_NO2C5fRe7-b7XE38_-bqH_1jEitpK4")
bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is running!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

def keep_alive_ping():
    # Сервер толук ишке киргенче 30 секунд күтөт
    time.sleep(30)
    url = os.environ.get("RENDER_EXTERNAL_URL", "https://nakyl-kep-bot-1.onrender.com")
    while True:
        try:
            res = requests.get(url, timeout=15)
            print(f"Self-ping (5 min): Status {res.status_code}")
        except Exception as e:
            print("Self-ping катасы:", e)
        # 5 мүнөт = 300 секунд
        time.sleep(300)

# 1. Билим жана китеп жөнүндө 20 макал
BILIM_MAKALDAR = [
    "«Билим — түгөнбөс кенч.»",
    "«Билимдүүгө дүйнө жарык, билимсиздин күнү карып.»",
    "«Китеп — билим булагы, билим — өмүр чырагы.»",
    "«Окуу — ийне менен кудук казгандай.»",
    "«Билимдүү миңди жыгат, билимсиз бирди жыгат.»",
    "«Китеп — акылдын азыгы.»",
    "«Билим алсаң — акылга салып ал.»",
    "«Көп окуган көптү билет, көптү көргөн көптү түшүнөт.»",
    "«Билимдин башы — эмгек.»",
    "«Китепсиз үй — жансыз дене.»",
    "«Билим — адамдын канаты.»",
    "«Окугандын көзү ачык, окубагандын көзү жабык.»",
    "«Билимди суудай сиңир, эмгекти тердей төк.»",
    "«Жакшы китеп — жан шерик.»",
    "«Билим алуу — бешиктен кабырга чейин.»",
    "«Билимдүү өлсө да, аты өлбөйт.»",
    "«Акыл — тозбос тон, билим — түгөнбөс кен.»",
    "«Окуунун эрте-кечи жок.»",
    "«Билимдүүнүн сөзү — дары, билимсиздин сөзү — заар.»",
    "«Китеп — үнсүз мугалим.»"
]

# 2. Турмуш жана жашоо жөнүндө 20 накыл сөз
TURMUSH_NAKYL_SOZDER = [
    "«Жашоо — бул велосипед тепкен сыяктуу: тең салмакты сактоо үчүн алдыга жылып турушуң керек.» — Альберт Эйнштейн",
    "«Өзүңдү өзгөртпөй туруп, дүйнөнү өзгөртүү мүмкүн эмес.» — Махатма Ганди",
    "«Биздин эң чоң жеңишибиз — эч качан жыгылбаганыбызда эмес, ар бир жыгылганда кайра турганыбызда.» — Нельсон Мандела",
    "«Максаты айкын адам адашпайт.» — Лев Толстой",
    "«Жашоонун мааниси — ага өзүң берген мааниде.»",
    "«Бүгүнкү күндүн эмгеги — эртеңки турмуштун тиреги.»",
    "«Сабырдын түбү — сары алтын.»",
    "«Жашоодогу эң чоң байлык — ден соолук жана тынчтык.»",
    "«Өткөн күндөн сабак ал, бүгүнкү күн менен жаша, эртеңки күнгө үмүт арт.»",
    "«Адамды сөзүнөн эмес, ишинен тааны.»",
    "«Кыйынчылык — алсызга тоскоол, күчтүүгө тепкич.»",
    "«Жакшылык кыл да, сууга ыргыт — эл билбесе, балык билет.»",
    "«Убакыт артка кайтпайт, ар бир көз ирмемди баалай бил.»",
    "«Жөнөкөйлүк — улуулуктун белгиси.»",
    "«Жашоо — кыска, аны маңыздуу жана жакшы иштер менен толтур.»",
    "«Эмгек — түбү береке.»",
    "«Адамдын көркү — адеп.»",
    "«Жакшы сөз — жан эргитет.»",
    "«Кеңешип кескен бармак оорубайт.»",
    "«Чындык ийилет, бирок сынбайт.»"
]

# 3. Мактоо сөздөр (5 түрдүү)
MAKTOO_SOZDER = [
    "«Сен абдан зээндүү жана эмгекчилсиң! Дайыма ушинтип алдыга умтула бер.» 🌟",
    "«Сенин аракетиң жана кызыгууң сөзсүз чоң ийгиликтерге жеткирет!» 👏",
    "«Билимге умтулган адам ар дайым бир кадам алдыда болот — азаматсың!» 🚀",
    "«Сендеги өжөрлүк жана максатка умтулуу чыныгы жеңиштин ачкычы!» 🏆",
    "«Ар бир күнүң жаңы ачылыштарга жана жакшы жетишкендиктерге толсун, сен мыктысың!» ✨"
]

user_bilim_index = {}
user_turmush_index = {}
user_maktoo_index = {}

def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("МЕН ЖӨНҮНДӨ")
    btn2 = types.KeyboardButton("НАКЫЛ КЕП")
    btn3 = types.KeyboardButton("Мактоо")
    markup.add(btn1, btn2)
    markup.add(btn3)
    return markup

def nakyl_kep_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("Билим макал")
    btn2 = types.KeyboardButton("Накыл сөз")
    btn3 = types.KeyboardButton("АРТКА")
    markup.add(btn1, btn2)
    markup.add(btn3)
    return markup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_name = message.from_user.first_name
    welcome_text = (
        f"Салам, {user_name}! 👋\n"
        f"Ботко кош келиңиз. Төмөнкү менюдан бөлүм тандаңыз:"
    )
    bot.send_message(message.chat.id, welcome_text, reply_markup=main_menu())

@bot.message_handler(content_types=['text'])
def handle_text(message):
    chat_id = message.chat.id
    text = message.text

    if text == "МЕН ЖӨНҮНДӨ":
        about_text = (
            "🤖 **Мен жөнүндө маалымат:**\n\n"
            "Мен билим, китеп макалдарын жана жашоо-турмуш тууралуу "
            "накыл сөздөрдү кезеги менен сунуштаган Telegram ботмун."
        )
        bot.send_message(chat_id, about_text, parse_mode="Markdown", reply_markup=main_menu())

    elif text == "НАКЫЛ КЕП":
        bot.send_message(
            chat_id,
            "Кайсы бөлүмдөгү сөздөрдү окугуңуз келет? Тандаңыз:",
            reply_markup=nakyl_kep_menu()
        )

    elif text == "Мактоо":
        idx = user_maktoo_index.get(chat_id, 0)
        total = len(MAKTOO_SOZDER)
        item = MAKTOO_SOZDER[idx]

        reply = f"🌟 **Мактоо ({idx + 1}/{total}):**\n\n{item}"
        bot.send_message(chat_id, reply, parse_mode="Markdown", reply_markup=main_menu())
        user_maktoo_index[chat_id] = (idx + 1) % total

    elif text == "Билим макал":
        idx = user_bilim_index.get(chat_id, 0)
        total = len(BILIM_MAKALDAR)
        item = BILIM_MAKALDAR[idx]

        reply = f"📚 **Билим макал ({idx + 1}/{total}):**\n\n{item}"
        bot.send_message(chat_id, reply, parse_mode="Markdown", reply_markup=nakyl_kep_menu())
        user_bilim_index[chat_id] = (idx + 1) % total

    elif text == "Накыл сөз":
        idx = user_turmush_index.get(chat_id, 0)
        total = len(TURMUSH_NAKYL_SOZDER)
        item = TURMUSH_NAKYL_SOZDER[idx]

        reply = f"🌿 **Накыл сөз ({idx + 1}/{total}):**\n\n{item}"
        bot.send_message(chat_id, reply, parse_mode="Markdown", reply_markup=nakyl_kep_menu())
        user_turmush_index[chat_id] = (idx + 1) % total

    elif text == "АРТКА":
        bot.send_message(chat_id, "Башкы менюга кайттыңыз:", reply_markup=main_menu())

    else:
        bot.send_message(
            chat_id,
            "Сураныч, менюдагы баскычтардын бирин тандаңыз:",
            reply_markup=main_menu()
        )

if __name__ == "__main__":
    threading.Thread(target=run_web, daemon=True).start()
    threading.Thread(target=keep_alive_ping, daemon=True).start()
    print("Бот Render серверинде ишке кирди...")
    bot.infinity_polling(timeout=20, long_polling_timeout=20)
    
