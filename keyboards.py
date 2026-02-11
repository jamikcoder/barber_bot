from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🖼 NARXLAR")],
            [KeyboardButton(text="📋 NAVBATLAR RO‘YXATI")],
            [KeyboardButton(text="⏰ NAVBAT BAND QILISH")],
            [KeyboardButton(text="👤 MENING NAVBATIM")],
            [KeyboardButton(text="📍 JOYLASHUV")]
        ],
        resize_keyboard=True
    )

def back_menu():
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="🔙 ORQAGA")]],
        resize_keyboard=True
    )

def contact_kb():
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="📞 KONTAKT ULASHISH", request_contact=True)]],
        resize_keyboard=True
    )

def time_buttons(times):
    keyboard = [[KeyboardButton(text=t)] for t in times]
    keyboard.append([KeyboardButton(text="🔙 ORQAGA")])
    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)
