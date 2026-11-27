import random
import time

from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import CallbackContext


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