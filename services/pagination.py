from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from data.surahs import SURAH_NAMES

def surah_keyboard(page=0, per_page=10):

    start = page * per_page
    end = start + per_page

    keyboard = []

    for i in range(start, min(end, len(SURAH_NAMES))):
        keyboard.append([
            InlineKeyboardButton(
                f"{i+1}. {SURAH_NAMES[i]}",
                callback_data=f"surah_{i+1}"
            )
        ])

    nav = []

    if page > 0:
        nav.append(InlineKeyboardButton("⬅️", callback_data=f"page_{page-1}"))

    if end < len(SURAH_NAMES):
        nav.append(InlineKeyboardButton("➡️", callback_data=f"page_{page+1}"))

    if nav:
        keyboard.append(nav)

    return InlineKeyboardMarkup(keyboard)