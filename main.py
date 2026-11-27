from telegram.ext import (
    Updater,
    CommandHandler,
    MessageHandler,
    Filters,
)

from settings import TOKEN
from callbacks import start, ask_phone, send_code, check_code


def main() -> None:
    updater = Updater(TOKEN)
    dispatcher = updater.dispatcher

    # command handlers
    dispatcher.add_handler(
        handler=CommandHandler(command=["start"], callback=start)
    )

    # message handlers
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("🇺🇿 O'zbekcha"),
            callback=ask_phone,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("⬅️ Orqaga"),
            callback=start,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.contact,
            callback=send_code,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.regex(r"^\+998\d{9}$"),
            callback=send_code,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.regex(r"^\d{6}$"),
            callback=check_code,
        )
    )

    updater.start_polling()
    updater.idle()


main()