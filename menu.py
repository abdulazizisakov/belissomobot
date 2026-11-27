# Menyu ma'lumotlari.
# Narxlar va tavsiflar namuna sifatida yozilgan, haqiqiy menyu bilan
# almashtirishingiz mumkin.


CATEGORIES = {
    "🍕 Pitsa": {
        "list_text": "Pitsani tanlang 🍕",
        "product_text": "Pitsa kattaligi va modifikatorni tanlang:",
    },
    "🥤 Ichimliklar": {
        "list_text": "Ichimlikni tanlang 🥤",
        "product_text": "Hajmi va miqdorini tanlang:",
    },
    "🔥 Qaynoq gazaklar": {
        "list_text": "Gazakni tanlang 🔥",
        "product_text": "Miqdorini tanlang:",
    },
    "🥗 Salatlar": {
        "list_text": "Salatni tanlang 🥗",
        "product_text": "Miqdorini tanlang:",
    },
    "🍰 Desertlar": {
        "list_text": "Desertni tanlang 🍰",
        "product_text": "Miqdorini tanlang:",
    },
    "⚪ Souslar": {
        "list_text": "Sousni tanlang ⚪",
        "product_text": "Miqdorini tanlang:",
    },
}


PIZZA_DOUGHS = ["Qalin", "Yupqa"]
PIZZA_EXTRAS = {
    "Qo'shimcha pishloq": 8000,
}


PRODUCTS = {
    # ---------- Pitsa ----------
    "Pepperoni": {
        "category": "🍕 Pitsa",
        "description": "Pepperoni, motsarella pishlog'i va tomat sousi",
        "sizes": {"20sm": 37000, "25sm": 52000, "30sm": 69000, "35sm": 85000},
        "doughs": PIZZA_DOUGHS,
        "extras": PIZZA_EXTRAS,
    },
    "Cheddar donar": {
        "category": "🍕 Pitsa",
        "description": "Donar go'shti, cheddar va motsarella pishlog'i, piyoz, sous",
        "sizes": {"20sm": 42000, "25sm": 58000, "30sm": 76000, "35sm": 94000},
        "doughs": PIZZA_DOUGHS,
        "extras": PIZZA_EXTRAS,
    },
    "Bellissimo": {
        "category": "🍕 Pitsa",
        "description": "Mol go'shti, kolbasa, qo'ziqorin, bolgar qalampiri, motsarella",
        "sizes": {"20sm": 45000, "25sm": 62000, "30sm": 81000, "35sm": 99000},
        "doughs": PIZZA_DOUGHS,
        "extras": PIZZA_EXTRAS,
    },
    "Go'shtli miks": {
        "category": "🍕 Pitsa",
        "description": "Mol go'shti, tovuq, kolbasa, motsarella va tomat sousi",
        "sizes": {"20sm": 44000, "25sm": 60000, "30sm": 79000, "35sm": 97000},
        "doughs": PIZZA_DOUGHS,
        "extras": PIZZA_EXTRAS,
    },
    "Donar pitsa": {
        "category": "🍕 Pitsa",
        "description": "Donar go'shti, pomidor, piyoz, motsarella va oq sous",
        "sizes": {"20sm": 40000, "25sm": 56000, "30sm": 73000, "35sm": 90000},
        "doughs": PIZZA_DOUGHS,
        "extras": PIZZA_EXTRAS,
    },
    "Pishloqli pitsa": {
        "category": "🍕 Pitsa",
        "description": "Motsarella pishlog'i va tomat sousi",
        "sizes": {"20sm": 33000, "25sm": 46000, "30sm": 61000, "35sm": 75000},
        "doughs": PIZZA_DOUGHS,
        "extras": PIZZA_EXTRAS,
    },
    "Mr. Pep": {
        "category": "🍕 Pitsa",
        "description": "Bolalar uchun: pepperoni, motsarella va shirin tomat sousi",
        "sizes": {"20sm": 35000, "25sm": 49000},
        "doughs": PIZZA_DOUGHS,
        "extras": PIZZA_EXTRAS,
    },
    "Frimen": {
        "category": "🍕 Pitsa",
        "description": "Bolalar uchun: tovuq, kartoshka fri, motsarella",
        "sizes": {"20sm": 36000, "25sm": 50000},
        "doughs": PIZZA_DOUGHS,
        "extras": PIZZA_EXTRAS,
    },
    "To'rt fasl": {
        "category": "🍕 Pitsa",
        "description": "Pepperoni, qo'ziqorin, vetchina va pishloqdan iborat 4 bo'lak",
        "sizes": {"20sm": 43000, "25sm": 59000, "30sm": 78000, "35sm": 95000},
        "doughs": PIZZA_DOUGHS,
        "extras": PIZZA_EXTRAS,
    },

    # ---------- Ichimliklar ----------
    "Coca-Cola": {
        "category": "🥤 Ichimliklar",
        "description": "Gazlangan ichimlik",
        "sizes": {"0.5 L": 9000, "1 L": 13000, "1.5 L": 16000},
    },
    "Fanta": {
        "category": "🥤 Ichimliklar",
        "description": "Apelsin ta'mli gazlangan ichimlik",
        "sizes": {"0.5 L": 9000, "1 L": 13000, "1.5 L": 16000},
    },
    "Sprite": {
        "category": "🥤 Ichimliklar",
        "description": "Limon ta'mli gazlangan ichimlik",
        "sizes": {"0.5 L": 9000, "1 L": 13000, "1.5 L": 16000},
    },
    "Mineral suv": {
        "category": "🥤 Ichimliklar",
        "description": "Gazsiz ichimlik suvi",
        "sizes": {"0.5 L": 5000, "1 L": 7000},
    },
    "Apelsin sharbati": {
        "category": "🥤 Ichimliklar",
        "description": "Tabiiy apelsin sharbati",
        "sizes": {"1 L": 18000},
    },

    # ---------- Qaynoq gazaklar ----------
    "Kartoshka fri": {
        "category": "🔥 Qaynoq gazaklar",
        "description": "Qovurilgan kartoshka bo'laklari",
        "sizes": {"Kichik": 14000, "Katta": 19000},
    },
    "Tovuq qanotchalari": {
        "category": "🔥 Qaynoq gazaklar",
        "description": "Achchiq sousdagi tovuq qanotchalari",
        "sizes": {"6 dona": 32000, "12 dona": 59000},
    },
    "Naggetslar": {
        "category": "🔥 Qaynoq gazaklar",
        "description": "Tovuq go'shtidan naggetslar",
        "sizes": {"6 dona": 24000, "9 dona": 33000},
    },
    "Sarimsoqli non": {
        "category": "🔥 Qaynoq gazaklar",
        "description": "Sarimsoq va ko'katli issiq non",
        "sizes": {"1 porsiya": 15000},
    },

    # ---------- Salatlar ----------
    "Sezar salati": {
        "category": "🥗 Salatlar",
        "description": "Tovuq, aysberg, parmezan, suxariklar va Sezar sousi",
        "sizes": {"1 porsiya": 34000},
    },
    "Grek salati": {
        "category": "🥗 Salatlar",
        "description": "Pomidor, bodring, bolgar qalampiri, zaytun, brinza",
        "sizes": {"1 porsiya": 30000},
    },

    # ---------- Desertlar ----------
    "Chizkeyk": {
        "category": "🍰 Desertlar",
        "description": "Klassik Nyu-York chizkeyki",
        "sizes": {"1 bo'lak": 25000},
    },
    "Shokoladli fondan": {
        "category": "🍰 Desertlar",
        "description": "Ichi suyuq shokoladli issiq desert",
        "sizes": {"1 dona": 27000},
    },

    # ---------- Souslar ----------
    "Pishloqli sous": {
        "category": "⚪ Souslar",
        "description": "Qaymoqli pishloq sousi",
        "sizes": {"1 dona": 5000},
    },
    "Barbekyu sousi": {
        "category": "⚪ Souslar",
        "description": "Dudlangan ta'mli shirin sous",
        "sizes": {"1 dona": 5000},
    },
    "Sarimsoqli sous": {
        "category": "⚪ Souslar",
        "description": "Sarimsoqli oq sous",
        "sizes": {"1 dona": 5000},
    },
    "Ketchup": {
        "category": "⚪ Souslar",
        "description": "Tomat ketchupi",
        "sizes": {"1 dona": 4000},
    },
}