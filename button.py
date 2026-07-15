from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from aiogram.types import KeyboardButton, InlineKeyboardButton

def get_main_menu():
    builder = ReplyKeyboardBuilder()
    builder.add(KeyboardButton(text="👕 Erkaklar kiyimi"))
    builder.add(KeyboardButton(text="👗 Ayollar kiyimi"))
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)

def get_men_inline():
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text="👖 Baggy Jeans — 220 000 so'm", callback_data="buy_m_baggy"))
    builder.add(InlineKeyboardButton(text="👕 Oq futbolka 'Angel' — 180 000 so'm", callback_data="buy_m_angel"))
    builder.adjust(1)
    return builder.as_markup()

def get_women_inline():
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text="👖 Baggy Jeans — 220 000 so'm", callback_data="buy_w_baggy"))
    builder.add(InlineKeyboardButton(text="🧥 Kardigan (Kofta) — 190 000 so'm", callback_data="buy_w_kardigan"))
    builder.adjust(1)
    return builder.as_markup()