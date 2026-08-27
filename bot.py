import telebot
from telebot import types

TOKEN = "8984924534:AAG1fyFfxTys1IjfvnuDz1HC1T_GcHZXd6o"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    
    btn1 = types.KeyboardButton("ℹ️ Bot haqida")
    btn2 = types.KeyboardButton("💰 Daromad")
    btn3 = types.KeyboardButton("📞 Aloqa")
    
    markup.add(btn1, btn2)
    markup.add(btn3)
    
    bot.send_message(
        message.chat.id,
        "Salom! 👋\nBotimizga xush kelibsiz!",
        reply_markup=markup
    )

@bot.message_handler(func=lambda message: message.text == "ℹ️ Bot haqida")
def about(message):
    bot.send_message(message.chat.id, "Bu mening birinchi Telegram botim 🤖")

@bot.message_handler(func=lambda message: message.text == "💰 Daromad")
def income(message):
    bot.send_message(message.chat.id, "Daromad bo‘limi tez orada ishga tushadi 💰")

@bot.message_handler(func=lambda message: message.text == "📞 Aloqa")
def contact(message):
    bot.send_message(message.chat.id, "Aloqa: @username")

bot.infinity_polling()
