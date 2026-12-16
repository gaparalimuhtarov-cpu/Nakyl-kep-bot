import os
import random
import threading
from typing import Dict
from flask import Flask
import telebot
from telebot import types

TOKEN: str = os.environ.get("BOT_TOKEN", "9120155639:AAHpdbplHCkYCg8uU86UL8yo3C9uxjUuLCA")
bot: telebot.TeleBot = telebot.TeleBot(TOKEN)

app: Flask = Flask(__name__)


@app.route("/")
def home() -> str:
    return "Bot is running!"


def run_web() -> None:
    port: int = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)


# 1. Билим жана китеп жөнүндө 15 макал
BILIM_MAKALDAR: list[str] = [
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
    "«Билимдүүнүн сөзү — дары, билимсиздин сөзү — заар.»",
]

# 2. Накыл сөздөр (15 даана)
TURMUSH_NAKYL_SOZDER: list[str] = [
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
    "«Ар бир аракетке тең жана карама-каршы аракет бар.» — И. Ньютон",
]

# 3. Мактоо сөздөр (5 түрдүү)
MAKTOO_SOZDER: list[str] = [
    "«Сен абдан зээндүү жана эмгекчилсиң! Дайыма ушинтип алдыга умтула бер.» 🌟",
    "«Сенин аракетиң жана кызыгууң сөзсүз чоң ийгиликтерге жеткирет!» 👏",
    "«Билимге умтулган адам ар дайым бир кадам алдыда болот — азаматсың!» 🚀",
    "«Сендеги өжөрлүк жана максатка умтулуу чыныгы жеңиштин ачкычы!» 🏆",
    "«Ар бир күнүң жаңы ачылыштарга жана жакшы жетишкендиктерге толсун, сен мыктысың!» ✨",
]

# 4. Таасирдүү окуя ("Окуйм" бөлүмү үчүн)
OKUIA_OKUIASY: str = (
    "📖 **Тоо этегиндеги жарык**\n\n"
    "Алыскы тоо койнундагы чакан айылда Азамат аттуу бала жашачу. "
    "Айылдын тегерегин бийик, тик зоолор курчап турса да, Азаматтын кыялы ошол чокулардан да бийик эле. "
    "Ал өзгөчө табияттын сырларын, сандардын тилин жана жаңы нерселерди ойлоп табууну жакшы көрчү. "
    "Бирок айылда шарттар дайым эле оңой боло берчү эмес: интернет кээде үзүлүп, телефондун кубаты түгөнүп калган учурлар көп болчу, "
    "ал эми кээ бир нерселерди үйрөнүү үчүн сааттап отуруп, бир эле катаны он жолу кайра оңдоого туура келчү.\n\n"
    "Бир күнү мектепте чоң сынак болору жарыяланды. Катышуучулар өз алдынча эмгек жасап, аны башкаларга түшүнүктүү кылып көрсөтүп бериши керек эле. "
    "Азамат дароо эле өзүнүн идеясын баштады. Алгачкы күндөрү баары ойдогудай болгон жок. "
    "Код жазабы, эсеп чыгарабы же башка иш кылабы — бир жерден ката кетет, баштаган иши үзүлүп калат, же күтпөгөн жерден жаңы маселе чыга берет. "
    "Кээде түн ортосуна чейин отуруп, эртең менен турса, баары кайра башынан башталып калганын көрүп, ичи ачышчу учурлар да болду.\n\n"
    "Бир кечинде айылдын үстүн коюу туман каптап, айлана көрүнбөй калды. "
    "Азамат терезени карап отуруп, «балким, ушул жерден токтотуп эле койсомбу?» деп ойлонду. "
    "Ал учурда анын колунда болгону эскирген аппарат, бир аз убакыт жана «баары бир жыйынтык чыгарам» деген өжөрлүгү гана бар эле.\n\n"
    "Дал ошол маалда эсине атасынын айткан бир сөзү түштү: "
    "*«Тоого чыкканда туман басса, жол жок эмес, болгону бир кадам алдыга жасаганда гана кийинки таш көрүнөт»*.\n\n"
    "Азамат кайра үстөлүнө отурду. Бул жолу ал шашкан жок. "
    "Ар бир катаны душман эмес, «бул жерде эмнени тактоо керек экенин көрсөтүп жаткан белги» катары кабыл алды. "
    "Бир сапты оңдоду, экинчи жердеги логиканы текшерди, акырындык менен башаламандык ирээтке келе баштады. "
    "Түн бир оокумда алгачкы толук жыйынтык пайда болгондо, Азаматтын жүзүндө чарчоонун ордуна укмуштай жеңилдик жана кубаныч пайда болду.\n\n"
    "Сынак күнү келди. Азамат ортого чыгып, өз эмгегин көрсөтүп жатканда, үнү ишенимдүү чыкты. "
    "Ал жөн гана кургак сөз айткан жок — эмгегинин ар бир бөлүгү кандай иштээрин, эмне үчүн ушундай тандалганын жана башкаларга кандай пайда берерин жөнөкөй, жандуу тил менен түшүндүрүп берди. "
    "Угуп отургандардын көзүндө кызыгуу жанды; айрымдары суроо берип, айрымдары бул идеянын канчалык пайдалуу экенин баалашты.\n\n"
    "Сынак бүткөндөн кийин Азамат үйүнө кайтып келе жатып, баягы бийик тоолорго дагы бир жолу карады. "
    "Тоолор ошол эле бойдон турат, бирок Азаматтын ичиндеги чек ара өзгөргөн эле. "
    "Ал эми эң чоң жеңиш — алган баада же мактоодо гана эмес, "
    "*«мен кыйынчылыкка карабай аягына чыгара алат экенмин»* деген ишенимде экенин түшүндү."
)

# 5. "ТАРМАК" бөлүмү үчүн маалымат
TARMAK_TEXT: str = (
    "🌐 **ТАРМАК**\n\n"
    "Билим KG — окуучуларга, студенттерге жана билимге умтулгандардын баарына "
    "пайдалуу маалыматтарды, окуу материалдарын жана билим ресурстарын "
    "жеткиликтүү кылууга багытталган платформа.\n\n"
    "Сайт : https://bilimai.kg\n"
    "Тиркеме: https://play.google.com/store/apps/details?id=com.adilbek.education"
)

GAME_CHOICES: list[str] = ["Таш", "Кайчы", "Кагаз"]

user_bilim_index: Dict[int, int] = {}
user_turmush_index: Dict[int, int] = {}
user_maktoo_index: Dict[int, int] = {}


def main_menu() -> types.ReplyKeyboardMarkup:
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("МЕН ЖӨНҮНДӨ")
    btn2 = types.KeyboardButton("НАКЫЛ КЕП")
    btn3 = types.KeyboardButton("Мактоо")
    btn4 = types.KeyboardButton("Окуйм")
    btn5 = types.KeyboardButton("ОЙУН")
    btn6 = types.KeyboardButton("ТАРМАК")
    markup.add(btn1, btn2)
    markup.add(btn3, btn4)
    markup.add(btn5, btn6)
    return markup


def nakyl_kep_menu() -> types.ReplyKeyboardMarkup:
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("Билим макал")
    btn2 = types.KeyboardButton("Накыл сөз")
    btn3 = types.KeyboardButton("АРТКА")
    markup.add(btn1, btn2)
    markup.add(btn3)
    return markup


def oyun_menu() -> types.ReplyKeyboardMarkup:
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("Таш")
    btn2 = types.KeyboardButton("Кайчы")
    btn3 = types.KeyboardButton("Кагаз")
    btn4 = types.KeyboardButton("АРТКА")
    markup.add(btn1, btn2, btn3)
    markup.add(btn4)
    return markup


def decide_rps(user_choice: str, bot_choice: str) -> str:
    if user_choice == bot_choice:
        return "🤝 Тең чыктык!"
    if (
        (user_choice == "Таш" and bot_choice == "Кайчы")
        or (user_choice == "Кайчы" and bot_choice == "Кагаз")
        or (user_choice == "Кагаз" and bot_choice == "Таш")
    ):
        return "🎉 Сен уттуң! Азаматсың!"
    return "🤖 Бул жолу бот утту, дагы бир жолу байкап көр!"


@bot.message_handler(commands=["start"])
def send_welcome(message: types.Message) -> None:
    user_name: str = message.from_user.first_name
    welcome_text: str = (
        f"Салам, {user_name}! 👋\n"
        f"Ботко кош келиңиз. Төмөнкү менюдан бөлүм тандаңыз:"
    )
    bot.send_message(message.chat.id, welcome_text, reply_markup=main_menu())


@bot.message_handler(content_types=["text"])
def handle_text(message: types.Message) -> None:
    chat_id: int = message.chat.id
    text: str = message.text

    if text == "МЕН ЖӨНҮНДӨ":
        about_text: str = (
            "🤖 **Мен жөнүндө маалымат:**\n\n"
            "Мен билим, китеп макалдарын жана жашоо-турмуш тууралуу "
            "накыл сөздөрдү кезеги менен сунуштаган Telegram ботмун.\n\n"
            "📌 **Эмнелерди айтып берем?**\n"
            "• **Билим макал** — билим жана окуу жөнүндө 15 макалды кезеги менен чыгарам.\n"
            "• **Накыл сөз** — улуу инсандардын жана жашоо-турмуштун 15 накыл сөзүн сунуштайм.\n"
            "• **Мактоо** — сага дем-күч берген 5 түрдүү мактоо сөздү кезектештирип айтам.\n"
            "• **Окуйм** — таасирдүү окуяны окуп берем.\n"
            "• **ОЙУН** — таш, кайчы, кагаз оюнун ойнойбуз.\n"
            "• **ТАРМАК** — Билим KG сайты жана Google Play тиркемеси тууралуу маалымат берем.\n\n"
            "🧭 **Кантип пайдалануу керек?**\n"
            "1. Төмөнкү баскычтардан **«НАКЫЛ КЕП»** бөлүмүн басып, **«Билим макал»** же **«Накыл сөз»** баскычын тандаңыз — ар басканда кийинки сөз чыгат.\n"
            "2. Башкы менюга кайтуу үчүн **«АРТКА»** баскычын басыңыз.\n"
            "3. Мактоо сөз алуу үчүн башкы менюдан **«Мактоо»**, ал эми окуя окуу үчүн **«Окуйм»** баскычын басыңыз.\n"
            "4. Оюн ойноо үчүн башкы менюдан **«ОЙУН»**, ал эми сайт менен тиркемени табуу үчүн **«ТАРМАК»** баскычын басыңыз.\n\n"
            "Билим бот кызматыңызда 😇"
        )
        bot.send_message(chat_id, about_text, parse_mode="Markdown", reply_markup=main_menu())

    elif text == "ТАРМАК":
        bot.send_message(chat_id, TARMAK_TEXT, parse_mode="Markdown", reply_markup=main_menu())

    elif text == "НАКЫЛ КЕП":
        bot.send_message(
            chat_id,
            "Кайсы бөлүмдөгү сөздөрдү окугуңуз келет? Тандаңыз:",
            reply_markup=nakyl_kep_menu(),
        )

    elif text == "ОЙУН":
        bot.send_message(
            chat_id,
            "🎮 **Таш, кайчы, кагаз** оюнуна кош келиңиз!\nТандоо жасаңыз:",
            parse_mode="Markdown",
            reply_markup=oyun_menu(),
        )

    elif text in GAME_CHOICES:
        bot_choice: str = random.choice(GAME_CHOICES)
        outcome: str = decide_rps(text, bot_choice)
        game_reply: str = (
            f"Сенин тандооң: **{text}**\n"
            f"Боттун тандоосу: **{bot_choice}**\n\n"
            f"{outcome}"
        )
        bot.send_message(chat_id, game_reply, parse_mode="Markdown", reply_markup=oyun_menu())

    elif text == "Мактоо":
        idx: int = user_maktoo_index.get(chat_id, 0)
        total: int = len(MAKTOO_SOZDER)
        item: str = MAKTOO_SOZDER[idx]

        reply: str = f"🌟 **Мактоо ({idx + 1}/{total}):**\n\n{item}"
        bot.send_message(chat_id, reply, parse_mode="Markdown", reply_markup=main_menu())
        user_maktoo_index[chat_id] = (idx + 1) % total

    elif text == "Окуйм":
        bot.send_message(chat_id, OKUIA_OKUIASY, parse_mode="Markdown", reply_markup=main_menu())

    elif text == "Билим макал":
        idx: int = user_bilim_index.get(chat_id, 0)
        total: int = len(BILIM_MAKALDAR)
        item: str = BILIM_MAKALDAR[idx]

        reply: str = f"📚 **Билим макал ({idx + 1}/{total}):**\n\n{item}"
        bot.send_message(chat_id, reply, parse_mode="Markdown", reply_markup=nakyl_kep_menu())
        user_bilim_index[chat_id] = (idx + 1) % total

    elif text == "Накыл сөз":
        idx: int = user_turmush_index.get(chat_id, 0)
        total: int = len(TURMUSH_NAKYL_SOZDER)
        item: str = TURMUSH_NAKYL_SOZDER[idx]

        reply: str = f"🌿 **Накыл сөз ({idx + 1}/{total}):**\n\n{item}"
        bot.send_message(chat_id, reply, parse_mode="Markdown", reply_markup=nakyl_kep_menu())
        user_turmush_index[chat_id] = (idx + 1) % total

    elif text == "АРТКА":
        bot.send_message(chat_id, "Башкы менюга кайттыңыз:", reply_markup=main_menu())

    else:
        bot.send_message(
            chat_id,
            "Сураныч, менюдагы баскычтардын бирин тандаңыз:",
            reply_markup=main_menu(),
        )


if __name__ == "__main__":
    threading.Thread(target=run_web, daemon=True).start()
    print("Бот ишке кирди...")
    bot.infinity_polling(timeout=20, long_polling_timeout=20)
    
