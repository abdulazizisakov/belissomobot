from telegram.ext import (
    Updater,
    CommandHandler,
    MessageHandler,
    Filters,
    CallbackQueryHandler,
)

from settings import TOKEN
from keyboards import SHAHARLAR, FILIALLAR, CATEGORIES, PRODUCTS
from callbacks import (
    start,
    ask_phone,
    send_code,
    check_code,
    ask_city,
    choose_city,
    open_main_menu,
    send_order_type,
    send_branches,
    choose_branch,
    send_orders,
    send_branch_list,
    send_complaint,
    send_settings,
    send_category,
    select_product,
    product_inline,
    add_to_cart,
    send_cart,
    clear_cart,
    start_checkout,
    choose_payment,
    go_back,
)


def main() -> None:
    updater = Updater(
        TOKEN,
        # internet sekin bo'lsa, Telegram javobini 30 soniyagacha kutadi
        request_kwargs={
            "connect_timeout": 30,
            "read_timeout": 30,
        },
    )
    dispatcher = updater.dispatcher

    # command handlers
    dispatcher.add_handler(
        handler=CommandHandler(command=["start"], callback=start)
    )

    # ro'yxatdan o'tish
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text(["🇺🇿 O'zbekcha", "🇷🇺 Русский"]),
            callback=ask_phone,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.contact | Filters.regex(r"^\+998"),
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
            filters=Filters.text(SHAHARLAR),
            callback=choose_city,
        )
    )

    # bosh menyu
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("🍕 Menyu"),
            callback=send_order_type,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("📖 Mening buyurtmalarim"),
            callback=send_orders,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("🍕 Filiallarimiz"),
            callback=send_branch_list,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("☎️ Shikoyat"),
            callback=send_complaint,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("⚙️ Sozlamalar"),
            callback=send_settings,
        )
    )

    # sozlamalar
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("🏙 Shaharni o'zgartirish"),
            callback=ask_city,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("🇺🇿🇷🇺 Tilni o'zgartirish"),
            callback=start,
        )
    )

    # yetkazish / olib ketish va filiallar
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text(["🚙 Yetkazish", "🏃 Olib ketish"]),
            callback=send_branches,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text(FILIALLAR),
            callback=choose_branch,
        )
    )

    # kategoriyalar va mahsulotlar
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text(list(CATEGORIES.keys())),
            callback=send_category,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text(list(PRODUCTS.keys())),
            callback=select_product,
        )
    )

    # savat
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("Savatga qo'shish 🛒"),
            callback=add_to_cart,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("📥 Savat"),
            callback=send_cart,
        )
    )
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("🗑 Savatni tozalash"),
            callback=clear_cart,
        )
    )

    # rasmiylashtirish
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("📝 Rasmiylashtirish"),
            callback=start_checkout,
        )
    )

    # orqaga
    dispatcher.add_handler(
        handler=MessageHandler(
            filters=Filters.text("⬅️ Orqaga"),
            callback=go_back,
        )
    )

    # inline tugmalar: to'lov turi
    dispatcher.add_handler(
        handler=CallbackQueryHandler(
            callback=choose_payment,
            pattern="^pay:",
        )
    )

    # inline tugmalar (mahsulot o'lchami, hamiri, miqdori)
    dispatcher.add_handler(
        handler=CallbackQueryHandler(
            callback=product_inline,
            pattern="^(size:|dough:|qty:|cheese|add|none)",
        )
    )

    updater.start_polling()
    updater.idle()


if __name__ == "__main__":
    main()
