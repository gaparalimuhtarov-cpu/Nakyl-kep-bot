import os
import threading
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

# 1. Билим жана китеп жөнүндө 15 макал
BILIM_MAKALDAR = [
    "«Билим — түгөнбөс кенч.»",
    "«Билимдүүгө дүйнө жарык, билимсиздин күнү карып.»",
    "«Китеп — билим булагы, билим — өмүр чырагы.»",
    "«Окуу — ийне менен кудук казгандай.»",
    "«Билимдүү миңди жыгат, билимсиз бирди жыгат.»",
    "«Китеп — акылдын азыгы.»",
    "«Көп окуган көптү билет, көптү көргөн көптү түшүнөт.»",
    "«Билимдин башы — эмгек.»",
    "«Китепсиз үй — жансыз дене.»",
    "«Билим — адамдын канаты.»",
    "«Окугандын көзү ачык, окубагандын көзү жабык.»",
    "«Билим алуу — бешиктен кабырга чейин.»",
    "«Билимдүү өлсө да, аты өлбөйт.»",
    "«Окуунун эрте-кечи жок.»",
    "«Билимдүүнүн сөзү — дары, билимсиздин сөзү — заар.»"
]

# 2. Накыл сөздөр (15 даана — сүрөттөгү инсандардын сөздөрүн кошуп)
TURMUSH_NAKYL_SOZDER = [
    "«Билимдүү жаштар — жаңы коомдун таянычы». — Абдыкадыр Орозбеков",
    "«Жаш кезде түн уйкусунан, күн тынымынан кечип, китепти жырткандар гана илимге жетет». — Жусуп Абдрахманов",
    "«Бул заман — окуу-билим заманасы, ишке кир, белиңди буу, бекем уста!» — Касым Тыныстанов",
    "«Жаштардын терең билим алышы — өлкөнүн жаркын келечегинин кепили». — Исхак Раззаков",
    "«Элибиздин келечеги — билимдүү жана тарбиялуу муундун колунда». — Турдакун Усубалиев",
    "«Баланын татыктуу адам болуп чоңоюшу — ата-эненин эң башкы милдети». — Чыңгыз Айтматов",
    "«Жашоо — бул велосипед тепкен сыяктуу: тең салмакты сактоо үчүн алдыга жылып турушуң керек.» — Альберт Эйнштейн",
    "«Өзүңдү өзгөртпөй туруп, дүйнөнү өзгөртүү мүмкүн эмес.» — Махатма Ганди",
    "«Биздин эң чоң жеңишибиз — эч качан жыгылбаганыбызда эмес, ар бир жыгылганда кайра турганыбызда.» — Нельсон Мандела",
    "«Максаты айкын адам адашпайт.» — Лев Толстой",
    "«Сабырдын түбү — сары алтын.»",
    "«Адамды сөзүнөн эмес, ишинен тааны.»",
    "«Кыйынчылык — алсызга тоскоол, күчтүүгө тепкич.»",
    "«Жөнөкөйлүк — улуулуктун белгиси.»",
    "«Жашоо — кыска, аны маңыздуу жана жакшы иштер менен толтур.»"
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
            "накыл сөздөрдү кезеги менен сунуштаган Telegram ботмун.\n\n"
            "📌 **Эмнелерди айтып берем?**\n"
            "• **Билим макал** — билим жана окуу жөнүндө 15 макалды кезеги менен чыгарам.\n"
            "• **Накыл сөз** — улуу инсандардын жана жашоо-турмуштун 15 накыл сөзүн сунуштайм.\n"
            "• **Мактоо** — сага дем-күч берген 5 түрдүү мактоо сөздү кезектештирип айтам.\n\n"
            "🧭 **Кантип пайдалануу керек?**\n"
            "1. Төмөнкү баскычтардан **«НАКЫЛ КЕП»** бөлүмүн басып, **«Билим макал»** же **«Накыл сөз»** баскычын тандаңыз — ар басканда кийинки сөз чыгат.\n"
            "2. Башкы менюга кайтуу үчүн **«АРТКА»** баскычын басыңыз.\n"
            "3. Мактоо сөз алуу үчүн башкы менюдан **«Мактоо»** баскычын басыңыз.\n\n"
            "Билим бот кызматыңызда 😇"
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
    print("Бот Render серверинде ишке кирди...")
    bot.infinity_polling(timeout=20, long_polling_timeout=20)
