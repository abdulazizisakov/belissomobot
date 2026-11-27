import random

from telegram import Update, ParseMode
from telegram.ext import CallbackContext

from messages import (
    lang_msg,
    phone_msg,
    code_sent_msg,
    wrong_code_msg,
    city_msg,
    interactive_msg,
    main_menu_msg,
    order_type_msg,
    delivery_msg,
    pickup_msg,
    branch_list_msg,
    categories_msg,
    added_msg,
    choose_first_msg,
    cart_empty_msg,
    cart_cleared_msg,
    orders_msg,
    no_orders_msg,
    payment_msg,
    order_done_msg,
    complaint_msg,
    settings_msg,
    CATEGORY_MSG,
    BRANCH_INFO,
)
from keyboards import (
    lang_keyboard,
    phone_keyboard,
    back_keyboard,
    cities_keyboard,
    interactive_keyboard,
    main_keyboard,
    settings_keyboard,
    order_type_keyboard,
    branches_keyboard,
    categories_keyboard,
    product_keyboard,
    pizza_inline_keyboard,
    drink_inline_keyboard,
    simple_inline_keyboard,
    cart_keyboard,
    payment_inline_keyboard,
    CATEGORIES,
    PRODUCTS,
    FILIAL_LOCATIONS,
    EXTRA_CHEESE_PRICE,
)


# ================== RO'YXATDAN O'TISH ==================

def start(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "lang"

    bot.send_message(
        chat_id=update.message.chat.id,
        text=lang_msg,
        reply_markup=lang_keyboard,
    )


def ask_phone(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "phone"

    bot.send_message(
        chat_id=update.message.chat.id,
        text=phone_msg,
        reply_markup=phone_keyboard,
    )


def send_code(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "code"

    if update.message.contact:
        phone = update.message.contact.phone_number
    else:
        phone = update.message.text

    code = str(random.randint(100000, 999999))
    context.user_data["phone"] = phone
    context.user_data["code"] = code

    # Haqiqiy SMS pullik, shuning uchun kodni terminalga chiqaramiz
    print(f"SMS kod: {phone} -> {code}")

    bot.send_message(
        chat_id=update.message.chat.id,
        text=code_sent_msg,
        reply_markup=back_keyboard,
    )


def check_code(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    code = context.user_data.get("code")

    # Kod so'ralmagan bo'lsa, e'tibor bermaymiz
    if code is None:
        return

    if update.message.text != code:
        bot.send_message(
            chat_id=update.message.chat.id,
            text=wrong_code_msg,
        )
        return

    context.user_data["code"] = None
    ask_city(update, context)


def ask_city(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "city"

    bot.send_message(
        chat_id=update.message.chat.id,
        text=city_msg,
        reply_markup=cities_keyboard,
    )


def choose_city(update: Update, context: CallbackContext) -> None:
    context.user_data["city"] = update.message.text
    open_main_menu(update, context)


# ================== BOSH MENYU ==================

def open_main_menu(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "main"

    bot.send_message(
        chat_id=update.message.chat.id,
        text=interactive_msg,
        reply_markup=interactive_keyboard,
    )
    bot.send_message(
        chat_id=update.message.chat.id,
        text=main_menu_msg,
        reply_markup=main_keyboard,
    )


def send_order_type(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "order_type"

    bot.send_message(
        chat_id=update.message.chat.id,
        text=order_type_msg,
        parse_mode=ParseMode.HTML,
        reply_markup=order_type_keyboard,
    )


def send_branches(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "branches"
    context.user_data["branch_mode"] = "order"

    if update.message.text == "🚙 Yetkazish":
        context.user_data["order_type"] = "delivery"
    elif update.message.text == "🏃 Olib ketish":
        context.user_data["order_type"] = "pickup"

    if context.user_data.get("order_type") == "delivery":
        text = delivery_msg
    else:
        text = pickup_msg

    bot.send_message(
        chat_id=update.message.chat.id,
        text=text,
        reply_markup=branches_keyboard,
    )


def choose_branch(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    branch = update.message.text

    bot.send_message(
        chat_id=update.message.chat.id,
        text=BRANCH_INFO[branch],
        parse_mode=ParseMode.HTML,
    )

    # "Filiallarimiz" bo'limidan kelgan bo'lsa: joylashuvni yuboramiz
    if context.user_data.get("branch_mode") == "info":
        location = FILIAL_LOCATIONS[branch]
        if location:
            bot.send_location(
                chat_id=update.message.chat.id,
                latitude=location[0],
                longitude=location[1],
            )
        return

    # Buyurtma berishdan kelgan bo'lsa: menyuga o'tamiz
    context.user_data["branch"] = branch
    first_name = update.message.from_user.first_name

    bot.send_message(
        chat_id=update.message.chat.id,
        text=interactive_msg,
        reply_markup=interactive_keyboard,
    )
    context.user_data["step"] = "categories"
    bot.send_message(
        chat_id=update.message.chat.id,
        text=f"Sizni ko'rganimizdan xursandmiz, {first_name}! {categories_msg}",
        reply_markup=categories_keyboard,
    )


def send_orders(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "main_section"
    orders = context.user_data.get("orders", [])

    if not orders:
        bot.send_message(
            chat_id=update.message.chat.id,
            text=orders_msg + "\n\n" + no_orders_msg,
            reply_markup=back_keyboard,
        )
        return

    text = orders_msg
    for order in orders:
        text += "\n\n" + order_text(order)

    bot.send_message(
        chat_id=update.message.chat.id,
        text=text,
        parse_mode=ParseMode.HTML,
        reply_markup=back_keyboard,
    )


def send_branch_list(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "main_section"
    context.user_data["branch_mode"] = "info"

    bot.send_message(
        chat_id=update.message.chat.id,
        text=branch_list_msg,
        reply_markup=branches_keyboard,
    )


def send_complaint(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "main_section"

    bot.send_message(
        chat_id=update.message.chat.id,
        text=complaint_msg,
        reply_markup=back_keyboard,
    )


def send_settings(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "main_section"

    bot.send_message(
        chat_id=update.message.chat.id,
        text=settings_msg,
        reply_markup=settings_keyboard,
    )


# ================== MENYU ==================

def send_categories(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "categories"

    bot.send_message(
        chat_id=update.message.chat.id,
        text=categories_msg,
        reply_markup=categories_keyboard,
    )


def send_category(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "products"

    # Kategoriya tugmasi bosilgan bo'lsa eslab qolamiz,
    # "Orqaga" bosilgan bo'lsa avvalgi kategoriyani ishlatamiz
    if update.message.text in CATEGORIES:
        context.user_data["category"] = update.message.text
    category = context.user_data["category"]

    bot.send_message(
        chat_id=update.message.chat.id,
        text=CATEGORY_MSG[category],
        reply_markup=CATEGORIES[category],
    )


def format_price(price: int) -> str:
    return f"{price:,}".replace(",", " ") + " so'm"


def get_price(item: dict) -> int:
    product = PRODUCTS[item["name"]]

    if item["size"]:
        price = product["prices"][item["size"]]
    else:
        price = product["price"]

    if item["cheese"]:
        price = price + EXTRA_CHEESE_PRICE

    return price


def get_title(item: dict) -> str:
    if item["size"]:
        return f"{item['name']} {item['size']}"
    return item["name"]


def product_text(item: dict) -> str:
    product = PRODUCTS[item["name"]]

    text = f"<b>{get_title(item)}</b>\n\n"
    if item["dough"]:
        text += f"Hamir turi: <b>{item['dough']}</b>\n"
    if item["cheese"]:
        text += "Qo'shimcha: <b>🧀 pishloq</b>\n"
    text += f"Miqdor: <b>{item['qty']} ta</b>\n\n"
    text += f"{product['description']}\n\n"
    text += f"Narx: <b>{format_price(get_price(item) * item['qty'])}</b>"
    return text


def get_inline_keyboard(item: dict):
    category = PRODUCTS[item["name"]]["category"]

    if category == "🍕 Pitsa":
        return pizza_inline_keyboard
    elif category == "🥤 Ichimliklar":
        return drink_inline_keyboard
    else:
        return simple_inline_keyboard


def select_product(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    name = update.message.text
    category = PRODUCTS[name]["category"]

    context.user_data["step"] = "product"
    context.user_data["category"] = category

    # Boshlang'ich tanlov
    if category == "🍕 Pitsa":
        size = "20sm"
        dough = "Qalin"
        text = "Pitsa kattaligi va modifikatorni tanlang:"
    elif category == "🥤 Ichimliklar":
        size = "0.5 L"
        dough = None
        text = "Hajmi va miqdorini tanlang:"
    else:
        size = None
        dough = None
        text = "Miqdorini tanlang:"

    item = {
        "name": name,
        "size": size,
        "dough": dough,
        "cheese": False,
        "qty": 1,
    }

    bot.send_message(
        chat_id=update.message.chat.id,
        text=text,
        reply_markup=product_keyboard,
    )

    message = bot.send_message(
        chat_id=update.message.chat.id,
        text=product_text(item),
        parse_mode=ParseMode.HTML,
        reply_markup=get_inline_keyboard(item),
    )

    # Qaysi xabardagi tugmalar ushbu mahsulotga tegishli ekanini eslab qolamiz
    item["message_id"] = message.message_id
    context.user_data["item"] = item


def product_inline(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    query = update.callback_query
    data = query.data
    item = context.user_data.get("item")

    # Eski yoki savatga qo'shib bo'lingan mahsulot tugmasi bosilsa
    if item is None or query.message.message_id != item["message_id"]:
        query.answer("Mahsulotni menyudan qaytadan tanlang")
        return

    if data == "none":
        query.answer()
        return

    if data == "add":
        title = save_to_cart(context)
        query.answer("Savatga qo'shildi ✅")

        context.user_data["step"] = "categories"
        bot.send_message(
            chat_id=query.message.chat.id,
            text=f"✅ {title} savatga qo'shildi!",
        )
        bot.send_message(
            chat_id=query.message.chat.id,
            text=added_msg,
            reply_markup=categories_keyboard,
        )
        return

    old_text = product_text(item)

    if data.startswith("size:"):
        item["size"] = data.split(":")[1]
    elif data.startswith("dough:"):
        item["dough"] = data.split(":")[1]
    elif data == "cheese":
        item["cheese"] = not item["cheese"]
    elif data == "qty:plus":
        item["qty"] = item["qty"] + 1
    elif data == "qty:minus" and item["qty"] > 1:
        item["qty"] = item["qty"] - 1

    query.answer()

    new_text = product_text(item)

    # Faqat biror narsa o'zgargan bo'lsa xabarni yangilaymiz
    if new_text != old_text:
        query.edit_message_text(
            text=new_text,
            parse_mode=ParseMode.HTML,
            reply_markup=get_inline_keyboard(item),
        )


def save_to_cart(context: CallbackContext):
    item = context.user_data.get("item")
    if item is None:
        return None

    details = ""
    if item["dough"]:
        details = f"{item['dough']} hamir"
    if item["cheese"]:
        details = details + ", 🧀 pishloq"

    cart = context.user_data.get("cart", [])
    cart.append({
        "title": get_title(item),
        "details": details,
        "price": get_price(item),
        "qty": item["qty"],
    })
    context.user_data["cart"] = cart
    context.user_data["item"] = None

    return get_title(item)


def add_to_cart(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    title = save_to_cart(context)

    if title is None:
        bot.send_message(
            chat_id=update.message.chat.id,
            text=choose_first_msg,
        )
        return

    context.user_data["step"] = "categories"
    bot.send_message(
        chat_id=update.message.chat.id,
        text=f"✅ {title} savatga qo'shildi!",
    )
    bot.send_message(
        chat_id=update.message.chat.id,
        text=added_msg,
        reply_markup=categories_keyboard,
    )


def cart_text(cart: list) -> str:
    text = "🧾 <b>Chek</b>\n"
    total = 0
    number = 1

    for item in cart:
        item_total = item["price"] * item["qty"]
        total = total + item_total

        text += f"\n<b>{number}. {item['title']}</b>"
        if item["details"]:
            text += f" ({item['details']})"
        text += (
            f"\n    {item['qty']} x {format_price(item['price'])}"
            f" = {format_price(item_total)}\n"
        )
        number = number + 1

    text += f"\n<b>Jami: {format_price(total)}</b>"
    return text


def send_cart(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["step"] = "cart"
    cart = context.user_data.get("cart", [])

    if not cart:
        bot.send_message(
            chat_id=update.message.chat.id,
            text=cart_empty_msg,
            reply_markup=back_keyboard,
        )
        return

    bot.send_message(
        chat_id=update.message.chat.id,
        text=cart_text(cart),
        parse_mode=ParseMode.HTML,
        reply_markup=cart_keyboard,
    )


def clear_cart(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    context.user_data["cart"] = []
    context.user_data["step"] = "categories"

    bot.send_message(
        chat_id=update.message.chat.id,
        text=cart_cleared_msg,
        reply_markup=categories_keyboard,
    )


# ================== RASMIYLASHTIRISH ==================

def start_checkout(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    cart = context.user_data.get("cart", [])

    if not cart:
        bot.send_message(
            chat_id=update.message.chat.id,
            text=cart_empty_msg,
            reply_markup=back_keyboard,
        )
        return

    context.user_data["step"] = "checkout"

    bot.send_message(
        chat_id=update.message.chat.id,
        text=cart_text(cart),
        parse_mode=ParseMode.HTML,
        reply_markup=back_keyboard,
    )
    bot.send_message(
        chat_id=update.message.chat.id,
        text=payment_msg,
        reply_markup=payment_inline_keyboard,
    )


def choose_payment(update: Update, context: CallbackContext) -> None:
    bot = context.bot
    query = update.callback_query
    cart = context.user_data.get("cart", [])

    # Tugma ikki marta bosilsa yoki savat bo'sh bo'lsa
    if not cart:
        query.answer("Savatingiz bo'sh")
        return

    query.answer("Tanlandi ✅")

    orders = context.user_data.get("orders", [])
    total = 0
    for item in cart:
        total = total + item["price"] * item["qty"]

    if context.user_data.get("order_type") == "delivery":
        order_type = "🚙 Yetkazib berish"
    else:
        order_type = "🏃 Olib ketish"

    order = {
        "number": len(orders) + 1,
        "items": cart,
        "total": total,
        "payment": query.data.split(":")[1],
        "order_type": order_type,
        "branch": context.user_data.get("branch", "-"),
    }
    orders.append(order)
    context.user_data["orders"] = orders

    # Buyurtma berildi, savatni bo'shatamiz
    context.user_data["cart"] = []
    context.user_data["step"] = "main"

    query.edit_message_text(text=f"To'lov turi: {order['payment']} ✅")

    bot.send_message(
        chat_id=query.message.chat.id,
        text=(
            "✅ Buyurtmangiz qabul qilindi!\n\n"
            + order_text(order)
            + "\n\n"
            + order_done_msg
        ),
        parse_mode=ParseMode.HTML,
        reply_markup=main_keyboard,
    )


def order_text(order: dict) -> str:
    text = f"📦 <b>Buyurtma №{order['number']}</b>\n"
    text += f"{order['order_type']}: {order['branch']}\n"
    text += f"To'lov turi: {order['payment']}\n\n"
    text += cart_text(order["items"])
    return text


# ================== ORQAGA ==================

def go_back(update: Update, context: CallbackContext) -> None:
    step = context.user_data.get("step")

    if step == "phone":
        start(update, context)
    elif step == "code":
        ask_phone(update, context)
    elif step == "branches":
        send_order_type(update, context)
    elif step == "categories":
        send_branches(update, context)
    elif step == "products":
        send_categories(update, context)
    elif step == "product":
        send_category(update, context)
    elif step == "cart":
        send_categories(update, context)
    elif step == "checkout":
        send_cart(update, context)
    else:
        open_main_menu(update, context)
