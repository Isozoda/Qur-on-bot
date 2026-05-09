from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

from services.pagination import surah_keyboard
from data.reciters import RECITERS
from data.surahs import SURAH_NAMES
from services.api import get_audio


# 📖 менюи сураҳо
async def surah_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "📖 Сура интихоб кунед",
        reply_markup=surah_keyboard(0)
    )


# 🔘 обработкаи кнопкаҳо
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()

    data = query.data


    # 🔄 pagination
    if data.startswith("page_"):

        page = int(data.split("_")[1])

        await query.edit_message_reply_markup(
            reply_markup=surah_keyboard(page)
        )


    # 📖 сура интихоб шуд
    elif data.startswith("surah_"):

        surah = data.split("_")[1]
        context.user_data["surah"] = surah

        keyboard = []

        for name in RECITERS:
            keyboard.append([
                InlineKeyboardButton(
                    name,
                    callback_data=f"reciter_{name}"
                )
            ])

        await query.edit_message_text(
            "🎧 Қориро интихоб кунед",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )


    # 🎧 қори интихоб шуд
    elif data.startswith("reciter_"):

        name = data.split("_")[1]

        surah = context.user_data.get("surah")

        if not surah:
            await query.message.reply_text("❌ Сура интихоб нашуд")
            return

        reciter_id = RECITERS[name]
        surah_name = SURAH_NAMES[int(surah) - 1]

        await query.message.reply_text("⏳ Боргирии сура...")

        # 🔥 гирифтани аудио (ПУРРА)
        audio_file = await get_audio(reciter_id, surah, surah_name)

        if not audio_file:
            await query.message.reply_text("❌ Аудио ёфт нашуд")
            return

        # 🔊 фиристодан
        await query.message.reply_audio(
            audio=audio_file,
            title=f"Сура {surah_name}",
            performer=name
        )