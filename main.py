from telegram.ext import (
    Updater,
    CommandHandler,
    MessageHandler,
    Filters,
)

from settings import TOKEN
from callbacks import (
    start,
    ask_phone,
    send_code,
    check_code,
    choose_city,
    send_order_type,
    send_delivery,
    send_pickup,
    choose_branch,
    go_back,
    BRANCHES,
)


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
            callback=go_back,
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
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text(
                [
                    "Toshkent",
                    "Qo'qon",
                    "Samarqand",
                    "Andijon",
                    "Chirchiq",
                    "Namangan",
                    "Buxoro",
                    "Farg'ona",
                    "Olmaliq",
                    "Nurafshon",
                    "Angren",
                    "Yangiyo'l",
                    "Qarshi",
                    "Jizzax",
                    "Guliston",
                    "Nukus",
                    "Urganch",
                    "Bekobod",
                    "Navoiy",
                    "Termiz",
                    "Gijduvon",
                    "Kogon",
                ]
            ),
            callback=choose_city,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("🍕 Menyu"),
            callback=send_order_type,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("🚙 Yetkazish"),
            callback=send_delivery,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("🏃 Olib ketish"),
            callback=send_pickup,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text(list(BRANCHES)),
            callback=choose_branch,
        )
    )

    updater.start_polling()
    updater.idle()


main()
