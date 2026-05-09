from telegram import Update
from telegram.ext import ContextTypes

from handlers.surah import surah_menu


async def menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    # агар message нест → баромад
    if not update.message:
        return

    text = update.message.text

    # 📖 Сураҳо (TJ / RU / EN)
    if (
        "Сура" in text
        or "Сураҳо" in text
        or "Суры" in text
        or "Surah" in text
        or "Surahs" in text
    ):
        await surah_menu(update, context)