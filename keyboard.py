from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup , Message , KeyboardButton, ReplyKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder , ReplyKeyboardBuilder
from kitoblar import shaharlar_1 , shaharlar_2 , shaharlar_3 , shaharlar_4 , shaharlar_5 , shaharlar_6 , shaharlar_7 , shaharlar_8 , shaharlar_9 , shaharlar_10 , shaharlar_11 , shaharlar_12


oddiy_button_0 = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🌤 Ob-havo malumotlari"),
            KeyboardButton(text="💸 Valyuta konvertori")
        ],

    ],
    resize_keyboard=True
)


oddiy_button_1 = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🌤 Ob-havo malumotlari"),
            KeyboardButton(text="💸 Valyuta konvertori")
        ],

    ],
    resize_keyboard=True
)

inline_button_0 = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="🔄 Ortga qaytish" , callback_data="ortga")
        ]
    ]
)

oddiy_button = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🔄 Ortga qaytish")
        ],
        [
            KeyboardButton(text="Andijon viloyati"),
            KeyboardButton(text="Buxoro viloyati")
        ],
        [
            KeyboardButton(text="Farg'ona viloyati"),
            KeyboardButton(text="Jizzax viloyati")
        ],
        [   
            KeyboardButton(text="Xorazm viloyati"),
            KeyboardButton(text="Namangan viloyati")
        ],
        [
            KeyboardButton(text="Navoiy viloyati"),
            KeyboardButton(text="Qashqadaryo viloyati")
        ],
        [   
            KeyboardButton(text="Samarqand viloyati"),
            KeyboardButton(text="Sirdaryo viloyati")
        ],
        [
            KeyboardButton(text="Surxondaryo viloyati"),
            KeyboardButton(text="Toshkent viloyati")
        ],
    ],
    resize_keyboard=True
)


inline_button_1 = InlineKeyboardBuilder()
for i in shaharlar_1:
    inline_button_1.add(InlineKeyboardButton(text=f"{i["shahar"]} shahri" , callback_data=f"shahar1_{i["id"]}"))
inline_button_1.adjust(2,2)

inline_button_2 = InlineKeyboardBuilder()
for i in shaharlar_2:
    inline_button_2.add(InlineKeyboardButton(text=f"{i["shahar"]} shahri" , callback_data=f"shahar2_{i["id"]}"))
inline_button_2.adjust(2,2)

inline_button_3 = InlineKeyboardBuilder()
for i in shaharlar_3:
    inline_button_3.add(InlineKeyboardButton(text=f"{i["shahar"]} shahri" , callback_data=f"shahar3_{i["id"]}"))
inline_button_3.adjust(2,2)

inline_button_4 = InlineKeyboardBuilder()
for i in shaharlar_4:
    inline_button_4.add(InlineKeyboardButton(text=f"{i["shahar"]} shahri" , callback_data=f"shahar4_{i["id"]}"))
inline_button_4.adjust(2,2)

inline_button_5 = InlineKeyboardBuilder()
for i in shaharlar_5:
    inline_button_5.add(InlineKeyboardButton(text=f"{i["shahar"]} shahri" , callback_data=f"shahar5_{i["id"]}"))
inline_button_5.adjust(2,2)

inline_button_6 = InlineKeyboardBuilder()
for i in shaharlar_6:
    inline_button_6.add(InlineKeyboardButton(text=f"{i["shahar"]} shahri" , callback_data=f"shahar6_{i["id"]}"))
inline_button_6.adjust(2,2)

inline_button_7 = InlineKeyboardBuilder()
for i in shaharlar_7:
    inline_button_7.add(InlineKeyboardButton(text=f"{i["shahar"]} shahri" , callback_data=f"shahar7_{i["id"]}"))
inline_button_7.adjust(2,2)

inline_button_8 = InlineKeyboardBuilder()
for i in shaharlar_8:
    inline_button_8.add(InlineKeyboardButton(text=f"{i["shahar"]} shahri" , callback_data=f"shahar8_{i["id"]}"))
inline_button_8.adjust(2,2)

inline_button_9 = InlineKeyboardBuilder()
for i in shaharlar_9:
    inline_button_9.add(InlineKeyboardButton(text=f"{i["shahar"]} shahri" , callback_data=f"shahar9_{i["id"]}"))
inline_button_9.adjust(2,2)

inline_button_10 = InlineKeyboardBuilder()
for i in shaharlar_10:
    inline_button_10.add(InlineKeyboardButton(text=f"{i["shahar"]} shahri" , callback_data=f"shahar10_{i["id"]}"))
inline_button_10.adjust(2,2)

inline_button_11 = InlineKeyboardBuilder()
for i in shaharlar_11:
    inline_button_11.add(InlineKeyboardButton(text=f"{i["shahar"]} shahri" , callback_data=f"shahar11_{i["id"]}"))
inline_button_11.adjust(2,2)

inline_button_12= InlineKeyboardBuilder()
for i in shaharlar_12:
    inline_button_12.add(InlineKeyboardButton(text=f"{i["shahar"]} shahri" , callback_data=f"shahar12_{i["id"]}"))
inline_button_12.adjust(2,2)




# oddiy_button1 = ReplyKeyboardMarkup(
#     keyboard=[
#         [
#             KeyboardButton(text="")
#         ]
#     ]
# )



