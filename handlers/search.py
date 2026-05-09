from telegram import Update
from telegram.ext import ContextTypes
from data.surahs import SURAH_NAMES

async def search_surah(update:Update,context:ContextTypes.DEFAULT_TYPE):

    text = update.message.text.lower()

    results = []

    for i,name in enumerate(SURAH_NAMES):

        if text in name.lower():

            results.append(f"{i+1}. {name}")

    if results:

        await update.message.reply_text("\n".join(results))

    else:

        await update.message.reply_text("Сура ёфт нашуд")