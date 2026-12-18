
import telebot
import random

TOKEN = "токенчик"

bot = telebot.TeleBot(TOKEN)

otvety = {}

@bot.message_handler(commands=['start'])
def darova(message):
    bot.send_message(
        message.chat.id,
        "Привет! Чтобы начать игру, пропиши /game"
    )

@bot.message_handler(commands=['game'])
def start(message):
    chat_id = message.chat.id

    otvety[chat_id] = random.randint(1, 5)

    bot.send_message(
        chat_id,
        "Выбери цвет! 🎮"
    )
    bot.send_message(
        chat_id,
        "1 🔴  2 🔵  3 🟡  4 🟢  5 ⚫"
    )

@bot.message_handler(func=lambda message: True)
def igra(message):
    chat_id = message.chat.id

    if chat_id not in otvety:
        bot.send_message(chat_id, "Сначала пропиши /game")
        return

    if message.text not in ["1", "2", "3", "4", "5"]:
        bot.send_message(chat_id, "Пиши число от 1 до 5 ❤️")
        return

    chislo = int(message.text)
    otvet = otvety[chat_id]

    if chislo == otvet:
        bot.send_message(chat_id, "Угадал! 🎉")
    else:
        bot.send_message(chat_id, "Не угадал! Попробуй ещё 😈")

    bot.send_message(chat_id, "Давай по новой!")
    otvety[chat_id] = random.randint(1, 5)

    bot.send_message(
        chat_id,
        "1 🔴  2 🔵  3 🟡  4 🟢  5 ⚫"
    )

bot.infinity_polling()
