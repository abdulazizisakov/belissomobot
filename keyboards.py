from telegram import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    WebAppInfo,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


# ================== RO'YXATDAN O'TISH ==================

lang_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🇺🇿 O'zbekcha"),
            KeyboardButton(text="🇷🇺 Русский"),
        ],
    ],
    resize_keyboard=True,
)


phone_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📱 Mening raqamim", request_contact=True)],
        [KeyboardButton(text="⬅️ Orqaga")],
    ],
    resize_keyboard=True,
)


back_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="⬅️ Orqaga")],
    ],
    resize_keyboard=True,
)


SHAHARLAR = [
    "Toshkent", "Qo'qon",
    "Samarqand", "Andijon",
    "Chirchiq", "Namangan",
    "Buxoro", "Farg'ona",
    "Olmaliq", "Nurafshon",
    "Angren", "Yangiyo'l",
    "Qarshi", "Jizzax",
    "Guliston", "Nukus",
    "Urganch", "Bekobod",
    "Navoiy", "Termiz",
    "Gijduvon", "Kogon",
]

cities_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Toshkent"), KeyboardButton(text="Qo'qon")],
        [KeyboardButton(text="Samarqand"), KeyboardButton(text="Andijon")],
        [KeyboardButton(text="Chirchiq"), KeyboardButton(text="Namangan")],
        [KeyboardButton(text="Buxoro"), KeyboardButton(text="Farg'ona")],
        [KeyboardButton(text="Olmaliq"), KeyboardButton(text="Nurafshon")],
        [KeyboardButton(text="Angren"), KeyboardButton(text="Yangiyo'l")],
        [KeyboardButton(text="Qarshi"), KeyboardButton(text="Jizzax")],
        [KeyboardButton(text="Guliston"), KeyboardButton(text="Nukus")],
        [KeyboardButton(text="Urganch"), KeyboardButton(text="Bekobod")],
        [KeyboardButton(text="Navoiy"), KeyboardButton(text="Termiz")],
        [KeyboardButton(text="Gijduvon"), KeyboardButton(text="Kogon")],
    ],
    resize_keyboard=True,
)


# ================== BOSH MENYU ==================

interactive_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🤩 Interaktiv menyu",
                web_app=WebAppInfo(url="https://bellissimo.uz"),
            ),
        ],
    ],
)


main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🍕 Menyu")],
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
)


settings_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="⬅️ Orqaga"),
            KeyboardButton(text="👤 Ismni o'zgartirish"),
        ],
        [
            KeyboardButton(text="🏙 Shaharni o'zgartirish"),
            KeyboardButton(text="🇺🇿🇷🇺 Tilni o'zgartirish"),
        ],
        [KeyboardButton(text="🚪 Chiqish")],
    ],
    resize_keyboard=True,
)


# ================== BUYURTMA TURI VA FILIALLAR ==================

order_type_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🚙 Yetkazish"),
            KeyboardButton(text="🏃 Olib ketish"),
        ],
        [KeyboardButton(text="⬅️ Orqaga")],
    ],
    resize_keyboard=True,
)


FILIALLAR = [
    "Bellissimo Qorasuv", "Bellissimo Orzu Mahmudova",
    "Bellissimo Marhabo", "Bellissimo Familypark",
    "Bellissimo Samarqand Gilyon", "Bellissimo Samarqand Leninskiy",
    "Bellissimo Registon", "Bellissimo Samarqand City Mall",
]

branches_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="⬅️ Orqaga")],
        [
            KeyboardButton(text="Bellissimo Qorasuv"),
            KeyboardButton(text="Bellissimo Orzu Mahmudova"),
        ],
        [
            KeyboardButton(text="Bellissimo Marhabo"),
            KeyboardButton(text="Bellissimo Familypark"),
        ],
        [
            KeyboardButton(text="Bellissimo Samarqand Gilyon"),
            KeyboardButton(text="Bellissimo Samarqand Leninskiy"),
        ],
        [
            KeyboardButton(text="Bellissimo Registon"),
            KeyboardButton(text="Bellissimo Samarqand City Mall"),
        ],
    ],
    resize_keyboard=True,
)

# Filial joylashuvi: (kenglik, uzunlik)
# Google Maps'da filial ustiga o'ng tugma bosib koordinatani olasiz.
# None bo'lsa, bot xaritani yubormaydi.
FILIAL_LOCATIONS = {
    "Bellissimo Qorasuv": None,
    "Bellissimo Orzu Mahmudova": None,
    "Bellissimo Marhabo": None,
    "Bellissimo Familypark": None,
    "Bellissimo Samarqand Gilyon": None,
    "Bellissimo Samarqand Leninskiy": None,
    "Bellissimo Registon": None,
    "Bellissimo Samarqand City Mall": None,
}


# ================== MENYU: KATEGORIYALAR ==================

categories_keyboard = ReplyKeyboardMarkup(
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
)


pizza_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="⬅️ Orqaga"), KeyboardButton(text="📥 Savat")],
        [KeyboardButton(text="Pepperoni"), KeyboardButton(text="Cheddar donar")],
        [KeyboardButton(text="Bellissimo"), KeyboardButton(text="Go'shtli miks")],
        [KeyboardButton(text="Donar pitsa"), KeyboardButton(text="Pishloqli pitsa")],
        [KeyboardButton(text="Mr. Pep"), KeyboardButton(text="Frimen")],
        [KeyboardButton(text="To'rt fasl")],
    ],
    resize_keyboard=True,
)

drinks_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="⬅️ Orqaga"), KeyboardButton(text="📥 Savat")],
        [KeyboardButton(text="Coca-Cola"), KeyboardButton(text="Fanta")],
        [KeyboardButton(text="Sprite"), KeyboardButton(text="Mineral suv")],
    ],
    resize_keyboard=True,
)

snacks_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="⬅️ Orqaga"), KeyboardButton(text="📥 Savat")],
        [KeyboardButton(text="Kartoshka fri"), KeyboardButton(text="Tovuq qanotchalari")],
        [KeyboardButton(text="Naggetslar"), KeyboardButton(text="Sarimsoqli non")],
    ],
    resize_keyboard=True,
)

salads_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="⬅️ Orqaga"), KeyboardButton(text="📥 Savat")],
        [KeyboardButton(text="Sezar salati"), KeyboardButton(text="Grek salati")],
    ],
    resize_keyboard=True,
)

desserts_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="⬅️ Orqaga"), KeyboardButton(text="📥 Savat")],
        [KeyboardButton(text="Chizkeyk"), KeyboardButton(text="Shokoladli fondan")],
    ],
    resize_keyboard=True,
)

sauces_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="⬅️ Orqaga"), KeyboardButton(text="📥 Savat")],
        [KeyboardButton(text="Pishloqli sous"), KeyboardButton(text="Barbekyu sousi")],
        [KeyboardButton(text="Sarimsoqli sous"), KeyboardButton(text="Ketchup")],
    ],
    resize_keyboard=True,
)

# Kategoriya tugmasi -> o'sha kategoriyaning klaviaturasi
CATEGORIES = {
    "🍕 Pitsa": pizza_keyboard,
    "🥤 Ichimliklar": drinks_keyboard,
    "🔥 Qaynoq gazaklar": snacks_keyboard,
    "🥗 Salatlar": salads_keyboard,
    "🍰 Desertlar": desserts_keyboard,
    "⚪ Souslar": sauces_keyboard,
}


# ================== MAHSULOTLAR ==================
# Narxlar namuna sifatida yozilgan.
# "prices" — o'lchamga qarab narx (pitsa va ichimliklar)
# "price"  — bitta narx (qolganlari)

PRODUCTS = {
    # --- Pitsa ---
    "Pepperoni": {
        "category": "🍕 Pitsa",
        "description": "Pepperoni, motsarella pishlog'i va tomat sousi",
        "prices": {"20sm": 37000, "25sm": 52000, "30sm": 69000, "35sm": 85000},
    },
    "Cheddar donar": {
        "category": "🍕 Pitsa",
        "description": "Donar go'shti, cheddar va motsarella pishlog'i, piyoz",
        "prices": {"20sm": 42000, "25sm": 58000, "30sm": 76000, "35sm": 94000},
    },
    "Bellissimo": {
        "category": "🍕 Pitsa",
        "description": "Mol go'shti, kolbasa, qo'ziqorin, bolgar qalampiri",
        "prices": {"20sm": 45000, "25sm": 62000, "30sm": 81000, "35sm": 99000},
    },
    "Go'shtli miks": {
        "category": "🍕 Pitsa",
        "description": "Mol go'shti, tovuq, kolbasa, motsarella va tomat sousi",
        "prices": {"20sm": 44000, "25sm": 60000, "30sm": 79000, "35sm": 97000},
    },
    "Donar pitsa": {
        "category": "🍕 Pitsa",
        "description": "Donar go'shti, pomidor, piyoz, motsarella va oq sous",
        "prices": {"20sm": 40000, "25sm": 56000, "30sm": 73000, "35sm": 90000},
    },
    "Pishloqli pitsa": {
        "category": "🍕 Pitsa",
        "description": "Motsarella pishlog'i va tomat sousi",
        "prices": {"20sm": 33000, "25sm": 46000, "30sm": 61000, "35sm": 75000},
    },
    "Mr. Pep": {
        "category": "🍕 Pitsa",
        "description": "Bolalar uchun: pepperoni, motsarella va shirin tomat sousi",
        "prices": {"20sm": 35000, "25sm": 49000, "30sm": 64000, "35sm": 78000},
    },
    "Frimen": {
        "category": "🍕 Pitsa",
        "description": "Bolalar uchun: tovuq, kartoshka fri, motsarella",
        "prices": {"20sm": 36000, "25sm": 50000, "30sm": 66000, "35sm": 80000},
    },
    "To'rt fasl": {
        "category": "🍕 Pitsa",
        "description": "Pepperoni, qo'ziqorin, vetchina va pishloqdan 4 bo'lak",
        "prices": {"20sm": 43000, "25sm": 59000, "30sm": 78000, "35sm": 95000},
    },

    # --- Ichimliklar ---
    "Coca-Cola": {
        "category": "🥤 Ichimliklar",
        "description": "Gazlangan ichimlik",
        "prices": {"0.5 L": 9000, "1 L": 13000, "1.5 L": 16000},
    },
    "Fanta": {
        "category": "🥤 Ichimliklar",
        "description": "Apelsin ta'mli gazlangan ichimlik",
        "prices": {"0.5 L": 9000, "1 L": 13000, "1.5 L": 16000},
    },
    "Sprite": {
        "category": "🥤 Ichimliklar",
        "description": "Limon ta'mli gazlangan ichimlik",
        "prices": {"0.5 L": 9000, "1 L": 13000, "1.5 L": 16000},
    },
    "Mineral suv": {
        "category": "🥤 Ichimliklar",
        "description": "Gazsiz ichimlik suvi",
        "prices": {"0.5 L": 5000, "1 L": 7000, "1.5 L": 9000},
    },

    # --- Qaynoq gazaklar ---
    "Kartoshka fri": {
        "category": "🔥 Qaynoq gazaklar",
        "description": "Qovurilgan kartoshka bo'laklari",
        "price": 16000,
    },
    "Tovuq qanotchalari": {
        "category": "🔥 Qaynoq gazaklar",
        "description": "Achchiq sousdagi 6 dona tovuq qanotchasi",
        "price": 32000,
    },
    "Naggetslar": {
        "category": "🔥 Qaynoq gazaklar",
        "description": "Tovuq go'shtidan 6 dona naggets",
        "price": 24000,
    },
    "Sarimsoqli non": {
        "category": "🔥 Qaynoq gazaklar",
        "description": "Sarimsoq va ko'katli issiq non",
        "price": 15000,
    },

    # --- Salatlar ---
    "Sezar salati": {
        "category": "🥗 Salatlar",
        "description": "Tovuq, aysberg, parmezan, suxariklar va Sezar sousi",
        "price": 34000,
    },
    "Grek salati": {
        "category": "🥗 Salatlar",
        "description": "Pomidor, bodring, bolgar qalampiri, zaytun, brinza",
        "price": 30000,
    },

    # --- Desertlar ---
    "Chizkeyk": {
        "category": "🍰 Desertlar",
        "description": "Klassik Nyu-York chizkeyki",
        "price": 25000,
    },
    "Shokoladli fondan": {
        "category": "🍰 Desertlar",
        "description": "Ichi suyuq shokoladli issiq desert",
        "price": 27000,
    },

    # --- Souslar ---
    "Pishloqli sous": {
        "category": "⚪ Souslar",
        "description": "Qaymoqli pishloq sousi",
        "price": 5000,
    },
    "Barbekyu sousi": {
        "category": "⚪ Souslar",
        "description": "Dudlangan ta'mli shirin sous",
        "price": 5000,
    },
    "Sarimsoqli sous": {
        "category": "⚪ Souslar",
        "description": "Sarimsoqli oq sous",
        "price": 5000,
    },
    "Ketchup": {
        "category": "⚪ Souslar",
        "description": "Tomat ketchupi",
        "price": 4000,
    },
}

EXTRA_CHEESE_PRICE = 8000


# ================== MAHSULOT TANLASH ==================

product_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Savatga qo'shish 🛒")],
        [KeyboardButton(text="⬅️ Orqaga")],
    ],
    resize_keyboard=True,
)


pizza_inline_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="20sm", callback_data="size:20sm"),
            InlineKeyboardButton(text="25sm", callback_data="size:25sm"),
            InlineKeyboardButton(text="30sm", callback_data="size:30sm"),
            InlineKeyboardButton(text="35sm", callback_data="size:35sm"),
        ],
        [InlineKeyboardButton(text="⬇️ Hamir turi ⬇️", callback_data="none")],
        [
            InlineKeyboardButton(text="Qalin", callback_data="dough:Qalin"),
            InlineKeyboardButton(text="Yupqa", callback_data="dough:Yupqa"),
        ],
        [InlineKeyboardButton(text="⬇️ Masalliqlarni tanlang ⬇️", callback_data="none")],
        [InlineKeyboardButton(text="🧀 Qo'shimcha pishloq", callback_data="cheese")],
        [
            InlineKeyboardButton(text="➖", callback_data="qty:minus"),
            InlineKeyboardButton(text="➕", callback_data="qty:plus"),
        ],
        [InlineKeyboardButton(text="Savatga qo'shish 🛒", callback_data="add")],
    ],
)

drink_inline_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="0.5 L", callback_data="size:0.5 L"),
            InlineKeyboardButton(text="1 L", callback_data="size:1 L"),
            InlineKeyboardButton(text="1.5 L", callback_data="size:1.5 L"),
        ],
        [
            InlineKeyboardButton(text="➖", callback_data="qty:minus"),
            InlineKeyboardButton(text="➕", callback_data="qty:plus"),
        ],
        [InlineKeyboardButton(text="Savatga qo'shish 🛒", callback_data="add")],
    ],
)

simple_inline_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="➖", callback_data="qty:minus"),
            InlineKeyboardButton(text="➕", callback_data="qty:plus"),
        ],
        [InlineKeyboardButton(text="Savatga qo'shish 🛒", callback_data="add")],
    ],
)


cart_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📝 Rasmiylashtirish")],
        [
            KeyboardButton(text="🗑 Savatni tozalash"),
            KeyboardButton(text="⬅️ Orqaga"),
        ],
    ],
    resize_keyboard=True,
)


payment_inline_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="💳 Karta", callback_data="pay:Karta"),
            InlineKeyboardButton(text="💵 Naqd", callback_data="pay:Naqd"),
        ],
    ],
)
