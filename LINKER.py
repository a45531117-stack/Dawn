import telebot
import instaloader
import os
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = "8373546244:AAGpA5-Y5GQdMTMWAh5bt2Fzy9nvkCJufug"

bot = telebot.TeleBot(TOKEN)

L = instaloader.Instaloader(save_metadata=False, download_comments=False)

users_lang = {}

def lang_keyboard():
kb = ReplyKeyboardMarkup(resize_keyboard=True)
kb.add(KeyboardButton("🇺🇿 Uzbek"))
kb.add(KeyboardButton("🇷🇺 Русский"))
kb.add(KeyboardButton("🇬🇧 English"))
return kb

@bot.message_handler(commands=['start'])
def start(message):
bot.send_message(message.chat.id,"Tilni tanlang / Выберите язык / Choose language",reply_markup=lang_keyboard())

@bot.message_handler(func=lambda m: m.text in ["🇺🇿 Uzbek","🇷🇺 Русский","🇬🇧 English"])
def set_lang(message):

if "Uzbek" in message.text:
    users_lang[message.chat.id] = "uz"
    bot.send_message(message.chat.id,"Instagram link yuboring")

elif "Русский" in message.text:
    users_lang[message.chat.id] = "ru"
    bot.send_message(message.chat.id,"Отправьте ссылку Instagram")

elif "English" in message.text:
    users_lang[message.chat.id] = "en"
    bot.send_message(message.chat.id,"Send Instagram link")

@bot.message_handler(func=lambda m: "instagram.com" in m.text)
def download_video(message):

lang = users_lang.get(message.chat.id,"en")

if lang == "uz":
    bot.send_message(message.chat.id,"Video yuklanmoqda...")
elif lang == "ru":
    bot.send_message(message.chat.id,"Скачиваю видео...")
else:
    bot.send_message(message.chat.id,"Downloading video...")

try:
    url = message.text.strip()

    if "/reel/" in url:
        shortcode = url.split("/reel/")[1].split("/")[0]
    else:
        shortcode = url.split("/p/")[1].split("/")[0]

    post = instaloader.Post.from_shortcode(L.context, shortcode)

    L.download_post(post, target="insta")

    for file in os.listdir("insta"):
        if file.endswith(".mp4"):
            with open(f"insta/{file}","rb") as v:
                bot.send_video(message.chat.id,v)

    for f in os.listdir("insta"):
        os.remove(f"insta/{f}")

except:
    bot.send_message(message.chat.id,"Xatolik / Error")

bot.infinity_polling()