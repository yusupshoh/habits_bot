from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

mainMenu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="⚙️ Odatlar", callback_data="habits"),
            InlineKeyboardButton(text="📊 Statistika", callback_data="static"),
        ],
        [
            InlineKeyboardButton(text="📝 Odatlar ruyhati", callback_data="habits_list"),
        ]
    ]
)

habitsMenu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="📈 Odat shakllantirish", callback_data="habits_formation"),
        ],
        [
            InlineKeyboardButton(text="📉 Odatni kamaytish", callback_data="habits_min"),
        ],
        [
            InlineKeyboardButton(text="❌ Odatni yo`qotish", callback_data="habits_zero"),
        ]
    ]
)

for_static = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Shakllanayotgan", callback_data="formation"),
        ],
        [
            InlineKeyboardButton(text="Kamayotgan", callback_data="minimum"),
        ],
        [
            InlineKeyboardButton(text="Yo'qalayotgan", callback_data="zero"),
        ]
    ]
)