import telebot, random, os
from Bot_logic import get_class
# Замени 'TOKEN' на токен твоего бота
# Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("8376680657:AAF5g63NTUQ5S17levtfiyynZrPziDBaM_Y")


@bot.message_handler(commands=['start'])
def send_welcome(message):
    name = message.from_user.first_name
    bot.reply_to(message, f'Привет,{name}! Я бот {bot.get_me().first_name}!')


@bot.message_handler(commands=['help'])
def send_help(message):
    bot.reply_to(message, f'/start /hello /bye /clear - активные команды')


@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")


@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")


@bot.message_handler(commands=['clear'])
def send_clear(message):
    clears = random.choice(os.listdir('images'))

    with open(f'images/{clears}', 'rb') as f:
        bot.send_photo(message.chat.id, f)

@bot.message_handler(content_types=['photo'])

def send_photo(message):
    if not message.photo:
        return bot.send_message(message.chat.id,"картинка не загрузилась")
    file_info = bot.get_file(message.photo[-1].file_id)
    file_name = file_info.file_path.split('/')[-1]
    downloaded_file = bot.download_file(file_info.file_path)
    with open(file_name, 'wb') as new_file:
        new_file.write(downloaded_file)
    resolt = get_class(model_path="keras_model.h5", labels_path="labels.txt", image_path=file_name)
    bot.send_message(message.chat.id, resolt)

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)


bot.polling()