import telebot , os, random
from bot_logic import gen_pass , gen_rnd_smile , get_duck_image_url , get_class
# Замени 'TOKEN' на токен твоего бота
# Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("TOKEN")

# Обработчик команды '/start' и '/hello'
@bot.message_handler(commands=['start', 'hello'])
def send_welcome(message):
    name = message.from_user.first_name
    bot.reply_to(message, f'Привет, {name}! Я бот {bot.get_me().first_name}!')

@bot.message_handler(commands=['help'])
def send_help(message):
    bot.reply_to(message, "Вот все команды: '/start', '/hello', '/heh', '/bye', '/bebebe', '/gen_pass', '/make_smile', '/mem', '/duck', '/chat_id'")

 # Обработчик команды '/heh'
@bot.message_handler(commands=['heh'])
def send_heh(message):
    count_heh = int(message.text.split()[1]) if len(message.text.split()) > 1 else 5
    bot.reply_to(message, "he" * count_heh)

@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['bebebe'])
def send_bebebe(message):
    bot.reply_to(message, ">:(")

@bot.message_handler(commands=['gen_pass'])
def send_pass(message):
    bot.reply_to(message,'Напишите длину пароля:')
    bot.register_next_step_handler(message, send_pass)
def send_pass(message):
    len_pass = int(message.text)
    if len_pass <= 4000:
        bot.reply_to(message, f"Вот ваш пароль: {gen_pass(len_pass)}")
    else:
        bot.reply_to(message, "Длина паролья слишком блоьшая!")

@bot.message_handler(commands=['secret_comand'])
def send_bebebe(message):
    bot.reply_to(message, "Поздравляю! Ты нашёл секретную команду! XD")

@bot.message_handler(commands=['make_smile'])
def send_bebebe(message):
    bot.reply_to(message, gen_rnd_smile())

@bot.message_handler(commands=['mem'])
def send_mem(message):
    random_image = random.choice(os.listdir('E:/ПРОГРАММЫ/проги pyton/kodland/tg/images'))  #ПУТЬ ВАЩЕ ИМБА
    with open(f'E:/ПРОГРАММЫ/проги pyton/kodland/tg/images/{random_image}', 'rb') as f:  #🤣
        bot.send_photo(message.chat.id, f) 

@bot.message_handler(commands=['duck'])
def duck(message):
    '''По команде duck вызывает функцию get_duck_image_url и отправляет URL изображения утки'''
    image_url = get_duck_image_url()
    bot.reply_to(message, image_url)

@bot.message_handler(commands=['chat_id'])
def send_bebebe(message):
    id = message.chat.id
    bot.reply_to(message, f'Вот айди чата: {id}')

@bot.message_handler(content_types=['photo'])
def send_photo(message):
    if not message.photo:
        return bot.send_message(message.chat.id, "Картинка не прогрузилась. Попробуйте ещё раз")
    file_info = bot.get_file(message.photo[-1].file_id)
    file_name = file_info.file_path.split('/')[-1]
    downloaded_file = bot.download_file(file_info.file_path)
    with open(file_name, 'wb') as new_file:
        new_file.write(downloaded_file)

    result = get_class(model_path="keras_model.h5", labels_path="labels.txt", image_path=file_name)
    bot.send_message(message.chat.id, result)



@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

bot.polling()


