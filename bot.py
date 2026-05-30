import telebot
import google.generativeai as genai
import os  # මේ පේළිය අලුතින් එකතු කරන්න ඕනේ

# කෙලින්ම Keys ලියන්නේ නැතුව Environment Variables හරහා ලබාගැනීම
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Google AI (Gemini) සැකසීම
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# Telegram Bot සැකසීම
bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)

# --- ඉතිරි Code එක කලින් විදිහටමයි ---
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

bot.infinity_polling()