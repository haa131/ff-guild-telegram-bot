import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "🔥 Welcome to HASAN Glory Bot!\n"
        "Guild: R-EW_ESPORTS\n"
        "Server: Bangladesh 🇧🇩\n\n"
        "Use /help to see commands."
    )

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(
        message,
        "/guild - Guild information\n"
        "/rank - Member ranking\n"
        "/top - Top members"
    )

@bot.message_handler(commands=['guild'])
def guild(message):
    bot.reply_to(
        message,
        "🔥 R-EW_ESPORTS\n"
        "Guild ID: 3094073680\n"
        "Server: Bangladesh"
    )

bot.infinity_polling()
