from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from data.surahs import SURAH_NAMES

def build_surah_keyboard():

    keyboard = []

    for i,name in enumerate(SURAH_NAMES):

        keyboard.append([
            InlineKeyboardButton(
                f"{i+1}. {name}",
                callback_data=f"surah_{i+1}"
            )
        ])

    return InlineKeyboardMarkup(keyboard)

SURAH_KEYBOARD = build_surah_keyboard()