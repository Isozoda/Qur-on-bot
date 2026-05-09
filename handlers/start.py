from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

from data.languages import LANGUAGES
from keyboards.main_menu import main_menu


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if "lang" in context.user_data:
        lang = context.user_data["lang"]
        await update.message.reply_text(
            LANGUAGES[lang]["start"],
            reply_markup=main_menu(lang)
        )
        return

    keyboard = [[
        InlineKeyboardButton("🇹🇯 Тоҷикӣ", callback_data="lang_tj"),
        InlineKeyboardButton("🇷🇺 Русский", callback_data="lang_ru"),
        InlineKeyboardButton("🇬🇧 English", callback_data="lang_en")
    ]]

    await update.message.reply_text(
        "🌐 Забонро интихоб кунед",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def language_select(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()

    lang = query.data.split("_")[1]
    context.user_data["lang"] = lang

    await query.message.reply_text(
        LANGUAGES[lang]["start"],
        reply_markup=main_menu(lang)
    )