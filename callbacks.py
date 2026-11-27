import random
import time

from telegram import (
    Update,
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    WebAppInfo,
)
from telegram.ext import CallbackContext

from settings import WEB_APP_URL


BRANCHES = {
    "Bellissimo Qorasuv": "",
    "Bellissimo Orzu Mahmudova": "",
    "Bellissimo Marhabo": "",
    "Bellissimo Familypark": "",
    "Bellissimo Samarqand Gilyon": "",
    "Bellissimo Samarqand Leninskiy": "",
    "Bellissimo Registon": "Registon ko'chasi",
    "Bellissimo Samarqand City Mall": "",
}


def start(update: Update, context: CallbackContext) -> None:
    bot = context.bot

    bot.send_message(
        chat_id=update.message.chat.id,
        text="Выберите язык:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [
                    KeyboardButton(text="🇺🇿 O'zbekcha"),
                    KeyboardButton(text="🇷🇺 Русский"),
                ],
            ],
            resize_keyboard=True,
        ),
    )


def ask_phone(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "phone"

    bot.send_message(
        chat_id=update.message.chat.id,
        text=(
            "Telefon raqamingizni quyidagi tarzda 👇 yuboring yoki kiriting:\n"
            "+998 ** *** ****"
        ),
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [
                    KeyboardButton(
                        text="📱 Mening raqamim",
                        request_contact=True,
                    ),
                ],
                [
                    KeyboardButton(text="⬅️ Orqaga"),
                ],
            ],
            resize_keyboard=True,
        ),
    )


def send_code(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    chat_id = update.message.chat.id

    if update.message.contact:
        phone = update.message.contact.phone_number
    else:
        phone = update.message.text

    code = str(random.randint(100000, 999999))
    context.user_data["phone"] = phone
    context.user_data["code"] = code
    context.user_data["step"] = "code"

    sending_message = bot.send_message(
        chat_id=chat_id,
        text="📡 Jo'natilmoqda...",
    )

    # SMS o'rniga kodni terminalga chiqaramiz
    print(f"SMS kod: {phone} -> {code}")
    time.sleep(1)

    bot.delete_message(
        chat_id=chat_id,
        message_id=sending_message.message_id,
    )

    bot.send_message(
        chat_id=chat_id,
        text=(
            "✅ Sizga kod jo'natildi. "
            "Akkauntni faollashtirish uchun kodni kiriting"
        ),
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [
                    KeyboardButton(text="⬅️ Orqaga"),
                ],
            ],
            resize_keyboard=True,
        ),
    )


def check_code(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    chat_id = update.message.chat.id
    code = context.user_data.get("code")

    if code is None:
        return

    if update.message.text != code:
        bot.send_message(
            chat_id=chat_id,
            text="❌ Kod noto'g'ri. Qaytadan kiriting",
        )
        return

    context.user_data.pop("code")

    bot.send_message(
        chat_id=chat_id,
        text="Iltimos, siz yashayotgan shaharni tanlang 👇",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [
                    KeyboardButton(text="Toshkent"),
                    KeyboardButton(text="Qo'qon"),
                ],
                [
                    KeyboardButton(text="Samarqand"),
                    KeyboardButton(text="Andijon"),
                ],
                [
                    KeyboardButton(text="Chirchiq"),
                    KeyboardButton(text="Namangan"),
                ],
                [
                    KeyboardButton(text="Buxoro"),
                    KeyboardButton(text="Farg'ona"),
                ],
                [
                    KeyboardButton(text="Olmaliq"),
                    KeyboardButton(text="Nurafshon"),
                ],
                [
                    KeyboardButton(text="Angren"),
                    KeyboardButton(text="Yangiyo'l"),
                ],
                [
                    KeyboardButton(text="Qarshi"),
                    KeyboardButton(text="Jizzax"),
                ],
                [
                    KeyboardButton(text="Guliston"),
                    KeyboardButton(text="Nukus"),
                ],
                [
                    KeyboardButton(text="Urganch"),
                    KeyboardButton(text="Bekobod"),
                ],
                [
                    KeyboardButton(text="Navoiy"),
                    KeyboardButton(text="Termiz"),
                ],
                [
                    KeyboardButton(text="Gijduvon"),
                    KeyboardButton(text="Kogon"),
                ],
            ],
            resize_keyboard=True,
        ),
    )


def choose_city(update: Update, context: CallbackContext) -> None:
    context.user_data["city"] = update.message.text

    send_interactive_menu(update, context)
    send_sections(update, context)


def send_interactive_menu(update: Update, context: CallbackContext) -> None:
    bot = context.bot

    bot.send_message(
        chat_id=update.message.chat.id,
        text="Yangi va qulay menyu orqali buyurtma bering 👇😉",
        reply_markup=InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="🤩 Interaktiv menyu",
                        web_app=WebAppInfo(url=WEB_APP_URL),
                    ),
                ],
            ],
        ),
    )


def send_sections(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "sections"

    bot.send_message(
        chat_id=update.message.chat.id,
        text="Bo'limni tanlang:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [
                    KeyboardButton(text="🍕 Menyu"),
                ],
                [
                    KeyboardButton(text="📖 Mening buyurtmalarim"),
                    KeyboardButton(text="🍕 Filiallarimiz"),
                ],
                [
                    KeyboardButton(text="☎️ Shikoyat"),
                    KeyboardButton(text="⚙️ Sozlamalar"),
                ],
            ],
            resize_keyboard=True,
        ),
    )


def send_order_type(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "order_type"

    bot.send_message(
        chat_id=update.message.chat.id,
        text=(
            "Buyurtmangizni <b>mustaqil</b> olib keting 🙋‍♂️ yoki "
            "<b>yetkazish xizmatini</b> tanlang 🚙"
        ),
        parse_mode="HTML",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [
                    KeyboardButton(text="🚙 Yetkazish"),
                    KeyboardButton(text="🏃 Olib ketish"),
                ],
                [
                    KeyboardButton(text="⬅️ Orqaga"),
                ],
            ],
            resize_keyboard=True,
        ),
    )


def send_delivery(update: Update, context: CallbackContext) -> None:
    context.user_data["order_type"] = "delivery"
    send_branches(update, context)


def send_pickup(update: Update, context: CallbackContext) -> None:
    context.user_data["order_type"] = "pickup"
    send_branches(update, context)


def send_branches(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "branches"

    if context.user_data.get("order_type") == "delivery":
        text = "Buyurtmangizni qaysi filialdan yetkazib beraylik? Filialni tanlang 🍕 📍"
    else:
        text = "Buyurtmani qayerdan olib ketish siz uchun qulay? Filialni tanlang 🍕 📍"

    keyboard = [
        [
            KeyboardButton(text="⬅️ Orqaga"),
        ],
    ]
    branch_names = list(BRANCHES)
    for i in range(0, len(branch_names), 2):
        row = []
        for name in branch_names[i:i + 2]:
            row.append(KeyboardButton(text=name))
        keyboard.append(row)

    bot.send_message(
        chat_id=update.message.chat.id,
        text=text,
        reply_markup=ReplyKeyboardMarkup(
            keyboard=keyboard,
            resize_keyboard=True,
        ),
    )


def choose_branch(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    branch = update.message.text
    address = BRANCHES[branch]
    context.user_data["branch"] = branch

    text = f"<b>{branch}</b>\n"
    if address:
        text += f"📍 <i>{address}</i>\n"
    text += "🕓 10:00 - 22:00"

    bot.send_message(
        chat_id=update.message.chat.id,
        text=text,
        parse_mode="HTML",
    )

    send_interactive_menu(update, context)
    send_categories(update, context)


def send_categories(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "categories"
    first_name = update.message.from_user.first_name

    bot.send_message(
        chat_id=update.message.chat.id,
        text=(
            f"Sizni ko'rganimizdan xursandmiz, {first_name}! "
            "Bugun nima buyurtma qilasiz? 🍕"
        ),
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [
                    KeyboardButton(text="⬅️ Orqaga"),
                    KeyboardButton(text="📥 Savat"),
                ],
                [
                    KeyboardButton(text="🍕 Pitsa"),
                    KeyboardButton(text="🥤 Ichimliklar"),
                ],
                [
                    KeyboardButton(text="🔥 Qaynoq gazaklar"),
                    KeyboardButton(text="🥗 Salatlar"),
                ],
                [
                    KeyboardButton(text="🍰 Desertlar"),
                    KeyboardButton(text="⚪ Souslar"),
                ],
            ],
            resize_keyboard=True,
        ),
    )


def go_back(update: Update, context: CallbackContext) -> None:
    step = context.user_data.get("step")

    if step == "code":
        ask_phone(update, context)
    elif step == "categories":
        send_branches(update, context)
    elif step == "branches":
        send_order_type(update, context)
    elif step == "order_type":
        send_sections(update, context)
    else:
        start(update, context)
