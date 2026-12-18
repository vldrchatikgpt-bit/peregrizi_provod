import telebot
import random

bot = telebot.TeleBot("9150366653:AAGg6HCJuoqHH46_LKOM7saYy2jYf3nXLgw")

otvet = 0

@bot.message_handler(commands=['start'])
def darova(message):
    bot.send_message(message.chat.id, "ало это не то пропиши /game")
    bot.send_message(message.chat.id, "пж")
    
@bot.message_handler(commands=['game'])
def start(message):
    global otvet

    otvet = random.randint(1, 5)

    bot.send_message(message.chat.id, "выбери провод твар")
    bot.send_message(message.chat.id, "1 🔴2 🔵3 🟡4 🟢5 ⚫️")


@bot.message_handler(func=lambda message: True)
def igra(message):
    global otvet

    if message.text == "1" or message.text == "2" or message.text == "3" or message.text == "4" or message.text == "5":

        chislo = int(message.text)

        if chislo == otvet:
            bot.send_message(message.chat.id, "ну ладно ты будешь жить")
        else:
            bot.send_message(message.chat.id, "ты перегрыз провод другому! купи мозги!")

        otvet = random.randint(1, 5)
    bot.send_message(message.chat.id, "давай по новой миша")
    bot.send_message(message.chat.id, "1 🔴2 🔵3 🟡4 🟢5 ⚫️")

    else:
        bot.send_message(message.chat.id, "пиши число ghblehjr <3")


bot.polling(none_stop=True)


import telebot
import random

TOKEN = "токенчик"

bot = telebot.TeleBot(TOKEN)

otvety = {}

@bot.message_handler(commands=['start'])
def darova(message):
    bot.send_message(
        message.chat.id,
        "ало это не то пропиши /game"
    )

@bot.message_handler(commands=['game'])
def start(message):
    chat_id = message.chat.id

    otvety[chat_id] = random.randint(1, 5)

    bot.send_message(
        chat_id,
        "выбери провод"
    )
    bot.send_message(
        chat_id,
        "1 🔴  2 🔵  3 🟡  4 🟢  5 ⚫"
    )

@bot.message_handler(func=lambda message: True)
def igra(message):
    chat_id = message.chat.id

    if chat_id not in otvety:
        bot.send_message(chat_id, "ало это не то пропиши /game")
        return

    if message.text not in ["1", "2", "3", "4", "5"]:
        bot.send_message(chat_id, "пиши от 1 до 5")
        return

    chislo = int(message.text)
    otvet = otvety[chat_id]

    if chislo == otvet:
        bot.send_message(chat_id, "ну молодец")
    else:
        bot.send_message(chat_id, "ахахв не угадал)

    bot.send_message(chat_id, "Давай по новой")
    otvety[chat_id] = random.randint(1, 5)

    bot.send_message(
        chat_id,
        "1 🔴  2 🔵  3 🟡  4 🟢  5 ⚫"
    )

bot.infinity_polling()
