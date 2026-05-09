from telegram import ReplyKeyboardMarkup

def main_menu(lang):
    return ReplyKeyboardMarkup(
        [["📖 Сураҳо"]],
        resize_keyboard=True
    )