from telebot.types import ReplyKeyboardMarkup,KeyboardButton


def register_btn():
    markup=ReplyKeyboardMarkup(resize_keyboard=True)
    btn=KeyboardButton("Ro'yxatdan o'tish")
    markup.add(btn)
    return markup


def phone_btn():
    markup=ReplyKeyboardMarkup(resize_keyboard=True)
    btn=KeyboardButton("Kontakt ulashish", request_contact=True)
    markup.add(btn)
    return markup