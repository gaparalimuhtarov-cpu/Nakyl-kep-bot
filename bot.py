import os
import random
import threading
from typing import Dict, Set
from flask import Flask
import telebot
from telebot import types

TOKEN: str = os.environ.get("BOT_TOKEN", "")
ADMIN_ID_RAW: str = os.environ.get("ADMIN_ID", "").strip()
ADMIN_ID: int | None = int(ADMIN_ID_RAW) if ADMIN_ID_RAW.isdigit() else None

bot: telebot.TeleBot = telebot.TeleBot(TOKEN)

app: Flask = Flask(__name__)


@app.route("/")
def home() -> str:
    return "Bot is running!"


def run_web() -> None:
    port: int = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)


# 1. Билим жана китеп жөнүндө 20 элдик макал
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
    "«Акыл — тозбос тон, билим — түгөнбөс кен.»",
    "«Окуган — озот, окубаган — тозот.»",
    "«Билимдүүнүн алды — жарык.»",
    "«Китеп — үнсүз мугалим.»",
    "«Билим — күч.»",
]

# 2. Белгилүү инсандардын 20 накыл сөзү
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
    "«Ар бир аракетке тең жана карама-каршы аракет бар.» — Исаак Ньютон",
    "«Билим — бул күч.» — Фрэнсис Бэкон",
    "«Мен билгеним — эч нерсе билбегеним.» — Сократ",
    "«Эгер мен башкалардан алысыраак көргөн болсом, бул алыптардын ийнинде турганымдан.» — Исаак Ньютон",
    "«Кыйынчылыктын ортосунда мүмкүнчүлүк жатат.» — Альберт Эйнштейн",
    "«Жакшы башталган иш — жарым-жартылай бүткөн иш.» — Аристотель",
    "«Китеп окубаган адам — окуй албаган адамдан эч кандай айырмасы жок.» — Марк Твен",
    "«Өзүңдү жеңген — эң чоң жеңүүчү.» — Платон",
    "«Билимге салынган инвестиция эң чоң пайда берет.» — Бенджамин Франклин",
    "«Адамдын баасы — анын эмгегинде.» — Алыкул Осмонов",
]

# 2.1 Жашоого тиешелүү 20 закон
ZAKONDOR: list[str] = [
    "Мёрфи закону — канчалык эмненин болушунан корксоң, ошонун болуш мүмкүнчүлүгү ошончолук көп.",
    "Ньютондун 1-закону (инерция) — нерсеге сырткы күч таасир этпесе, ал тынч абалында калат же түз сызыктуу бир калыпта кыймылын уланта берет.",
    "Ньютондун 2-закону — нерсенин ылдамдануусу күчкө түз, массасына тескери пропорциялаш (F = m * a).",
    "Ньютондун 3-закону — ар бир аракетке чоңдугу боюнча барабар, бирок багыты карама-каршы каршы аракет бар.",
    "Сод закону — эмне болсо да, баары тескерисинче болот.",
    "Паркинсондун закону — иш ага бөлүнгөн бүт убакытты жана ресурсту ээлеп алат.",
    "Хофштадтердин закону — ар бир иш ойлогондон узагыраак бүтөт, ал тургай ушул законду эске алганда да.",
    "Паретонун принциби (80/20) — натыйжанын 80%ы аракеттин 20%ынан келет.",
    "Гилберттин закону — ишти аткарууга милдеттүү адамга анын кантип жасаларын айтуу эң кыйын.",
    "Вильсондун закону — билимге жана интеллектке басым жасасаңыз, көбүрөөк акча табасыз.",
    "Фалкленддин закону — зарылдык жок болсо, чечим кабыл албаңыз.",
    "Кидлиндин закону — маселени так жана даана жазып чыксаңыз, ал жарым-жартылай чечилди деген сөз.",
    "Мейстин закону — бардык максаттарга бир эле учурда жетүү мүмкүн эмес.",
    "Каннингамдын закону — туура жооп табуунун эң тез жолу — туура эмес жоопту жазып коюу (ошол замат оңдоп келишет).",
    "Ханлондун устарасы — атайын жамандык менен түшүндүрүүгө болгон нерсени шалаакылык же билбестик менен түшүндүрүңүз.",
    "Оккамдын устарасы — бир эле нерсени түшүндүргөн эки гипотезанын эң жөнөкөйүн тандаңыз.",
    "Дьюинин закону — көп сүйлөгөн адамдын сөзүндө ката көп болот.",
    "Крупптун закону — көйгөй эң көрүнүктүү жерден чыгат.",
    "Линчтин закону — шашылыш жасалган иштин катасын табуу үчүн ар дайым убакыт табылат.",
    "90/90 эрежеси — алгачкы 90% убакыттын 90%ын алат, калган 10%ы дагы 90% убакытты жейт.",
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
    "Тиркеме: https://play.google.com/store/apps/details?id=com.adilbek.education\n"
    "Билимди текшерүү (Тест тиркемеси): https://play.google.com/store/apps/details?id=kg.bilim.sayakatchysy"
)

GAME_CHOICES: list[str] = ["ТАШ", "КАЙЧЫ", "КАГАЗ"]

user_bilim_index: Dict[int, int] = {}
user_turmush_index: Dict[int, int] = {}
user_zakon_index: Dict[int, int] = {}
user_maktoo_index: Dict[int, int] = {}
waiting_feedback_users: Set[int] = set()


def main_menu() -> types.ReplyKeyboardMarkup:
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("МЕН ЖӨНҮНДӨ")
    btn2 = types.KeyboardButton("НАКЫЛ КЕП")
    btn3 = types.KeyboardButton("МАКТОО")
    btn4 = types.KeyboardButton("ОКУЙМ")
    btn5 = types.KeyboardButton("ОЮН")
    btn6 = types.KeyboardButton("ТАРМАК")
    btn7 = types.KeyboardButton("ПИКИР")
    markup.add(btn1, btn2)
    markup.add(btn3, btn4)
    markup.add(btn5, btn6)
    markup.add(btn7)
    return markup


def nakyl_kep_menu() -> types.ReplyKeyboardMarkup:
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("БИЛИМ МАКАЛ")
    btn2 = types.KeyboardButton("НАКЫЛ СӨЗ")
    btn3 = types.KeyboardButton("ЗАКОНДОР")
    btn4 = types.KeyboardButton("АРТКА")
    markup.add(btn1, btn2)
    markup.add(btn3, btn4)
    return markup


def oyun_menu() -> types.ReplyKeyboardMarkup:
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("ТАШ")
    btn2 = types.KeyboardButton("КАЙЧЫ")
    btn3 = types.KeyboardButton("КАГАЗ")
    btn4 = types.KeyboardButton("АРТКА")
    markup.add(btn1, btn2, btn3)
    markup.add(btn4)
    return markup


def feedback_menu() -> types.ReplyKeyboardMarkup:
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("АРТКА")
    markup.add(btn1)
    return markup


def decide_rps(user_choice: str, bot_choice: str) -> str:
    if user_choice == bot_choice:
        return "🤝 Тең чыктык!"
    if (
        (user_choice == "ТАШ" and bot_choice == "КАЙЧЫ")
        or (user_choice == "КАЙЧЫ" and bot_choice == "КАГАЗ")
        or (user_choice == "КАГАЗ" and bot_choice == "ТАШ")
    ):
        return "🎉 Сен уттуң! Азаматсың!"
    return "🤖 Бул жолу бот утту, дагы бир жолу байкап көр!"


@bot.message_handler(commands=["start"])
def send_welcome(message: types.Message) -> None:
    waiting_feedback_users.discard(message.chat.id)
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

    if text == "АРТКА":
        waiting_feedback_users.discard(chat_id)
        bot.send_message(chat_id, "Башкы менюга кайттыңыз:", reply_markup=main_menu())
        return

    if chat_id in waiting_feedback_users:
        waiting_feedback_users.discard(chat_id)
        user = message.from_user
        username_str = f"@{user.username}" if user and user.username else "жок"
        full_name = f"{user.first_name or ''} {user.last_name or ''}".strip() if user else "Белгисиз"
        user_id = user.id if user else chat_id

        if ADMIN_ID is not None:
            admin_msg = (
                "📩 Жаңы пикир / сунуш!\n\n"
                f"Колдонуучу: {full_name}\n"
                f"Username: {username_str}\n"
                f"ID: {user_id}\n\n"
                f"Текст:\n{text}"
            )
            try:
                bot.send_message(ADMIN_ID, admin_msg)
                bot.send_message(
                    chat_id,
                    "Рахмат! Пикириңиз ийгиликтүү жөнөтүлдү. 🙌",
                    reply_markup=main_menu(),
                )
            except Exception:
                bot.send_message(
                    chat_id,
                    "Кечиресиз, пикирди жөнөтүүдө ката кетти. Кийинчерээк кайра байкап көрүңүз.",
                    reply_markup=main_menu(),
                )
        else:
            bot.send_message(
                chat_id,
                "Пикир кабыл алуу азырынча жөндөлө элек (ADMIN_ID коюлган эмес).",
                reply_markup=main_menu(),
            )
        return

    if text == "МЕН ЖӨНҮНДӨ":
        about_text: str = (
            "🤖 **Мен жөнүндө маалымат:**\n\n"
            "Мен билим, китеп макалдарын жана жашоо-турмуш тууралуу "
            "накыл сөздөрдү кезеги менен сунуштаган Telegram ботмун.\n\n"
            "📌 **Эмнелерди айтып берем?**\n"
            "• **БИЛИМ МАКАЛ** — билим жана окуу жөнүндө 20 макалды кезеги менен чыгарам.\n"
            "• **НАКЫЛ СӨЗ** — белгилүү инсандардын 20 накыл сөзүн сунуштайм.\n"
            "• **ЗАКОНДОР** — жашоого тиешелүү 20 законду кезеги менен берем.\n"
            "• **МАКТОО** — сага дем-күч берген 5 түрдүү мактоо сөздү кезектештирип айтам.\n"
            "• **ОКУЙМ** — таасирдүү окуяны окуп берем.\n"
            "• **ОЮН** — таш, кайчы, кагаз оюнун ойнойбуз.\n"
            "• **ТАРМАК** — Билим KG сайты, тиркемеси жана билимди текшерүү тест тиркемеси тууралуу маалымат берем.\n"
            "• **ПИКИР** — ботту жаңыртууга өз сунушуңузду же пикириңизди жөнөтө аласыз.\n\n"
            "🧭 **Кантип пайдалануу керек?**\n"
            "1. Төмөнкү баскычтардан **«НАКЫЛ КЕП»** бөлүмүн басып, **«БИЛИМ МАКАЛ»**, **«НАКЫЛ СӨЗ»** же **«ЗАКОНДОР»** баскычын тандаңыз — ар басканда кийинки сөз чыгат.\n"
            "2. Башкы менюга кайтуу үчүн **«АРТКА»** баскычын басыңыз.\n"
            "3. Мактоо сөз алуу үчүн башкы менюдан **«МАКТОО»**, ал эми окуя окуу үчүн **«ОКУЙМ»** баскычын басыңыз.\n"
            "4. Оюн ойноо үчүн башкы менюдан **«ОЮН»**, сайттар үчүн **«ТАРМАК»**, ал эми сунуш калтыруу үчүн **«ПИКИР»** баскычын басыңыз.\n\n"
            "Билим бот кызматыңызда 😇"
        )
        bot.send_message(chat_id, about_text, parse_mode="Markdown", reply_markup=main_menu())

    elif text == "ПИКИР":
        waiting_feedback_users.add(chat_id)
        bot.send_message(
            chat_id,
            "✍️ Ботту жаңыртуу боюнча пикириңизди же идеяңызды жазыңыз.\n"
            "Баш тартуу үчүн **«АРТКА»** баскычын басыңыз.",
            parse_mode="Markdown",
            reply_markup=feedback_menu(),
        )

    elif text == "ТАРМАК":
        bot.send_message(chat_id, TARMAK_TEXT, parse_mode="Markdown", reply_markup=main_menu())

    elif text == "НАКЫЛ КЕП":
        bot.send_message(
            chat_id,
            "Кайсы бөлүмдөгү сөздөрдү окугуңуз келет? Тандаңыз:",
            reply_markup=nakyl_kep_menu(),
        )

    elif text == "ОЮН":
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

    elif text == "МАКТОО":
        idx: int = user_maktoo_index.get(chat_id, 0)
        total: int = len(MAKTOO_SOZDER)
        item: str = MAKTOO_SOZDER[idx]

        reply: str = f"🌟 **Мактоо ({idx + 1}/{total}):**\n\n{item}"
        bot.send_message(chat_id, reply, parse_mode="Markdown", reply_markup=main_menu())
        user_maktoo_index[chat_id] = (idx + 1) % total

    elif text == "ОКУЙМ":
        bot.send_message(chat_id, OKUIA_OKUIASY, parse_mode="Markdown", reply_markup=main_menu())

    elif text == "БИЛИМ МАКАЛ":
        idx: int = user_bilim_index.get(chat_id, 0)
        total: int = len(BILIM_MAKALDAR)
        item: str = BILIM_MAKALDAR[idx]

        reply: str = f"📚 **Билим макал ({idx + 1}/{total}):**\n\n{item}"
        bot.send_message(chat_id, reply, parse_mode="Markdown", reply_markup=nakyl_kep_menu())
        user_bilim_index[chat_id] = (idx + 1) % total

    elif text == "НАКЫЛ СӨЗ":
        idx: int = user_turmush_index.get(chat_id, 0)
        total: int = len(TURMUSH_NAKYL_SOZDER)
        item: str = TURMUSH_NAKYL_SOZDER[idx]

        reply: str = f"🌿 **Накыл сөз ({idx + 1}/{total}):**\n\n{item}"
        bot.send_message(chat_id, reply, parse_mode="Markdown", reply_markup=nakyl_kep_menu())
        user_turmush_index[chat_id] = (idx + 1) % total

    elif text == "ЗАКОНДОР":
        idx: int = user_zakon_index.get(chat_id, 0)
        total: int = len(ZAKONDOR)
        item: str = ZAKONDOR[idx]

        reply: str = f"⚖️ Закон ({idx + 1}/{total}):\n\n{item}"
        bot.send_message(chat_id, reply, reply_markup=nakyl_kep_menu())
        user_zakon_index[chat_id] = (idx + 1) % total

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
    
