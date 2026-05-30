import telebot
import google.generativeai as genai
import os
from flask import Flask
from threading import Thread

# --- Render එක සඳහා වෙබ් සර්වර් එකක් සෑදීම ---
app = Flask(__name__)

@app.route('/')
def index():
    return "Bot is successfully running!"

def run():
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run)
    t.start()

# --- Telegram Bot සැකසුම් ---
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')
bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "ආයුබෝවන්! මම AI තාක්ෂණයෙන් ක්‍රියාත්මක වන Bot කෙනෙක්.")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        response = model.generate_content(message.text)
        bot.reply_to(message, response.text)
    except Exception as e:
        bot.reply_to(message, "සමාවෙන්න, මට ඒක තේරුම් ගන්න අමාරුයි.")

# වෙබ් සර්වර් එක සහ Bot ව එකවර ක්‍රියාත්මක කිරීම
keep_alive()
bot.infinity_polling()
