from confic import TOKEN
from logic import *
import telebot

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def send_start(message):
    bot.reply_to(message, "Привет, это твой Телеграмбот, который рассказывает о глобальном потеплении")

@bot.message_handler(func=lambda message: True)
def send_no_command(message):
    user_text = message.text
    bot.send_message(message.chat.id,f"Вы сказали: {user_text}. Такой комманды нет.")

bot.infinity_polling()